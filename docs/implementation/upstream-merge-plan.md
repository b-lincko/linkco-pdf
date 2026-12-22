# Upstream-first integration plan

The requested direction is to use upstream PdfCraft as the foundation and reconcile the fork's
changes on top, preserving the fork's functionality. This document is a merge preview, **not an
integrated build**.

## Snapshot

The conflict inventory below describes an earlier upstream snapshot. The staging script and CI now
target upstream commit `040569a38491ff93ff07e872de38c54fc41402b6`. All thirteen staged patches
apply after refreshing the ninth patch’s test context. Applying cleanly is not proof of behavioral
compatibility: Rust CI and a renewed merge/conflict audit are required. The checkout remains fork-based.

- Upstream: `f011075313f596862085764cbcdf9438df7f3ae2` (`storytold/pdfcraft` main, fetched snapshot).
- Fork side: `d7d0fe1b192a838daa58a94782b8e46e48b7f789` (draft PR #14).
- Common ancestor: `bbbe60015c571ebfc39708ee07777b89e267122a`.
- Fork vs ancestor: 373 changed paths (+53,325 / −4,469 lines).
- Upstream vs ancestor: 1,999 changed paths (+633,110 / −217,459 lines).
- `git merge-tree --write-tree` reported 229 conflicts: 142 content, 81 modify/delete,
  5 add/add and 1 rename/delete. Counts are conflict messages, not necessarily distinct files.

The preview was performed without changing the worktree. The fork continues to build from its
existing tree; it has **not** been replaced with upstream. Automatically choosing one side of the
conflicts would lose changes, and upstream's newer Rust/craft-libs dependencies and reorganized
crates need to be reconciled along with behavior. Some conflicts concern binary assets and require
explicit decisions; do not overwrite them silently.

## Reproducible staging tree

`python3 docs/implementation/prepare_upstream.py` exports the pinned upstream commit to
`.cache/upstream-integration/040569a38491` without changing the fork checkout. It refuses to
replace an existing directory, rejects archive links and unsafe paths, and removes its newly created
output if extraction fails. The directory is disposable, ignored by Git and excluded from Arena
snapshots; regenerate it as needed. The pinned commit must be available locally; if it is missing,
fetch it from `https://github.com/storytold/pdfcraft.git` before running the script. This staging
copy contains upstream code only by default. To create a new staging copy with the partial port
series applied, run:

```sh
python3 docs/implementation/prepare_upstream.py --apply-ports --dest .cache/upstream-integration/with-ports
```

The patches in `integration/upstream-patches/` adapt the fork's machine-readable tool-error
kinds for upstream's reorganized automation crate. They add structured MCP failures for normal
session calls, compact `tool_call` and `tool_search`, and untyped router/session failures; panics
and router/session failures receive the generic `failed` kind. Unknown direct tool names retain
upstream's JSON-RPC response. A sixth patch adds the fork's `refused` kind for filesystem-root
denials, retaining `failed` for missing files within the permitted root. Other refusal paths and
profiles remain unported, as do `malformed`, schema versioning, fine-grained router error kinds,
and CLI exit-code behavior. Upstream's open error type currently conflates some malformed, empty,
and internal failures, so assigning `malformed` without further engine work would misclassify them.
This is a
partial patch against the pinned upstream tree, not a merge into the fork's normal build. The
`Upstream-first port checks` workflow fetches that exact revision and runs the staged Rust tests.
The first patch passed both targeted Linux Rust tests in [CI run 49750906122](https://github.com/b-lincko/linkco-pdf/actions/runs/49750906122);
the first two patches passed all three targeted Linux Rust tests in [CI run 49754102600](https://github.com/b-lincko/linkco-pdf/actions/runs/49754102600).
A third partial port adds worked MCP schema examples for `page_rotate` and `doc_set_info`, with a
save/reopen test, which passed with the other staged tests in [CI run 49757866238](https://github.com/b-lincko/linkco-pdf/actions/runs/49757866238).
A fourth patch adds five page-editing examples and exposes the examples in the CLI tool listing;
its five page examples and CLI listing passed in [CI run 49766199469](https://github.com/b-lincko/linkco-pdf/actions/runs/49766199469). Other fork examples are not yet ported or verified on upstream.

### Search extraction warnings reconciliation

The fork's `text_find` extraction-warning change on PR #14 does not require a direct port to this
pinned upstream snapshot: upstream `crates/automation/src/pages.rs` already reports failed pages,
limits the warning list and error text, marks the result incomplete, and preserves continuation
and readable matches. Upstream's `crates/automation/src/tests.rs` contains focused tests for
failure handling, warning bounds, and continuation. This is a source-level comparison, not a
claim that the full fork search implementation or its schema versioning has been reconciled.
The fifth patch carries an additional fork-relevant regression test for
retrying a failed extraction without re-extracting cached successful pages, and the staged workflow
runs it alongside upstream's search tests; these passed in [CI run 49766199469](https://github.com/b-lincko/linkco-pdf/actions/runs/49766199469). The sixth patch's filesystem refusal and upstream root-protection tests passed in [CI run 49784982196](https://github.com/b-lincko/linkco-pdf/actions/runs/49784982196).

### Form completion guide

The seventh patch adapts the fork's REC-F01 `form_completion` tool to upstream's live form-field
model, preserving the result shape, required-field and tab-order rules; its edit, undo and
save/reopen regression passed in [CI run 49796268845](https://github.com/b-lincko/linkco-pdf/actions/runs/49796268845).
The eighth patch restores the fork's forms and session completion APIs, makes the automation tool
use the shared implementation, and carries over the fork's regression suite with an added API parity
test. The complete staged suite passed in [CI run 49803617616](https://github.com/b-lincko/linkco-pdf/actions/runs/49803617616).
The ninth patch stages the fork's forms-layer appearance regeneration routine and regression tests,
including the fix that leaves check-box and radio-button state dictionaries untouched. Those tests
and the staged suite passed in [CI run 49994527372](https://github.com/b-lincko/linkco-pdf/actions/runs/49994527372).
The tenth patch stages engine, undo and automation wiring and carries the fork's tool tests,
including undo, redo and save/reopen; the staged suite passed in [CI run 50003562889](https://github.com/b-lincko/linkco-pdf/actions/runs/50003562889).
It skips custom-format-script fields and refuses XFA forms rather than overwriting their appearance
with an incorrect value. The eleventh patch adds targeted custom-script and XFA tests (including
preview, direct edit, nested batch, and tool entry points); the staged suite passed in
[CI run 50007422186](https://github.com/b-lincko/linkco-pdf/actions/runs/50007422186). This is still
a staged port: upstream's newer rendering and script behavior need further reconciliation.

The twelfth patch stages the fork's forms-layer push-button action handler and tests, refusing
ambiguous field names and chained actions rather than performing only part of a chain. URLs and
submissions are reported, never sent. The core tests and staged suite passed in
[CI run 50009551439](https://github.com/b-lincko/linkco-pdf/actions/runs/50009551439). The thirteenth patch adds staged session and automation wiring with fork regression tests, while
refusing XFA, ambiguous widgets, and reset/hide when scripted or duplicate fields make upstream
semantics uncertain. These are intentional partial-port limitations; action chains remain reported
unsupported. The fourteenth patch carries upstream's `preserve_rb` flag through layer-action
results, so a viewer can respect radio-button layer groups; layer changes remain requests, not
document edits. New core and automation tests cover explicit true, false, and the default.
The core, end-to-end and complete staged suite passed in [CI run 51008738813](https://github.com/b-lincko/linkco-pdf/actions/runs/51008738813). The fifteenth patch fixes show/hide actions for fields with mixed widget visibility, deduplicates overlapping targets, and avoids reporting fields with no widgets as changed. Core and automation undo/redo tests and the full staged suite passed in [CI run 51074289113](https://github.com/b-lincko/linkco-pdf/actions/runs/51074289113). This remains staged rather than in the app's normal build.

## Integration order

1. The reproducible, isolated upstream baseline and first partial port above are prepared; keep the
   current fork commit available for comparison. It is not yet an integrated or tested product. Do not claim the merge
   is complete while conflicts or feature ports remain.
2. Reconcile workspace dependencies, lockfile, licensing/attribution and CI first. Preserve the
   fork's security and compatibility fixes or establish that upstream already includes equivalents.
3. Port the fork's app, engine, renderer, automation and UI changes into upstream's reorganized
   modules, with focused tests for fork-only behavior. Compare behavior, not just names or files.
4. Reconcile data, configuration, translations, assets and platform packaging without discarding
   fork-specific work. Regenerate generated files using the appropriate upstream tools.
5. Resolve and test the resulting integration on supported platforms, run format, Clippy, Rust
   tests, wasm, security checks and both projects' relevant regression suites. Record any intentional
   incompatibilities and remaining gaps.
6. Recompare against the requested upstream revision; upstream can move during this work.

## Conflict messages from the preview

```text
CONFLICT (content): Merge conflict in .github/workflows/ci.yml
CONFLICT (content): Merge conflict in .github/workflows/freebsd.yml
CONFLICT (content): Merge conflict in .github/workflows/release.yml
CONFLICT (content): Merge conflict in .github/workflows/windows-arm64.yml
CONFLICT (content): Merge conflict in .gitignore
CONFLICT (content): Merge conflict in ATTRIBUTION.md
CONFLICT (content): Merge conflict in ATTRIBUTION.toml
CONFLICT (content): Merge conflict in Cargo.lock
CONFLICT (content): Merge conflict in Cargo.toml
CONFLICT (content): Merge conflict in NOTICE
CONFLICT (content): Merge conflict in README.md
CONFLICT (content): Merge conflict in ROADMAP.md
CONFLICT (content): Merge conflict in apps/pdfcraft-cli/Cargo.toml
CONFLICT (content): Merge conflict in apps/pdfcraft-cli/src/main.rs
CONFLICT (modify/delete): apps/pdfcraft-cli/tests/edit.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of apps/pdfcraft-cli/tests/edit.rs left in tree.
CONFLICT (modify/delete): apps/pdfcraft-cli/tests/render.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of apps/pdfcraft-cli/tests/render.rs left in tree.
CONFLICT (content): Merge conflict in apps/pdfcraft-web/src/main.rs
CONFLICT (content): Merge conflict in apps/pdfcraft/Cargo.toml
CONFLICT (content): Merge conflict in apps/pdfcraft/build.rs
CONFLICT (modify/delete): apps/pdfcraft/src/logging.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of apps/pdfcraft/src/logging.rs left in tree.
CONFLICT (content): Merge conflict in apps/pdfcraft/src/main.rs
CONFLICT (content): Merge conflict in apps/pdfcraft/src/single_instance.rs
CONFLICT (modify/delete): apps/pdfcraft/src/updates.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of apps/pdfcraft/src/updates.rs left in tree.
CONFLICT (content): Merge conflict in assets/app-icon/README.md
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/128x128/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/16x16/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/24x24/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/256x256/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/32x32/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/48x48/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/512x512/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/64x64/apps/ai.storyteller.pdfcraft.png
CONFLICT (content): Merge conflict in assets/app-icon/hicolor/scalable/apps/ai.storyteller.pdfcraft.svg
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft-1024.png
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft-document.ico
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft-document.svg
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft-small.svg
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft.icns
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft.ico
CONFLICT (content): Merge conflict in assets/app-icon/pdfcraft.svg
CONFLICT (content): Merge conflict in crates/annot/src/lib.rs
CONFLICT (content): Merge conflict in crates/annot/src/tests.rs
CONFLICT (content): Merge conflict in crates/automation/Cargo.toml
CONFLICT (content): Merge conflict in crates/automation/README.md
CONFLICT (content): Merge conflict in crates/automation/src/a11y.rs
CONFLICT (content): Merge conflict in crates/automation/src/comments.rs
CONFLICT (content): Merge conflict in crates/automation/src/forms.rs
CONFLICT (add/add): Merge conflict in crates/automation/src/layers.rs
CONFLICT (content): Merge conflict in crates/automation/src/lib.rs
CONFLICT (content): Merge conflict in crates/automation/src/mcp.rs
CONFLICT (content): Merge conflict in crates/automation/src/printing.rs
CONFLICT (content): Merge conflict in crates/automation/src/redact.rs
CONFLICT (content): Merge conflict in crates/automation/src/signing.rs
CONFLICT (add/add): Merge conflict in crates/automation/src/text_cache.rs
CONFLICT (content): Merge conflict in crates/automation/src/tools.rs
CONFLICT (modify/delete): crates/automation/tests/automation.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/automation/tests/automation.rs left in tree.
CONFLICT (modify/delete): crates/automation/tests/hostile_args.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/automation/tests/hostile_args.rs left in tree.
CONFLICT (content): Merge conflict in crates/content/README.md
CONFLICT (content): Merge conflict in crates/content/src/lib.rs
CONFLICT (modify/delete): crates/content/src/tests.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/content/src/tests.rs left in tree.
CONFLICT (modify/delete): crates/cos/src/document.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/cos/src/document.rs left in tree.
CONFLICT (modify/delete): crates/cos/src/object.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/cos/src/object.rs left in tree.
CONFLICT (modify/delete): crates/cos/src/writer.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/cos/src/writer.rs left in tree.
CONFLICT (modify/delete): crates/cos/tests/writer.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/cos/tests/writer.rs left in tree.
CONFLICT (content): Merge conflict in crates/create/Cargo.toml
CONFLICT (content): Merge conflict in crates/create/src/extract.rs
CONFLICT (content): Merge conflict in crates/create/src/lib.rs
CONFLICT (content): Merge conflict in crates/create/src/tests.rs
CONFLICT (rename/delete): crates/engine/src/upright_image.rs renamed to crates/create/src/upright_image.rs in HEAD, but deleted in FETCH_HEAD.
CONFLICT (add/add): Merge conflict in crates/create/src/upright_image.rs
CONFLICT (content): Merge conflict in crates/edit/src/added.rs
CONFLICT (content): Merge conflict in crates/edit/src/flatten.rs
CONFLICT (content): Merge conflict in crates/edit/src/images.rs
CONFLICT (content): Merge conflict in crates/edit/src/lib.rs
CONFLICT (content): Merge conflict in crates/edit/src/tests.rs
CONFLICT (content): Merge conflict in crates/edit/src/text.rs
CONFLICT (content): Merge conflict in crates/engine/Cargo.toml
CONFLICT (content): Merge conflict in crates/engine/README.md
CONFLICT (content): Merge conflict in crates/engine/src/actions.rs
CONFLICT (content): Merge conflict in crates/engine/src/catalog.rs
CONFLICT (content): Merge conflict in crates/engine/src/commands.rs
CONFLICT (content): Merge conflict in crates/engine/src/compare.rs
CONFLICT (content): Merge conflict in crates/engine/src/export.rs
CONFLICT (content): Merge conflict in crates/engine/src/js.rs
CONFLICT (content): Merge conflict in crates/engine/src/lib.rs
CONFLICT (content): Merge conflict in crates/engine/src/links.rs
CONFLICT (content): Merge conflict in crates/engine/src/ocr.rs
CONFLICT (content): Merge conflict in crates/engine/src/tests.rs
CONFLICT (content): Merge conflict in crates/export/src/lib.rs
CONFLICT (content): Merge conflict in crates/filters/README.md
CONFLICT (modify/delete): crates/filters/src/flate.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/filters/src/flate.rs left in tree.
CONFLICT (content): Merge conflict in crates/filters/src/lib.rs
CONFLICT (content): Merge conflict in crates/forms/README.md
CONFLICT (content): Merge conflict in crates/forms/src/af.rs
CONFLICT (content): Merge conflict in crates/forms/src/author.rs
CONFLICT (content): Merge conflict in crates/forms/src/detect.rs
CONFLICT (content): Merge conflict in crates/forms/src/lib.rs
CONFLICT (content): Merge conflict in crates/forms/src/tests.rs
CONFLICT (content): Merge conflict in crates/js/src/formcalc.rs
CONFLICT (content): Merge conflict in crates/js/src/tests.rs
CONFLICT (content): Merge conflict in crates/ocr/Cargo.toml
CONFLICT (content): Merge conflict in crates/ocr/src/lib.rs
CONFLICT (content): Merge conflict in crates/organize/src/import.rs
CONFLICT (content): Merge conflict in crates/organize/src/lib.rs
CONFLICT (content): Merge conflict in crates/organize/src/tests.rs
CONFLICT (content): Merge conflict in crates/organize/src/view.rs
CONFLICT (content): Merge conflict in crates/platform/Cargo.toml
CONFLICT (content): Merge conflict in crates/platform/README.md
CONFLICT (content): Merge conflict in crates/platform/src/lib.rs
CONFLICT (modify/delete): crates/platform/src/staging.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/platform/src/staging.rs left in tree.
CONFLICT (content): Merge conflict in crates/print/README.md
CONFLICT (content): Merge conflict in crates/print/src/lib.rs
CONFLICT (content): Merge conflict in crates/print/src/spool.rs
CONFLICT (content): Merge conflict in crates/print/src/tests.rs
CONFLICT (content): Merge conflict in crates/redact/src/lib.rs
CONFLICT (content): Merge conflict in crates/redact/src/patterns.rs
CONFLICT (content): Merge conflict in crates/redact/src/sanitize.rs
CONFLICT (content): Merge conflict in crates/render/src/inspect.rs
CONFLICT (content): Merge conflict in crates/render/src/lib.rs
CONFLICT (content): Merge conflict in crates/render/src/raster.rs
CONFLICT (content): Merge conflict in crates/render/src/text.rs
CONFLICT (content): Merge conflict in crates/sign/README.md
CONFLICT (content): Merge conflict in crates/sign/src/cms.rs
CONFLICT (content): Merge conflict in crates/sign/src/ec512.rs
CONFLICT (content): Merge conflict in crates/sign/src/pdf.rs
CONFLICT (content): Merge conflict in crates/sign/src/pdf_discovery_tests.rs
CONFLICT (content): Merge conflict in crates/sign/src/windows.rs
CONFLICT (content): Merge conflict in crates/sign/src/x509.rs
CONFLICT (add/add): Merge conflict in crates/sign/tests/data/chain-legacy.p12
CONFLICT (modify/delete): crates/sign/tests/pdf.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/sign/tests/pdf.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/actions_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/actions_ui.rs left in tree.
CONFLICT (content): Merge conflict in crates/ui-egui/src/canvas.rs
CONFLICT (content): Merge conflict in crates/ui-egui/src/chrome.rs
CONFLICT (content): Merge conflict in crates/ui-egui/src/commands.rs
CONFLICT (modify/delete): crates/ui-egui/src/comments.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/comments.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/comments_panel.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/comments_panel.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/content_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/content_ui.rs left in tree.
CONFLICT (content): Merge conflict in crates/ui-egui/src/control.rs
CONFLICT (content): Merge conflict in crates/ui-egui/src/dialogs.rs
CONFLICT (content): Merge conflict in crates/ui-egui/src/editing.rs
CONFLICT (modify/delete): crates/ui-egui/src/export_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/export_ui.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/files.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/files.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/forms_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/forms_ui.rs left in tree.
CONFLICT (content): Merge conflict in crates/ui-egui/src/home.rs
CONFLICT (modify/delete): crates/ui-egui/src/i18n/ar.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/ar.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/bg.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/bg.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/cs.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/cs.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/de.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/de.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/es.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/es.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/fr.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/fr.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/hu.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/hu.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/it.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/it.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/ja.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/ja.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/mod.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/mod.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/pl.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/pl.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/pt-br.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/pt-br.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/ru.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/ru.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/te.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/te.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/uk.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/uk.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/zh-hans.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/zh-hans.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/i18n/zh-hant.tsv deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/i18n/zh-hant.tsv left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/js_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/js_ui.rs left in tree.
CONFLICT (content): Merge conflict in crates/ui-egui/src/lib.rs
CONFLICT (modify/delete): crates/ui-egui/src/ocr_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/ocr_ui.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/optimize_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/optimize_ui.rs left in tree.
CONFLICT (content): Merge conflict in crates/ui-egui/src/panels.rs
CONFLICT (modify/delete): crates/ui-egui/src/portable.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/portable.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/prepare.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/prepare.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/print_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/print_ui.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/recovery.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/recovery.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/redact_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/redact_ui.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/sign_ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/sign_ui.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/updates.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/updates.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/widgets.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/widgets.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/src/zoom_snap.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/src/zoom_snap.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/accessibility.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/accessibility.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/actions.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/actions.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/bookmarks.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/bookmarks.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/column_select.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/column_select.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/comments.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/comments.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/compare.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/compare.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/content.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/content.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/control.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/control.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/create.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/create.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/editing.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/editing.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/forms.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/forms.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/identity.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/identity.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/links.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/links.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/object_selection.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/object_selection.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/ocr.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/ocr.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/pickers.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/pickers.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/prepare.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/prepare.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/print.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/print.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/recovery.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/recovery.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/redact.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/redact.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/signing.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/signing.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/text_select.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/text_select.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/ui.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/ui.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/updates.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/updates.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/view.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/view.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/viewer.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/viewer.rs left in tree.
CONFLICT (modify/delete): crates/ui-egui/tests/xfa.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of crates/ui-egui/tests/xfa.rs left in tree.
CONFLICT (content): Merge conflict in crates/xfa/src/data.rs
CONFLICT (content): Merge conflict in crates/xfa/src/script.rs
CONFLICT (content): Merge conflict in crates/xfa/src/tests.rs
CONFLICT (content): Merge conflict in crates/xfdf/README.md
CONFLICT (content): Merge conflict in crates/xfdf/src/lib.rs
CONFLICT (content): Merge conflict in crates/xfdf/src/tests.rs
CONFLICT (content): Merge conflict in deny.toml
CONFLICT (content): Merge conflict in docs/architecture.md
CONFLICT (content): Merge conflict in docs/gaps.md
CONFLICT (content): Merge conflict in docs/mcp.md
CONFLICT (content): Merge conflict in docs/roadmap.md
CONFLICT (content): Merge conflict in docs/target-app-parity.md
CONFLICT (content): Merge conflict in packaging/linux/ai.storyteller.pdfcraft.desktop
CONFLICT (content): Merge conflict in packaging/linux/package.sh
CONFLICT (content): Merge conflict in packaging/windows/installer-ui.wxs
CONFLICT (content): Merge conflict in packaging/windows/pdfcraft.wxs
CONFLICT (content): Merge conflict in packaging/windows/portable.txt
CONFLICT (content): Merge conflict in packaging/windows/test-msi.ps1
CONFLICT (content): Merge conflict in parity/acrobat-features.toml
CONFLICT (content): Merge conflict in vendor/README.md
CONFLICT (modify/delete): vendor/hayro-interpret/src/font/type3.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of vendor/hayro-interpret/src/font/type3.rs left in tree.
CONFLICT (modify/delete): vendor/hayro-interpret/src/interpret/path.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of vendor/hayro-interpret/src/interpret/path.rs left in tree.
CONFLICT (modify/delete): vendor/hayro-interpret/src/pattern.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of vendor/hayro-interpret/src/pattern.rs left in tree.
CONFLICT (modify/delete): vendor/hayro-syntax/src/object/number.rs deleted in FETCH_HEAD and modified in HEAD.  Version HEAD of vendor/hayro-syntax/src/object/number.rs left in tree.
CONFLICT (content): Merge conflict in vendor/winit/src/platform_impl/linux/wayland/seat/pointer/mod.rs
CONFLICT (add/add): Merge conflict in vendor/winit/src/platform_impl/linux/wayland/seat/pointer/scroll.rs
CONFLICT (content): Merge conflict in xtask/src/screenshots.rs
```
hots.rs
```
