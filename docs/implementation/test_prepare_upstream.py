#!/usr/bin/env python3
"""Safety checks for the isolated upstream integration tree."""

import io
import subprocess
from pathlib import Path
import tarfile
import tempfile
import unittest

import prepare_upstream as prep


class PrepareUpstreamTests(unittest.TestCase):
    def archive(self, root: Path, name: str, kind: bytes = tarfile.REGTYPE) -> Path:
        path = root / "source.tar"
        with tarfile.open(path, "w") as tar:
            entry = tarfile.TarInfo(name)
            entry.type = kind
            if kind == tarfile.REGTYPE:
                entry.size = 4
                tar.addfile(entry, io.BytesIO(b"test"))
            else:
                entry.linkname = "/tmp"
                tar.addfile(entry)
        return path

    def test_extracts_regular_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "out"
            target.mkdir()
            prep.unpack(self.archive(root, "folder/file.txt"), target)
            self.assertEqual((target / "folder/file.txt").read_text(), "test")

    def test_rejects_parent_absolute_and_windows_paths(self) -> None:
        for name in ("../outside", "/outside", "folder/../../outside", "C:/outside", "a\\outside"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                target = root / "out"
                target.mkdir()
                with self.assertRaises(ValueError):
                    prep.unpack(self.archive(root, name), target)

    def test_rejects_symlinks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "out"
            target.mkdir()
            with self.assertRaises(ValueError):
                prep.unpack(self.archive(root, "link", tarfile.SYMTYPE), target)

    def test_prepares_a_pinned_commit_without_modifying_the_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            root.mkdir()
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "source.txt").write_text("committed", encoding="utf-8")
            subprocess.run(["git", "add", "source.txt"], cwd=root, check=True)
            subprocess.run(
                ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "fixture"],
                cwd=root, check=True,
            )
            revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            (root / "source.txt").write_text("working copy", encoding="utf-8")
            target = Path(tmp) / "out"
            prep.prepare(root, target, revision)
            self.assertEqual((target / "source.txt").read_text(), "committed")
            self.assertEqual((root / "source.txt").read_text(), "working copy")
            self.assertEqual((target / ".integration-source").read_text().strip(), revision)

    def test_existing_target_is_never_removed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "out"
            target.mkdir()
            (target / "keep").write_text("important")
            with self.assertRaises(FileExistsError):
                prep.prepare(root, target)
            self.assertEqual((target / "keep").read_text(), "important")

    def test_patch_series_checks_revision_and_does_not_reapply(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".integration-source").write_text(prep.UPSTREAM + "\n")
            (root / "example.txt").write_text("old\n")
            patch = root.parent / (root.name + ".patch")
            try:
                patch.write_text("--- a/example.txt\n+++ b/example.txt\n@@ -1 +1 @@\n-old\n+new\n")
                prep.apply_ports(root, (patch,))
                self.assertEqual((root / "example.txt").read_text(), "new\n")
                with self.assertRaises(RuntimeError):
                    prep.apply_ports(root, (patch,))
                self.assertEqual((root / "example.txt").read_text(), "new\n")
                (root / ".integration-source").write_text("wrong\n")
                with self.assertRaises(ValueError):
                    prep.apply_ports(root, (patch,))
            finally:
                patch.unlink(missing_ok=True)

    def test_failed_archive_removes_only_new_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "out"
            with self.assertRaises(RuntimeError):
                prep.prepare(root, target, "not-a-revision")
            self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
