#!/usr/bin/env python3
"""Prepare an isolated upstream-first integration tree without touching the fork.

The result is a disposable working copy, not a completed merge. The upstream revision is pinned
so that future ports and conflict resolutions can be reproduced against the same source.
"""

from __future__ import annotations

import argparse
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = "040569a38491ff93ff07e872de38c54fc41402b6"
PATCHES = (
    ROOT / "integration/upstream-patches/0001-structured-tool-errors.patch",
    ROOT / "integration/upstream-patches/0002-typed-meta-tool-errors.patch",
    ROOT / "integration/upstream-patches/0003-verified-schema-examples.patch",
    ROOT / "integration/upstream-patches/0004-page-schema-examples.patch",
    ROOT / "integration/upstream-patches/0005-search-retry-regression.patch",
    ROOT / "integration/upstream-patches/0006-filesystem-refusal-kind.patch",
    ROOT / "integration/upstream-patches/0007-form-completion.patch",
    ROOT / "integration/upstream-patches/0008-form-completion-engine-api.patch",
    ROOT / "integration/upstream-patches/0009-form-regeneration-core.patch",
    ROOT / "integration/upstream-patches/0010-form-regeneration-wiring.patch",
    ROOT / "integration/upstream-patches/0011-regeneration-safeguards-tests.patch",
    ROOT / "integration/upstream-patches/0012-push-button-core.patch",
    ROOT / "integration/upstream-patches/0013-button-session-automation.patch",
    ROOT / "integration/upstream-patches/0014-button-layer-radio-groups.patch",
    ROOT / "integration/upstream-patches/0015-button-mixed-widget-visibility.patch",
)


def unpack(archive: Path, target: Path) -> None:
    """Extract regular files/directories only, refusing paths that can escape the target."""
    with tarfile.open(archive, "r:") as tar:
        for member in tar:
            name = member.name
            path = PurePosixPath(name)
            if not name or "\\" in name or ":" in name or path.is_absolute() or ".." in path.parts:
                raise ValueError(f"unsafe archive path: {name!r}")
            destination = target.joinpath(*path.parts)
            if member.isdir():
                destination.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                destination.parent.mkdir(parents=True, exist_ok=True)
                data = tar.extractfile(member)
                if data is None:
                    raise ValueError(f"cannot read archive member: {name!r}")
                with data, destination.open("xb") as output:
                    shutil.copyfileobj(data, output)
                destination.chmod(0o755 if member.mode & 0o111 else 0o644)
            else:
                raise ValueError(f"unsupported archive member: {name!r}")


def apply_ports(target: Path, patches: tuple[Path, ...] = PATCHES) -> None:
    """Apply the reviewed series only to the exact upstream baseline."""
    marker = (target / ".integration-source").read_text(encoding="utf-8").strip()
    if marker != UPSTREAM:
        raise ValueError("patches require the pinned upstream revision")
    for patch in patches:
        for check in (True, False):
            command = ["git", "apply", "--no-index"]
            if check:
                command.append("--check")
            result = subprocess.run(command + [str(patch.resolve())], cwd=target, capture_output=True, text=True, check=False)
            if result.returncode:
                raise RuntimeError(f"cannot apply {patch.name}: {result.stderr.strip()}")


def prepare(root: Path, target: Path, revision: str = UPSTREAM, *, with_ports: bool = False) -> None:
    """Create a new tree; never replace an existing path or alter the current checkout."""
    target.parent.mkdir(parents=True, exist_ok=True)
    # mkdir is exclusive, including for symlinks; failure cannot remove an existing tree.
    target.mkdir()
    try:
        with tempfile.TemporaryDirectory(prefix="pdfcraft-upstream-") as tmp:
            archive = Path(tmp) / "source.tar"
            result = subprocess.run(
                ["git", "archive", "--format=tar", "--output", str(archive), revision],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
            )
            if result.returncode:
                raise RuntimeError(f"git archive failed for {revision}: {result.stderr.strip()}")
            unpack(archive, target)
        (target / ".integration-source").write_text(f"{revision}\n", encoding="utf-8")
        if with_ports:
            apply_ports(target)
    except BaseException:
        shutil.rmtree(target)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=ROOT / ".cache" / "upstream-integration" / UPSTREAM[:12])
    parser.add_argument("--apply-ports", action="store_true", help="apply the partial fork-port patch series")
    args = parser.parse_args()
    target = args.dest.absolute()
    try:
        prepare(ROOT, target, with_ports=args.apply_ports)
    except (OSError, RuntimeError, ValueError, tarfile.TarError) as error:
        print(f"Cannot prepare upstream tree: {error}", file=sys.stderr)
        return 1
    status = "partial fork-port patches applied" if args.apply_ports else "no fork changes have been applied"
    print(f"Prepared {UPSTREAM} at {target}; {status}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
