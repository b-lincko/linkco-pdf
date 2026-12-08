# Live implementation TODO

> Generated from the full research inventory and `progress.toml`; do not edit statuses here.

[Workflow and completion rules](README.md) · [Filterable CSV](TODO.csv) · [Original research](../research/pdf-product-strategy-2026-10-25/README.md)

Order: **basic → advanced → future**. Implement → audit → fix → re-audit → test → push → verify CI → continue the user-authorized basic batch; ask before changing stage.

Scope: **222 recommendations + 384 existing gaps + 23 scope reviews**, plus bounded components. These overlap; they are not 629 distinct new functions. Existing shipped features are not marked missing. Complete a gap only when its own criteria are demonstrated, not just because a related component landed.

P0 is a safety priority, not a universal scheduling stage. Gates for a new collaboration service stay attached to that advanced service; native mobile work is future. Never launch such a surface before its safety gates pass.

**Active component:** B060 · **Active stage:** basic

## Basic (391 records)

complete: 58, implemented: 5, in_progress: 7, pending: 321

| ID | TODO | Priority | Status | Related tasks |
|---|---|---|---|---|
| B001 | [x] Reject paths as atomic-save staging filenames | P0 | complete | REC-R01 |
| B002 | [x] Audit and harden flush-before-replace in automation saves | P0 | complete | REC-R01 |
| B003 | [x] Create Unix atomic-save staging files with private permissions | P0 | complete | REC-R01 |
| B004 | [x] Deterministic atomic-save write and rename fault coverage | P0 | complete | REC-R01 |
| B005 | [x] Process-termination boundaries and safe retry for atomic saves | P0 | complete | REC-R01 |
| B006 | [x] Retry recovery autosaves until complete persistence succeeds | P0 | complete | REC-R01 |
| B007 | [x] Validate recovery keys and bind metadata to its entry filename | P0 | complete | REC-R01 |
| B008 | [x] Keep failed recovery offers retryable and serialize password prompts | P0 | complete | REC-R01 |
| B009 | [x] Bound recovery metadata reads | P0 | complete | REC-R01 |
| B010 | [x] Refuse to overwrite a file another program changed on disk | P0 | complete | REC-R05 |
| B011 | [x] Create the recovery folder private to its user | P0 | complete | REC-S08 |
| B012 | [x] Notice a file renamed, moved or deleted while it is open | P0 | complete | REC-R05 |
| B013 | [x] Keep the recovery folder within a disk budget | P0 | complete | REC-R01; REC-S08 |
| B014 | [x] Make the settings folder and its record of recent documents private | P0 | complete | REC-S08 |
| B015 | [x] Stable exit codes and machine-readable failures for the command line | P0 | complete | REC-B02 |
| B016 | [x] Account for every network path, and fail the build when the list drifts | P0 | complete | REC-S09; REC-S03 |
| B017 | [x] Fetch the OCR models from a source that can be pinned, and pin what it serves | P0 | complete | REC-T03; REC-T06 |
| B018 | [x] Keep same-named form fields apart when documents are combined | P0 | complete | REC-P04 |
| B019 | [x] Take the page's own copy of itself when it is redacted | P0 | complete | REC-S01 |
| B020 | [x] Say the same thing about what works everywhere a user reads it | P0 | complete | REC-R12 |
| B021 | [x] Copy what is on screen at the resolution it is shown at | P0 | complete | REC-R02 |
| B022 | [x] One malformed page or a failed export does not spoil the rest | P0 | complete | REC-R06 |
| B023 | [x] See what the other version changed before replacing it | P0 | complete | REC-R05 |
| B024 | [x] Stop any background job, and see what every one of them is doing | P0 | complete | REC-R04 |
| B025 | [x] Say what a destructive batch would write before it writes it | P0 | complete | REC-B03 |
| B026 | [x] A session may only do what it was started to do | P0 | complete | REC-B09 |
| B027 | [x] One session cannot eat the machine | P0 | complete | REC-B07 |
| B028 | [x] A caller can tell what it is talking to, and what went wrong | P0 | complete | REC-B02 |
| B029 | [x] Every tool shows a call that works, and the call survives a save | P0 | complete | REC-B01 |
| B030 | [x] A folder becomes a list of files once | P0 | complete | REC-B04 |
| B031 | [x] A file that is not a document says so | P0 | complete | REC-B02 |
| B032 | [x] Every file the command line writes is written whole or not at all | P0 | complete | REC-R05 |
| B033 | [x] An approval names the batch it approves | P0 | complete | REC-B03 |
| B034 | [x] A job whose worker dies ends instead of spinning for ever | P0 | complete | REC-R06 |
| B035 | [x] A batch of files is shown before it runs, and asked about again if it changed | P0 | complete | REC-B03 |
| B036 | [x] Word, HTML and RTF exports leave the interface thread, and can be stopped between pages | P0 | complete | REC-R04 |
| B037 | [x] Print jobs are jobs in the centre, with a stop that is honest about the spooler | P0 | complete | REC-R04 |
| B038 | [x] A second job of the same kind waits its turn in the centre instead of being refused | P0 | complete | REC-R04 |
| B039 | [x] Publish a machine-readable capability manifest | P0 | complete | REC-R12 |
| B040 | [x] Per-call schema-version negotiation for run and MCP tools/call | P0 | complete | REC-B02 |
| B041 | [x] Enforce the session time limit inside a single item (REC-B07) | P0 | complete | REC-B07 |
| B042 | [x] Per-step schema-version pin inside run --script (REC-B02) | P0 | complete | REC-B02 |
| B043 | [x] The command line refuses an in-place save of a file that changed since it was read (REC-R05) | P0 | complete | REC-R05 |
| B044 | [x] Resumable batches: --resume skips the files an earlier run already wrote (REC-B04) | P0 | complete | REC-B04 |
| B045 | [x] The run pin can come from the environment: PDFCRAFT_SCHEMA_VERSION (REC-B02) | P0 | complete | REC-B02 |
| B046 | [x] A save survives a power loss: the folder holding the new name is flushed after the rename (REC-R01) | P0 | complete | REC-R01 |
| B047 | [x] Regenerate field appearances: a value without an appearance becomes visible (REC-F01) | P0 | complete | REC-F01 |
| B048 | [x] Push buttons run their actions: a button's click can be asked for headlessly (REC-F01) | P0 | complete | REC-F01 |
| B049 | [x] Required-field completion guide: a form says what is still missing (REC-F01) | P0 | complete | REC-F01 |
| B050 | [x] Redaction fill colour and overlay text: a mark keeps and reports its appearance (GAP-protect.redaction-properties) | P0 | complete | GAP-protect.redaction-properties |
| B051 | [x] Crop an image: trim each side and only the kept region shows (GAP-edit.image-crop) | P0 | complete | GAP-edit.image-crop |
| B052 | [x] Every automation tool names the command it serves (GAP-misc.cli-completeness) | P0 | complete | GAP-misc.cli-completeness |
| B053 | [x] Flattening keeps a comment it cannot draw (REC-C01) | P0 | complete | REC-C01 |
| B054 | [x] Export a JPEG that a filter wraps (GAP-core.image-filters) | P0 | complete | GAP-core.image-filters |
| B055 | [x] Halfwidth Korean keeps its word gaps (GAP-edit.rtl-cjk-editing) | P0 | complete | GAP-edit.rtl-cjk-editing |
| B056 | [ ] Sanitize removes page thumbnails (REC-S01) | P0 | implemented | REC-S01; REC-S08 |
| B057 | [ ] A comment without text is saved without /Contents (REC-C01) | P0 | implemented | REC-C01 |
| B058 | [ ] Drop bookmarks left pointing nowhere by a page delete (REC-P05) | P0 | implemented | REC-P05 |
| B059 | [ ] Draw added Greek and Cyrillic text (REC-E03) | P0 | implemented | REC-E03; GAP-edit.rtl-cjk-editing |
| B060 | [ ] Added text in a font the page already embeds (REC-E03) | P0 | implemented | REC-E03; GAP-edit.rtl-cjk-editing |
| GAP-a11y.app-screen-reader | [ ] Screen-reader support for the app (AccessKit) | P0 | pending | REC-A02 |
| GAP-a11y.keyboard-only | [ ] Full keyboard operation of the app | P0 | pending | REC-A01 |
| GAP-comment.appearance-generation | [ ] Generate correct appearances for every markup type | P0 | pending | REC-C01 |
| GAP-comment.text-box | [ ] Text box comment with rich text | P0 | pending | REC-C01 |
| GAP-core.image-filters | [ ] Image codecs in the filters crate (DCT, JPX, JBIG2, CCITT) | P0 | pending |  |
| GAP-core.lazy-loading | [ ] Lazy loading of very large (GB) files within a memory budget | P0 | pending | REC-R03; REC-W05 |
| GAP-edit.image-crop | [ ] Crop an image | P0 | pending | REC-E07 |
| GAP-edit.text-edit | [ ] Edit existing text in place | P0 | pending | REC-E01 |
| GAP-form.appearance-regeneration | [ ] Regenerate field appearances (auto-size, comb, multiline, password) | P0 | pending | REC-F01 |
| GAP-form.push-buttons | [ ] Push buttons run their actions | P0 | pending | REC-F01 |
| GAP-misc.cli-completeness | [ ] CLI covers every shipped command | P0 | pending | REC-B01 |
| GAP-misc.performance-budgets | [ ] Meet performance budgets on Tier-1 platforms | P0 | pending | REC-R03; REC-R08 |
| GAP-ocr.ocr-languages | [ ] OCR document language selection | P0 | pending | REC-O01; REC-O02 |
| GAP-ocr.searchable-image | [ ] Searchable image output (invisible text layer) | P0 | pending | REC-O12 |
| GAP-protect.redaction-properties | [ ] Redaction fill colour and overlay text | P0 | pending |  |
| GAP-sign.signature-properties | [ ] Signature properties (validity summary, signer, time) | P0 | pending | REC-D01 |
| GAP-sign.signatures-panel | [ ] Signatures panel with per-revision tree | P0 | pending | REC-D01 |
| GAP-view.deep-zoom-tiles | [ ] Tiled rendering keeps deep zoom sharp | P0 | pending |  |
| GAP-view.render-cid-fonts | [ ] CID fonts and CMaps incl. CJK without ToUnicode | P0 | pending | REC-R02 |
| GAP-view.render-image-codecs | [ ] JBIG2, JPEG 2000, CCITT and JPEG images | P0 | pending |  |
| GAP-view.render-pages | [ ] Render pages (text, vectors, images) | P0 | pending | REC-R02 |
| GAP-view.render-shadings-patterns | [ ] Shadings, gradients and tiling patterns | P0 | pending |  |
| GAP-view.render-transparency | [ ] Blend modes, soft masks and transparency groups | P0 | pending | REC-R02 |
| GAP-view.render-type3 | [ ] Type 3 fonts | P0 | pending |  |
| GAP-view.web-app | [ ] Run in the browser (WebAssembly) | P0 | pending | REC-W01 |
| REC-A01 | [ ] Keyboard-only complete everyday workflows | P0 | pending | a11y.keyboard-only |
| REC-A02 | [ ] Screen-reader labels focus and navigation audit | P0 | pending | a11y.app-screen-reader |
| REC-A08 | [ ] Large targets zoom and non-drag alternatives | P0 | pending | '- |
| REC-B02 | [ ] Versioned schemas stable exit codes and structured errors | P0 | in_progress | '- |
| REC-B03 | [x] Dry-run and destructive-operation approval plan | P0 | complete | '- |
| REC-B07 | [ ] Bounded worker pools and resource controls | P0 | in_progress | '- |
| REC-B09 | [ ] MCP permission profiles and per-action approvals | P0 | in_progress | '- |
| REC-C01 | [ ] Interoperable annotation appearance regression suite | P0 | pending | comment.appearance-generation comment.text-box |
| REC-D01 | [ ] Plain-language signature status and signed-revision viewer | P0 | pending | sign.signatures-panel sign.signature-properties sign.compare-signed-version |
| REC-E01 | [ ] Reliable existing-text editing with font diagnostics | P0 | pending | edit.text-edit |
| REC-F01 | [ ] Predictable required-field validation and completion guide | P0 | in_progress | form.appearance-regeneration form.push-buttons |
| REC-H04 | [ ] Share preflight for secrets metadata signatures and forms | P0 | pending | '- |
| REC-P04 | [ ] Merge form-name conflict resolution | P0 | pending | organize.field-name-conflicts |
| REC-Q05 | [ ] Reliable mixed-size duplex tray and label printing | P0 | pending | print.paper-source-by-size print.page-setup |
| REC-R01 | [ ] Save-integrity and crash-recovery release gate | P0 | in_progress | '- |
| REC-R02 | [ ] Independent rendering-fidelity benchmark | P0 | pending | view.render-pages view.render-transparency view.render-cid-fonts |
| REC-R03 | [ ] Global memory and decoded-data budgets | P0 | pending | core.lazy-loading misc.performance-budgets |
| REC-R04 | [x] Cancellable background-job centre | P0 | complete | '- |
| REC-R05 | [ ] External-file change and save-conflict detection | P0 | in_progress | '- |
| REC-R06 | [ ] Recoverable per-document operation failures | P0 | pending | '- |
| REC-R07 | [ ] Open-save-reopen interoperability matrix | P0 | pending | '- |
| REC-R08 | [ ] Performance budgets on ordinary office hardware | P0 | pending | misc.performance-budgets |
| REC-R09 | [ ] GPU fallback and mixed-DPI acceptance suite | P0 | pending | '- |
| REC-R10 | [ ] Signed verified updates with rollback | P0 | pending | view.check-for-updates |
| REC-R12 | [ ] Stable capability and limitation disclosure | P0 | pending | '- |
| REC-S01 | [ ] Verified redaction and sanitized share-copy gate | P0 | pending | '- |
| REC-S02 | [ ] Restricted view for untrusted PDFs | P0 | pending | protect.protected-view protect.attachment-trust |
| REC-S03 | [ ] Explicit document network access controls | P0 | pending | protect.url-access-control |
| REC-S08 | [ ] Secure temporary files thumbnails and local history | P0 | pending | '- |
| REC-S09 | [ ] Privacy dashboard with offline-only switch | P0 | pending | '- |
| REC-T01 | [ ] Signed installers and macOS notarization gate | P0 | pending | '- |
| REC-T06 | [ ] SBOM dependency policy and security response | P0 | pending | '- |
| REC-T09 | [ ] Published platform capability and release-support matrix | P0 | pending | '- |
| REC-W01 | [ ] Crash-safe web working copy and recovery | P0 | pending | core.web-recovery view.web-app |
| REC-W02 | [ ] Browser capability and support matrix | P0 | pending | '- |
| REC-W03 | [ ] Explicit download/save acknowledgement | P0 | pending | '- |
| REC-W07 | [ ] Harden existing same-origin host bridge | P0 | pending | '- |
| GAP-a11y.artifact-marking | [ ] Mark content as artifact | P1 | pending |  |
| GAP-a11y.make-accessible-action | [ ] Make Accessible guided action | P1 | pending | REC-A06 |
| GAP-a11y.order-panel | [ ] Order panel | P1 | pending | REC-A03 |
| GAP-a11y.reading-order-tool | [ ] Reading order tool | P1 | pending | REC-A03 |
| GAP-a11y.tag-properties | [ ] Tag properties (type, title, actual text, alternate text, language) | P1 | pending |  |
| GAP-a11y.tags-panel | [ ] Tags panel (new, delete, find, change to artifact) | P1 | pending | REC-A03 |
| GAP-comment.insert-text | [ ] Insert-text proposal (caret) | P1 | pending |  |
| GAP-comment.line-endings | [ ] All ten line-ending styles and dashed/cloudy borders | P1 | pending |  |
| GAP-comment.popups | [ ] Open and reposition comment pop-ups | P1 | pending |  |
| GAP-comment.search-comments | [ ] Search comments | P1 | pending | REC-V02; REC-C03 |
| GAP-comment.show-hide-comments | [ ] Show or hide all comments and pop-ups | P1 | pending |  |
| GAP-comment.summarize | [ ] Summarize comments into a new PDF | P1 | pending | REC-C05 |
| GAP-core.arlington-validation | [ ] Structural validation against the Arlington PDF model | P1 | pending |  |
| GAP-core.attachment-only-encryption | [ ] Attachment-only encryption (/EFF) opens without a password | P1 | pending |  |
| GAP-core.linearization | [ ] Linearized save (Fast Web View) | P1 | pending | REC-W05; REC-Q10 |
| GAP-core.pdf20-associated-files | [ ] PDF 2.0 associated files (/AF) | P1 | pending |  |
| GAP-core.pdf20-namespaces | [ ] PDF 2.0 structure namespaces | P1 | pending |  |
| GAP-core.pdf20-utf8-strings | [ ] PDF 2.0 UTF-8 text strings | P1 | pending |  |
| GAP-core.web-recovery | [ ] Crash recovery in the web app | P1 | pending | REC-W01 |
| GAP-create.export-docx | [ ] Export to Word (.docx) | P1 | pending | REC-X01 |
| GAP-create.export-html | [ ] Export to HTML | P1 | pending |  |
| GAP-create.export-ocr | [ ] Run OCR automatically when exporting scans | P1 | pending | REC-X09 |
| GAP-create.export-svg | [ ] Export to SVG | P1 | pending |  |
| GAP-create.export-xlsx | [ ] Export to Excel (.xlsx) with table detection | P1 | pending | REC-X02 |
| GAP-create.from-screenshot | [ ] Create PDF from a screen capture | P1 | pending |  |
| GAP-edit.action-goto | [ ] Go-to-page-view action (with named destinations) | P1 | pending |  |
| GAP-edit.action-javascript | [ ] Run-a-JavaScript action | P1 | pending |  |
| GAP-edit.align-distribute-objects | [ ] Align and distribute objects | P1 | pending | REC-E08 |
| GAP-edit.arrange-objects | [ ] Arrange objects (bring forward, send backward) | P1 | pending | REC-E08 |
| GAP-edit.bates-multi-file | [ ] Bates numbering across multiple files | P1 | pending |  |
| GAP-edit.bates-numbering | [ ] Bates numbering | P1 | pending | REC-E11 |
| GAP-edit.bates-remove | [ ] Remove Bates numbering | P1 | pending |  |
| GAP-edit.edit-object-tool | [ ] Edit object tool for any page object | P1 | pending | REC-E08 |
| GAP-edit.keep-tags-on-edit | [ ] Keep structure tags when editing | P1 | pending | REC-E10 |
| GAP-edit.line-paragraph-spacing | [ ] Line and paragraph spacing | P1 | pending | REC-E05 |
| GAP-edit.lists | [ ] Bulleted and numbered lists | P1 | pending | REC-E05 |
| GAP-edit.rtl-cjk-editing | [ ] Edit right-to-left and CJK text | P1 | pending | REC-V11; REC-E02; REC-E03 |
| GAP-edit.watermark-appearance | [ ] Watermark rotation, opacity, scale, position, print/screen visibility | P1 | pending |  |
| GAP-form.auto-detect-fields | [ ] Automatic form field detection | P1 | pending | REC-F02 |
| GAP-form.document-actions | [ ] Document actions (will close, will save, did save, will print, did print) | P1 | pending |  |
| GAP-form.props-signed | [ ] Field properties: signed (lock fields when signed) | P1 | pending | REC-F08 |
| GAP-form.submit-form | [ ] Submit form to a URL or email (with a prompt) | P1 | pending | REC-F06 |
| GAP-form.xfa-dynamic | [ ] View and fill dynamic XFA forms | P1 | pending | REC-F09 |
| GAP-form.xfa-formcalc | [ ] FormCalc scripting | P1 | pending |  |
| GAP-form.xfa-static | [ ] View and fill static XFA forms | P1 | pending | REC-F09 |
| GAP-misc.action-archive | [ ] Built-in action: archive documents | P1 | pending |  |
| GAP-misc.batch-processing | [ ] Batch processing over files and folders | P1 | pending | REC-O07; REC-B04 |
| GAP-misc.compare-side-by-side | [ ] Side-by-side compare view with synchronised scrolling | P1 | pending | REC-V05 |
| GAP-misc.custom-commands | [ ] Custom commands | P1 | pending | REC-B05 |
| GAP-misc.installers | [ ] Signed installers for macOS, Windows and Linux | P1 | pending |  |
| GAP-misc.localization | [ ] Localization (Fluent catalogs) | P1 | pending |  |
| GAP-misc.preferences-dialog | [ ] Preferences dialog generated from a schema | P1 | pending |  |
| GAP-misc.prefs-accessibility | [ ] Preferences: accessibility | P1 | pending |  |
| GAP-misc.prefs-color-management | [ ] Preferences: colour management | P1 | pending |  |
| GAP-misc.prefs-commenting | [ ] Preferences: commenting | P1 | pending |  |
| GAP-misc.prefs-documents | [ ] Preferences: documents (autosave interval, recent count) | P1 | pending |  |
| GAP-misc.prefs-forms | [ ] Preferences: forms | P1 | pending |  |
| GAP-misc.prefs-general | [ ] Preferences: general | P1 | pending |  |
| GAP-misc.prefs-identity | [ ] Preferences: identity | P1 | pending |  |
| GAP-misc.prefs-language | [ ] Preferences: language | P1 | pending | REC-A10 |
| GAP-misc.prefs-page-display | [ ] Preferences: page display | P1 | pending |  |
| GAP-misc.prefs-security | [ ] Preferences: security and trust | P1 | pending |  |
| GAP-misc.prefs-signatures | [ ] Preferences: signatures | P1 | pending |  |
| GAP-misc.user-docs | [ ] User documentation and keyboard reference | P1 | pending |  |
| GAP-misc.web-deploy | [ ] Hosted web app deployment | P1 | pending |  |
| GAP-ocr.background-removal | [ ] Background removal | P1 | pending | REC-O04 |
| GAP-ocr.camera-perspective | [ ] Enhance camera images (edges, perspective, contrast) | P1 | pending | REC-O04; REC-M03 |
| GAP-ocr.deskew | [ ] Deskew | P1 | pending | REC-O03 |
| GAP-ocr.despeckle | [ ] Despeckle | P1 | pending | REC-O04 |
| GAP-ocr.ocr-engines | [ ] Pluggable OCR engines (ocrs default; tesseract optional) | P1 | pending | REC-O01 |
| GAP-ocr.rotation-detection | [ ] Detect and fix page rotation | P1 | pending | REC-O03 |
| GAP-optimize.compatibility-level | [ ] Make compatible with a chosen PDF version | P1 | pending |  |
| GAP-optimize.compress-structure | [ ] Compress document structure (object streams) | P1 | pending |  |
| GAP-optimize.downsample-images | [ ] Downsample colour, grey and mono images | P1 | pending |  |
| GAP-optimize.flate-unencoded | [ ] Flate-encode unencoded streams; replace LZW with Flate | P1 | pending |  |
| GAP-optimize.flatten-transparency | [ ] Flatten transparency | P1 | pending |  |
| GAP-optimize.mono-compression | [ ] Monochrome compression (JBIG2, CCITT G4) | P1 | pending |  |
| GAP-optimize.optimizer | [ ] Advanced optimization (PDF Optimizer) | P1 | pending | REC-X08 |
| GAP-optimize.output-intents | [ ] Choose output intents and conditions | P1 | pending |  |
| GAP-optimize.pdfa-accessible-levels | [ ] PDF/A conformance levels a and u | P1 | pending |  |
| GAP-optimize.pdfa-convert | [ ] Save as PDF/A (1b, 2b, 3b, 4) | P1 | pending | REC-Q02 |
| GAP-optimize.pdfa-validate | [ ] Verify PDF/A compliance (1-4) | P1 | pending | REC-Q02 |
| GAP-optimize.pdfua-validate | [ ] Verify PDF/UA-1 and PDF/UA-2 | P1 | pending | REC-A09 |
| GAP-optimize.preflight-reports | [ ] Preflight reports (PDF, XML, text) | P1 | pending |  |
| GAP-optimize.preflight-results | [ ] Preflight results tree with object details | P1 | pending |  |
| GAP-optimize.preflight-single-checks | [ ] Single checks | P1 | pending |  |
| GAP-optimize.preflight-single-fixups | [ ] Single fixups | P1 | pending |  |
| GAP-optimize.recompress-images | [ ] Recompress images (JPEG, JPEG 2000, Flate) | P1 | pending |  |
| GAP-optimize.standards-panel | [ ] Standards panel showing declared conformance | P1 | pending |  |
| GAP-organize.bookmark-actions | [ ] Bookmark actions | P1 | pending |  |
| GAP-organize.field-name-conflicts | [ ] Rename or merge colliding field names when combining | P1 | pending | REC-P04 |
| GAP-organize.insert-by-drop | [ ] Insert by dropping files onto the page grid | P1 | pending | REC-P02 |
| GAP-organize.insert-from-clipboard | [ ] Insert pages from the clipboard | P1 | pending |  |
| GAP-organize.page-range-selection | [ ] Select by range, odd/even, landscape/portrait | P1 | pending | REC-P01 |
| GAP-organize.page-tab-order | [ ] Page tab order property | P1 | pending |  |
| GAP-organize.struct-tree-merge | [ ] Merge structure trees when combining | P1 | pending | REC-P05 |
| GAP-print.color-management | [ ] Colour management settings (working spaces, intents) | P1 | pending |  |
| GAP-print.color-warnings | [ ] Overprint and rich-black warnings | P1 | pending |  |
| GAP-print.fix-hairlines | [ ] Fix hairlines | P1 | pending |  |
| GAP-print.grayscale | [ ] Print in grayscale | P1 | pending | REC-Q06 |
| GAP-print.object-inspector | [ ] Object inspector | P1 | pending |  |
| GAP-print.page-setup | [ ] Page setup | P1 | pending | REC-Q05 |
| GAP-print.print-as-image | [ ] Print as image | P1 | pending | REC-Q06 |
| GAP-protect.attachment-trust | [ ] Block opening risky attachment types | P1 | pending | REC-S02 |
| GAP-protect.redact-pattern-locales | [ ] Pattern sets per locale | P1 | pending | REC-S04 |
| GAP-protect.redaction-codes | [ ] Redaction code sets (e.g. FOIA exemptions) | P1 | pending |  |
| GAP-protect.url-access-control | [ ] Control internet access from PDFs | P1 | pending | REC-S03 |
| GAP-sign.compare-signed-version | [ ] Compare signed version with the current one | P1 | pending | REC-D01 |
| GAP-sign.document-timestamp | [ ] Add a document timestamp (RFC 3161) | P1 | pending |  |
| GAP-sign.field-mdp | [ ] Field locks (FieldMDP) | P1 | pending | REC-F08; REC-D05 |
| GAP-sign.lock-after-signing | [ ] Lock document or fields after signing | P1 | pending | REC-D05 |
| GAP-sign.os-trust | [ ] Trust the operating system's root certificates | P1 | pending | REC-D02 |
| GAP-sign.signature-appearance | [ ] Configure signature appearance (text, graphic, name) | P1 | pending | REC-D06 |
| GAP-sign.timestamp-servers | [ ] Configure timestamp servers | P1 | pending | REC-D02 |
| GAP-sign.trust-import | [ ] Import trusted certificates and set trust | P1 | pending | REC-D02 |
| GAP-sign.verification-time | [ ] Verification time (signing time, timestamp, now) | P1 | pending |  |
| GAP-view.advanced-search | [ ] Advanced search window | P1 | pending | REC-V01 |
| GAP-view.multiple-windows | [ ] Multiple windows; drag a tab out into a window | P1 | pending | REC-V04 |
| GAP-view.search-folder | [ ] Search all PDFs in a folder | P1 | pending | REC-V01 |
| REC-A03 | [ ] Reading order Tags and Content remediation tools | P1 | pending | a11y.reading-order-tool a11y.tags-panel a11y.content-panel a11y.order-panel |
| REC-A05 | [ ] Accessible table editor and header associations | P1 | pending | a11y.table-editor |
| REC-A06 | [ ] Guided make-accessible workflow and reports | P1 | pending | a11y.make-accessible-action a11y.setup-assistant |
| REC-A09 | [ ] PDF/UA-1 and PDF/UA-2 validation adapters | P1 | pending | optimize.pdfua-validate |
| REC-A10 | [ ] Translation quality and non-Latin font coverage gates | P1 | pending | misc.prefs-language |
| REC-B01 | [x] Complete tool coverage for shipped GUI workflows | P1 | complete | misc.cli-completeness |
| REC-B04 | [ ] Folder watch and recursive batch workflows | P1 | in_progress | misc.batch-processing |
| REC-B05 | [ ] Portable workflow presets and action library | P1 | pending | misc.action-wizard-manage misc.custom-commands |
| REC-B06 | [ ] Checkpoint resume retry and idempotency | P1 | pending | '- |
| REC-B10 | [ ] Machine-readable validation and evidence artifacts | P1 | pending | '- |
| REC-C02 | [ ] Reusable team markup and stamp libraries | P1 | pending | comment.stamps-manage misc.custom-tools |
| REC-C03 | [ ] Advanced comment filtering and saved views | P1 | pending | comment.search-comments |
| REC-C04 | [ ] Comment status owner deadline and resolution | P1 | pending | '- |
| REC-C05 | [ ] Comment summaries with page context | P1 | pending | comment.summarize |
| REC-C06 | [ ] Import selected comments from revised PDFs | P1 | pending | comment.import-from-pdf comment.export-selected |
| REC-C07 | [ ] Migrate comments to revised drawings | P1 | pending | comment.migrate |
| REC-C10 | [ ] Read-only final review export versus editable original | P1 | pending | '- |
| REC-D02 | [ ] Trusted roots and explicit timestamp configuration | P1 | pending | sign.trust-import sign.timestamp-servers sign.os-trust |
| REC-D05 | [ ] Signature field-lock and certification preview | P1 | pending | sign.lock-after-signing sign.field-mdp sign.preview-mode |
| REC-D06 | [ ] Configurable reusable signature appearances | P1 | pending | sign.signature-appearance |
| REC-D10 | [ ] Signature evidence package and verification report | P1 | pending | '- |
| REC-E02 | [ ] Arabic and mixed-script editing with correct search/copy | P1 | pending | edit.rtl-cjk-editing |
| REC-E04 | [ ] Find and replace with preview | P1 | pending | edit.find-replace |
| REC-E05 | [ ] Per-character rich formatting and paragraph controls | P1 | pending | edit.line-paragraph-spacing edit.lists edit.text-super-subscript |
| REC-E07 | [ ] Crop replace and relink existing images | P1 | pending | edit.image-crop edit.image-external-editor |
| REC-E08 | [ ] Arrange align distribute and group objects | P1 | pending | edit.arrange-objects edit.align-distribute-objects edit.edit-object-tool |
| REC-E10 | [ ] Preserve document tags and reading order during edits | P1 | pending | edit.keep-tags-on-edit |
| REC-E11 | [ ] Reusable headers footers watermarks and Bates profiles | P1 | pending | edit.decoration-profiles edit.bates-numbering edit.header-footer-shrink |
| REC-E12 | [ ] Named snapshots and before/after edit inspection | P1 | pending | core.history-panel |
| REC-F02 | [ ] Better automatic field detection and correction | P1 | pending | form.auto-detect-fields |
| REC-F03 | [ ] Field layout tools and repeated grids | P1 | pending | form.multiple-copies form.show-tab-numbers |
| REC-F04 | [ ] Encrypted local autofill profiles | P1 | pending | form.auto-complete |
| REC-F05 | [ ] Reusable bilingual business form templates | P1 | pending | '- |
| REC-F06 | [ ] Safe form submission with destination preview | P1 | pending | form.submit-form |
| REC-F08 | [ ] Field locks and signature dependencies | P1 | pending | form.props-signed sign.field-mdp |
| REC-F09 | [ ] XFA capability detection flattening and fallback | P1 | pending | form.xfa-static form.xfa-dynamic form.xfa-flatten |
| REC-H01 | [ ] One Share/Send workflow with explicit output type | P1 | pending | '- |
| REC-H02 | [ ] Send a copy through native email/share sheet | P1 | pending | '- |
| REC-H03 | [ ] Compress-to-email copy and page-range sharing | P1 | pending | '- |
| REC-H05 | [ ] Offline review package with PDF XFDF and manifest | P1 | pending | '- |
| REC-I01 | [ ] Extend existing Nextcloud host integration safely | P1 | pending | '- |
| REC-I04 | [ ] SMB WebDAV and local network share robustness | P1 | pending | '- |
| REC-I05 | [ ] Outlook email attachment workflow | P1 | pending | '- |
| REC-I06 | [ ] Explorer/Finder quick actions and thumbnails | P1 | pending | '- |
| REC-I07 | [ ] Company template and preset distribution | P1 | pending | '- |
| REC-N01 | [ ] Drawing-set register with sheet and revision metadata | P1 | pending | '- |
| REC-N02 | [ ] Aligned colour overlays and visual drawing comparison | P1 | pending | misc.compare-scanned misc.compare-filters |
| REC-N05 | [ ] Calibrated multi-viewport measurements and units | P1 | pending | comment.measure-scale comment.measure-distance |
| REC-N08 | [ ] RFIs submittals and punch-list issue pins | P1 | pending | '- |
| REC-N09 | [ ] Controlled transmittals and approval stamps | P1 | pending | '- |
| REC-O01 | [ ] Arabic and bilingual OCR engine support | P1 | pending | ocr.ocr-languages ocr.ocr-engines |
| REC-O02 | [ ] Accented Latin and additional language packs | P1 | pending | ocr.ocr-languages |
| REC-O03 | [ ] Rotation detection and deskew | P1 | pending | ocr.rotation-detection ocr.deskew |
| REC-O04 | [ ] Despeckle background shadow and perspective cleanup | P1 | pending | ocr.despeckle ocr.background-removal ocr.edge-shadow-removal ocr.camera-perspective |
| REC-O05 | [ ] Low-confidence OCR correction interface | P1 | pending | ocr.correct-recognized-text |
| REC-O07 | [ ] Batch OCR queue with resume and language presets | P1 | pending | misc.batch-processing |
| REC-O08 | [ ] Native scanner acquisition and feeder support | P1 | pending | ocr.scanner-acquire ocr.scan-presets ocr.scan-append |
| REC-O12 | [ ] OCR quality and duplicate-layer health report | P1 | pending | ocr.searchable-image |
| REC-P01 | [ ] Complete page-range selection and validation | P1 | pending | organize.page-range-selection |
| REC-P02 | [ ] Drag or copy pages across open documents | P1 | pending | organize.drag-pages-between-documents organize.insert-by-drop |
| REC-P03 | [ ] Safe split naming and multi-file splitting | P1 | pending | organize.split-naming organize.split-multiple-files |
| REC-P05 | [ ] Preserve tags bookmarks and internal links while merging | P1 | pending | organize.struct-tree-merge |
| REC-P06 | [ ] Resize pages and remove white margins | P1 | pending | organize.change-page-size organize.remove-white-margins |
| REC-P07 | [ ] Attachment and associated-file management | P1 | pending | organize.attachments-add organize.attachments-delete organize.associated-files |
| REC-P08 | [ ] Document-set manifest and cover/index generation | P1 | pending | '- |
| REC-Q02 | [ ] Complete PDF/A validation and conversion coverage | P1 | pending | optimize.pdfa-validate optimize.pdfa-convert |
| REC-Q06 | [ ] Print-as-image and raster grayscale fallback | P1 | pending | print.print-as-image print.grayscale |
| REC-R11 | [ ] Privacy-preserving diagnostic export | P1 | pending | '- |
| REC-S04 | [ ] Locale-aware PII search and partial redaction | P1 | pending | protect.redact-pattern-locales protect.redact-partial-words |
| REC-S05 | [ ] Batch folder redaction with reports | P1 | pending | protect.redact-folder protect.redact-filename-suffix |
| REC-S07 | [ ] Managed document security presets | P1 | pending | protect.security-policies |
| REC-T02 | [ ] MSI silent installation uninstall and managed update policy | P1 | pending | '- |
| REC-T03 | [ ] Portable and offline-install packages | P1 | pending | '- |
| REC-T04 | [ ] Administrator-managed security and provider settings | P1 | pending | '- |
| REC-T07 | [ ] Accessible onboarding and workflow guides | P1 | pending | '- |
| REC-T10 | [ ] Support/export compatibility repair assistant | P1 | pending | '- |
| REC-V01 | [ ] Search all open documents and local folders | P1 | pending | view.advanced-search view.search-folder |
| REC-V02 | [ ] Search comments bookmarks and attachments metadata | P1 | pending | view.find-in-comments-bookmarks comment.search-comments |
| REC-V04 | [ ] Split view and tear-out document windows | P1 | pending | view.split-window view.multiple-windows |
| REC-V05 | [ ] Synchronized side-by-side comparison | P1 | pending | misc.compare-side-by-side |
| REC-V06 | [ ] Pinned favorite and recent-tool shortcuts | P1 | pending | view.customize-quick-tools misc.custom-tools |
| REC-V07 | [ ] Task-first Home and command discovery | P1 | pending | view.home-view |
| REC-V08 | [ ] Remember per-document reading state safely | P1 | pending | '- |
| REC-V09 | [ ] Accessible reflow and reading mode | P1 | pending | view.reflow a11y.reflow-tagged |
| REC-V10 | [ ] High-contrast reading colours that survive annotation | P1 | pending | a11y.replace-page-colors |
| REC-V11 | [ ] RTL reading order across spreads and navigation | P1 | pending | edit.rtl-cjk-editing |
| REC-V12 | [ ] Actionable errors progress and inline help | P1 | pending | '- |
| REC-W05 | [ ] Progressive rendering and bandwidth-conscious opening | P1 | pending | core.linearization core.lazy-loading |
| REC-W06 | [ ] Print handoff with truthful browser limitations | P1 | pending | '- |
| REC-W08 | [ ] Mobile-responsive browser reading and review | P1 | pending | '- |
| REC-W09 | [ ] Background worker isolation and job throttling | P1 | pending | '- |
| REC-X01 | [ ] High-fidelity Word export with layout options | P1 | pending | create.export-docx |
| REC-X02 | [ ] PDF tables to Excel or CSV | P1 | pending | create.export-xlsx |
| REC-X04 | [ ] Office-to-PDF local conversion provider | P1 | pending | create.from-office |
| REC-X07 | [ ] Reusable per-format export presets | P1 | pending | create.export-settings |
| REC-X08 | [ ] Smart size-target compression with comparison preview | P1 | pending | optimize.optimizer optimize.optimizer-presets |
| REC-X09 | [ ] Automatic OCR-on-export for image-only pages | P1 | pending | create.export-ocr |
| GAP-a11y.content-panel | [ ] Content panel | P2 | pending | REC-A03 |
| GAP-a11y.reflow-tagged | [ ] Reflow tagged content | P2 | pending | REC-V09 |
| GAP-a11y.replace-page-colors | [ ] Replace page colours (high contrast) | P2 | pending | REC-V10 |
| GAP-a11y.setup-assistant | [ ] Accessibility setup assistant | P2 | pending | REC-A06 |
| GAP-a11y.table-editor | [ ] Table editor (headers, scope, spans) | P2 | pending | REC-A05 |
| GAP-comment.export-selected | [ ] Export selected comments | P2 | pending | REC-C06 |
| GAP-comment.import-from-pdf | [ ] Import comments from another PDF | P2 | pending | REC-C06 |
| GAP-comment.measure-distance | [ ] Distance measuring tool | P2 | pending | REC-N05 |
| GAP-comment.measure-scale | [ ] Scale ratio and calibration per viewport | P2 | pending | REC-N05 |
| GAP-comment.stamps-manage | [ ] Manage stamp categories and imports | P2 | pending | REC-C02 |
| GAP-core.history-panel | [ ] History panel with named snapshots | P2 | pending | REC-E12 |
| GAP-create.export-settings | [ ] Per-format export settings | P2 | pending | REC-X07 |
| GAP-create.from-office | [ ] Create PDF from Office documents (LibreOffice sidecar) | P2 | pending | REC-X04 |
| GAP-edit.decoration-profiles | [ ] Saved header/footer and watermark settings | P2 | pending | REC-E11 |
| GAP-edit.find-replace | [ ] Find and replace in edit mode | P2 | pending | REC-E04 |
| GAP-edit.header-footer-shrink | [ ] Shrink document to avoid overwriting content | P2 | pending | REC-E11 |
| GAP-edit.image-external-editor | [ ] Edit an image in an external application | P2 | pending | REC-E07 |
| GAP-edit.text-super-subscript | [ ] Superscript and subscript | P2 | pending | REC-E05 |
| GAP-form.auto-complete | [ ] Auto-complete from previous entries | P2 | pending | REC-F04 |
| GAP-form.multiple-copies | [ ] Create multiple copies of a field in a grid | P2 | pending | REC-F03 |
| GAP-form.show-tab-numbers | [ ] Show tab numbers | P2 | pending | REC-F03 |
| GAP-form.xfa-flatten | [ ] Flatten XFA forms | P2 | pending | REC-F09 |
| GAP-misc.action-wizard-manage | [ ] Import, export, copy and delete actions | P2 | pending | REC-B05 |
| GAP-misc.compare-filters | [ ] Filter changes by type (text, images, formatting) | P2 | pending | REC-N02 |
| GAP-misc.compare-scanned | [ ] Compare scanned documents via OCR | P2 | pending | REC-N02 |
| GAP-misc.custom-tools | [ ] Custom tool sets | P2 | pending | REC-V06; REC-C02 |
| GAP-ocr.correct-recognized-text | [ ] Correct recognized text (low-confidence suspects) | P2 | pending | REC-O05 |
| GAP-ocr.edge-shadow-removal | [ ] Edge shadow removal | P2 | pending | REC-O04 |
| GAP-ocr.scan-append | [ ] Append scans to an existing PDF or split into files | P2 | pending | REC-O08 |
| GAP-ocr.scan-presets | [ ] Scan presets | P2 | pending | REC-O08 |
| GAP-ocr.scanner-acquire | [ ] Scan from TWAIN/WIA/ICA/SANE scanners | P2 | pending | REC-O08 |
| GAP-optimize.optimizer-presets | [ ] Optimizer presets | P2 | pending | REC-X08 |
| GAP-organize.associated-files | [ ] Associated files with relationships (PDF/A-3, PDF 2.0) | P2 | pending | REC-P07 |
| GAP-organize.attachments-add | [ ] Add file attachments | P2 | pending | REC-P07 |
| GAP-organize.attachments-delete | [ ] Delete attachments | P2 | pending | REC-P07 |
| GAP-organize.change-page-size | [ ] Change page size | P2 | pending | REC-P06 |
| GAP-organize.drag-pages-between-documents | [ ] Drag pages between documents | P2 | pending | REC-P02 |
| GAP-organize.remove-white-margins | [ ] Remove white margins | P2 | pending | REC-P06 |
| GAP-organize.split-multiple-files | [ ] Split multiple files in one run | P2 | pending | REC-P03 |
| GAP-organize.split-naming | [ ] Name split parts after bookmarks; never overwrite | P2 | pending | REC-P03 |
| GAP-print.paper-source-by-size | [ ] Choose paper source by PDF page size | P2 | pending | REC-Q05 |
| GAP-protect.protected-view | [ ] Open untrusted files in a restricted view | P2 | pending | REC-S02 |
| GAP-protect.redact-folder | [ ] Search and redact across a folder | P2 | pending | REC-S05 |
| GAP-protect.redact-partial-words | [ ] Redact part of a match (e.g. all but the last four digits) | P2 | pending | REC-S04 |
| GAP-protect.security-policies | [ ] Local security policies (saved presets) | P2 | pending | REC-S07 |
| GAP-sign.preview-mode | [ ] Preview document mode before signing | P2 | pending | REC-D05 |
| GAP-view.check-for-updates | [ ] Help ▸ Check for updates | P2 | pending | REC-R10 |
| GAP-view.customize-quick-tools | [ ] Customise the quick-action toolbar and pinned tools | P2 | pending | REC-V06 |
| GAP-view.find-in-comments-bookmarks | [ ] Find in comments and bookmarks | P2 | pending | REC-V02 |
| GAP-view.reflow | [ ] Reflow text to the window width | P2 | pending | REC-V09 |
| GAP-view.split-window | [ ] Split window (two panes on one document) | P2 | pending | REC-V04 |
| GAP-comment.migrate | [ ] Migrate comments to a revised document | P3 | pending | REC-C07 |
| GAP-protect.redact-filename-suffix | [ ] Add a suffix to redacted file names | P3 | pending | REC-S05 |

## Advanced (210 records)

implemented: 1, pending: 209

| ID | TODO | Priority | Status | Related tasks |
|---|---|---|---|---|
| GAP-form.js-host | [ ] JavaScript engine with the Acrobat object model subset | P0 | implemented | REC-F10 |
| REC-H11 | [ ] Version history and optimistic concurrency for shared files | P0 | pending | '- |
| GAP-a11y.autotag | [ ] Automatically tag a document | P1 | pending | REC-A04 |
| GAP-a11y.autotag-fields | [ ] Autotag form fields | P1 | pending | REC-A04 |
| GAP-core.open-public-key | [ ] Open certificate-encrypted (public-key handler) documents | P1 | pending | REC-Q08 |
| GAP-create.export-accessible-text | [ ] Export accessible text (from tags) | P1 | pending | REC-X06 |
| GAP-create.export-pptx | [ ] Export to PowerPoint (.pptx) | P1 | pending | REC-X03 |
| GAP-edit.vector-edit | [ ] Select, move, scale, recolour and delete vector paths | P1 | pending | REC-E09 |
| GAP-form.js-debugger | [ ] JavaScript debugger | P1 | pending | REC-F10 |
| GAP-ocr.editable-text-output | [ ] Editable text and images output | P1 | pending | REC-O06 |
| GAP-ocr.ocr-web | [ ] OCR in the browser | P1 | pending | REC-O09 |
| GAP-optimize.pdfx-convert | [ ] Save as PDF/X (1a, 3, 4) | P1 | pending | REC-Q03 |
| GAP-optimize.pdfx-validate | [ ] Verify PDF/X compliance | P1 | pending | REC-Q03 |
| GAP-optimize.preflight | [ ] Preflight analysis | P1 | pending | REC-Q01 |
| GAP-optimize.preflight-fix | [ ] Preflight analyze and fix | P1 | pending | REC-Q01 |
| GAP-optimize.preflight-profiles | [ ] Built-in preflight profiles | P1 | pending | REC-Q01 |
| GAP-print.convert-colors | [ ] Convert colours | P1 | pending | REC-Q07 |
| GAP-print.ink-manager | [ ] Ink manager | P1 | pending | REC-Q07 |
| GAP-print.output-preview | [ ] Output preview | P1 | pending | REC-Q04 |
| GAP-print.overprint-preview | [ ] Overprint preview | P1 | pending | REC-Q04 |
| GAP-print.printer-marks | [ ] Add printer marks (crop, bleed, registration, colour bars) | P1 | pending | REC-Q07 |
| GAP-print.separations | [ ] Separations preview with area coverage | P1 | pending | REC-Q04 |
| GAP-print.total-area-coverage | [ ] Total area coverage warning | P1 | pending | REC-Q07 |
| GAP-protect.certificate-encryption | [ ] Encrypt with certificates for recipients | P1 | pending | REC-S06 |
| GAP-protect.recipient-permissions | [ ] Per-recipient permissions for certificate security | P1 | pending | REC-S06 |
| GAP-sign.ltv | [ ] Long-term validation (DSS/VRI) | P1 | pending | REC-D03 |
| GAP-sign.ocsp-crl | [ ] Revocation checking (OCSP and CRL) | P1 | pending | REC-D03 |
| GAP-sign.pades-blta | [ ] PAdES B-LT and B-LTA | P1 | pending | REC-D03 |
| GAP-sign.pades-bt | [ ] PAdES B-T (signature timestamp) | P1 | pending | REC-D03 |
| GAP-sign.pkcs11 | [ ] Sign with PKCS#11 tokens and smart cards | P1 | pending | REC-D04 |
| GAP-sign.web-signing | [ ] Sign in the browser with a PKCS#12 file | P1 | pending | REC-D08 |
| GAP-a11y.create-tag-from-selection | [ ] Create a tag from a selection | P2 | pending |  |
| GAP-a11y.find-untagged | [ ] Find unmarked content, comments and links | P2 | pending |  |
| GAP-a11y.keyboard-selection-cursor | [ ] Always show the keyboard selection cursor | P2 | pending |  |
| GAP-a11y.read-aloud | [ ] Read out loud (platform TTS) | P2 | pending | REC-A07 |
| GAP-a11y.read-aloud-options | [ ] Read-aloud voice, pitch and speed | P2 | pending | REC-A07 |
| GAP-a11y.role-map | [ ] Role map editor | P2 | pending |  |
| GAP-comment.connector-lines | [ ] Connector lines between markups and pop-ups | P2 | pending |  |
| GAP-comment.image-comment | [ ] Add an image as a comment | P2 | pending | REC-C09 |
| GAP-comment.stamps-rotate | [ ] Rotate stamps with a handle | P2 | pending |  |
| GAP-core.deterministic-save | [ ] Deterministic full-save mode | P2 | pending | REC-Q10 |
| GAP-core.pdf20-dpart | [ ] PDF 2.0 document parts (DPart) | P2 | pending |  |
| GAP-create.export-eps | [ ] Export to EPS | P2 | pending |  |
| GAP-create.export-jpeg2000 | [ ] Export pages as JPEG 2000 | P2 | pending |  |
| GAP-create.export-ps | [ ] Export to PostScript | P2 | pending |  |
| GAP-create.export-xml | [ ] Export to XML | P2 | pending |  |
| GAP-create.from-html | [ ] Create PDF from an HTML file | P2 | pending | REC-X05 |
| GAP-create.from-markdown | [ ] Create PDF from Markdown | P2 | pending | REC-X06 |
| GAP-create.from-web-page | [ ] Create PDF from a web page URL | P2 | pending | REC-X05 |
| GAP-create.image-conversion-options | [ ] Image compression options when converting | P2 | pending |  |
| GAP-edit.action-launch | [ ] Open-a-file action | P2 | pending |  |
| GAP-edit.action-named | [ ] Execute-a-menu-item action (safe list) | P2 | pending |  |
| GAP-edit.action-set-ocg-state | [ ] Set-layer-visibility action | P2 | pending |  |
| GAP-edit.object-properties | [ ] Object properties (colour space, font, convert colour) | P2 | pending | REC-E09 |
| GAP-edit.remove-all-links | [ ] Remove all links | P2 | pending |  |
| GAP-edit.rotated-text-editing | [ ] Edit rotated text | P2 | pending | REC-E06 |
| GAP-edit.spell-check | [ ] Spell check in comments, form fields and edited text | P2 | pending |  |
| GAP-edit.spell-dictionaries | [ ] Spelling dictionaries per language and a user dictionary | P2 | pending |  |
| GAP-form.add-barcode-field | [ ] Barcode fields (PDF417, QR, Data Matrix) | P2 | pending |  |
| GAP-form.edit-all-javascripts | [ ] Edit all JavaScripts in one editor | P2 | pending | REC-F10 |
| GAP-form.props-selection-change | [ ] Field properties: selection change | P2 | pending |  |
| GAP-form.rich-text-fields | [ ] Rich-text field values | P2 | pending |  |
| GAP-form.xfa-data | [ ] XFA XML data import and export | P2 | pending |  |
| GAP-misc.action-javascript-step | [ ] Execute JavaScript step | P2 | pending |  |
| GAP-misc.action-prompt-steps | [ ] Prompt-user and instruction steps | P2 | pending |  |
| GAP-misc.action-publish-web | [ ] Built-in action: prepare for web publishing | P2 | pending |  |
| GAP-misc.admin-preferences | [ ] Admin-deployable preference defaults | P2 | pending |  |
| GAP-misc.compare-page-ranges | [ ] Compare page ranges | P2 | pending |  |
| GAP-misc.prefs-content-editing | [ ] Preferences: content editing | P2 | pending |  |
| GAP-misc.prefs-convert | [ ] Preferences: convert to and from PDF | P2 | pending |  |
| GAP-misc.prefs-full-screen | [ ] Preferences: full screen | P2 | pending |  |
| GAP-misc.prefs-measuring | [ ] Preferences: measuring | P2 | pending |  |
| GAP-misc.prefs-reading | [ ] Preferences: reading | P2 | pending |  |
| GAP-misc.prefs-search | [ ] Preferences: search | P2 | pending |  |
| GAP-misc.prefs-spelling | [ ] Preferences: spelling | P2 | pending |  |
| GAP-misc.prefs-units-guides | [ ] Preferences: units and guides | P2 | pending |  |
| GAP-misc.rtl-ui | [ ] Right-to-left user interface | P2 | pending |  |
| GAP-ocr.adaptive-compression | [ ] Adaptive (MRC) compression of scans | P2 | pending | REC-O11 |
| GAP-ocr.camera-document-type | [ ] Camera image document types (whiteboard, card, form) | P2 | pending |  |
| GAP-ocr.descreen | [ ] Descreen | P2 | pending |  |
| GAP-ocr.ocr-downsample | [ ] Downsample images during OCR | P2 | pending | REC-O11 |
| GAP-ocr.scan-pdfa | [ ] Make scans PDF/A compliant | P2 | pending |  |
| GAP-optimize.batch-optimize | [ ] Optimize multiple files | P2 | pending |  |
| GAP-optimize.discard-external-refs | [ ] Discard external cross-references | P2 | pending |  |
| GAP-optimize.discard-form-actions | [ ] Discard form submit, import and reset actions | P2 | pending |  |
| GAP-optimize.discard-hidden-layers | [ ] Discard hidden layers and flatten visible ones | P2 | pending |  |
| GAP-optimize.discard-search-index | [ ] Discard embedded search index | P2 | pending |  |
| GAP-optimize.optimize-content | [ ] Optimize page content streams | P2 | pending |  |
| GAP-optimize.pdfe | [ ] PDF/E | P2 | pending |  |
| GAP-optimize.pdfvt | [ ] PDF/VT | P2 | pending |  |
| GAP-optimize.preflight-custom-profiles | [ ] Create and edit custom profiles | P2 | pending |  |
| GAP-optimize.preflight-droplets | [ ] Preflight droplets and batch preflight | P2 | pending |  |
| GAP-optimize.preflight-profile-exchange | [ ] Import, export and lock profiles | P2 | pending |  |
| GAP-optimize.preflight-snap-view | [ ] Snap view of a flagged object | P2 | pending |  |
| GAP-optimize.remove-standards-id | [ ] Remove PDF/A or PDF/X identification | P2 | pending |  |
| GAP-optimize.unembed-fonts | [ ] Unembed fonts | P2 | pending |  |
| GAP-organize.attachments-description | [ ] Edit attachment descriptions | P2 | pending |  |
| GAP-organize.bookmark-appearance | [ ] Bookmark style and colour | P2 | pending |  |
| GAP-organize.combine-options | [ ] Combine options (file size, convert to PDF/A, include open files) | P2 | pending |  |
| GAP-organize.custom-properties | [ ] Custom document properties | P2 | pending |  |
| GAP-organize.insert-from-scanner | [ ] Insert pages from a scanner | P2 | pending |  |
| GAP-organize.insert-from-web | [ ] Insert pages from a web page | P2 | pending |  |
| GAP-organize.page-actions | [ ] Page open/close actions | P2 | pending |  |
| GAP-organize.page-transitions | [ ] Page transitions | P2 | pending |  |
| GAP-organize.portfolio-extract | [ ] Extract files from a portfolio | P2 | pending | REC-P09 |
| GAP-organize.portfolio-view | [ ] View PDF Portfolios as a file list | P2 | pending | REC-P09 |
| GAP-organize.print-presets | [ ] Print dialog presets in document properties | P2 | pending |  |
| GAP-organize.xmp-editor | [ ] Additional metadata (XMP) editor | P2 | pending |  |
| GAP-print.advanced-print-separations | [ ] Print separations and in-RIP separations | P2 | pending |  |
| GAP-print.flattener-preview | [ ] Flattener preview | P2 | pending |  |
| GAP-print.ink-aliases | [ ] Ink aliases and spot-to-process | P2 | pending |  |
| GAP-print.postscript-output | [ ] PostScript Level 3 output | P2 | pending |  |
| GAP-print.print-marks-bleeds | [ ] Marks and bleeds when printing | P2 | pending |  |
| GAP-print.print-with-comment-summary | [ ] Print with a comments summary | P2 | pending |  |
| GAP-print.simulate-paper-ink | [ ] Simulate paper colour and black ink | P2 | pending |  |
| GAP-protect.encrypt-attachments-only | [ ] Encrypt only file attachments | P2 | pending |  |
| GAP-protect.redact-ai-suggestions | [ ] Suggest sensitive content to redact via an AI provider | P2 | pending | REC-Z04 |
| GAP-sign.clear-signature | [ ] Clear an unsaved signature; clear all signature fields | P2 | pending |  |
| GAP-sign.qualified-labels | [ ] Show qualified signature/seal labels | P2 | pending |  |
| GAP-sign.seed-values | [ ] Signature seed values | P2 | pending |  |
| GAP-view.auto-scroll | [ ] Automatic scrolling | P2 | pending |  |
| GAP-view.copy-with-layout | [ ] Copy text keeping layout | P2 | pending |  |
| GAP-view.cursor-coordinates | [ ] Cursor coordinates | P2 | pending |  |
| GAP-view.destinations-panel | [ ] Named destinations panel | P2 | pending |  |
| GAP-view.dynamic-zoom | [ ] Dynamic zoom (drag to zoom) | P2 | pending |  |
| GAP-view.embedded-index | [ ] Embedded search index | P2 | pending |  |
| GAP-view.full-screen-presentation | [ ] Full-screen presentation options (auto-advance, loop, click to advance) | P2 | pending |  |
| GAP-view.grid | [ ] Grid and snap to grid | P2 | pending |  |
| GAP-view.guides | [ ] Guides | P2 | pending |  |
| GAP-view.highlight-current-bookmark | [ ] Highlight the current bookmark | P2 | pending |  |
| GAP-view.layers-reset | [ ] Reset layers to initial visibility; list for all or current pages | P2 | pending |  |
| GAP-view.line-weights | [ ] Show line weights | P2 | pending |  |
| GAP-view.loupe | [ ] Loupe magnifier tool | P2 | pending |  |
| GAP-view.page-gaps | [ ] Show or hide gaps between pages | P2 | pending |  |
| GAP-view.pan-and-zoom | [ ] Pan and zoom overview window | P2 | pending |  |
| GAP-view.pdfa-view-mode | [ ] Read-only view for PDF/A files with an Enable editing bar | P2 | pending |  |
| GAP-view.rulers | [ ] Rulers | P2 | pending |  |
| GAP-view.search-boolean | [ ] Boolean, proximity and stemming search | P2 | pending |  |
| GAP-view.search-index | [ ] Build and search a full-text index across files | P2 | pending | REC-V03 |
| GAP-view.show-page-boxes | [ ] Show art, trim and bleed boxes | P2 | pending |  |
| GAP-view.single-key-accelerators | [ ] Single-key tool accelerators | P2 | pending |  |
| GAP-view.spreadsheet-split | [ ] Spreadsheet split (four synchronised panes) | P2 | pending |  |
| REC-A04 | [ ] Automatic tagging with mandatory review | P2 | pending | a11y.autotag a11y.autotag-fields |
| REC-A07 | [ ] Read aloud with word/page tracking | P2 | pending | a11y.read-aloud a11y.read-aloud-options |
| REC-B08 | [ ] Optional authenticated service API and webhooks | P2 | pending | '- |
| REC-C08 | [ ] Comfortable pen input and palm rejection | P2 | pending | '- |
| REC-C09 | [ ] Image/photo/audio comments with transcripts | P2 | pending | comment.image-comment comment.record-audio |
| REC-D03 | [ ] Complete PAdES timestamp and long-term-validation workflows | P2 | pending | sign.pades-bt sign.ltv sign.pades-blta sign.ocsp-crl |
| REC-D04 | [ ] PKCS#11 tokens and smart-card support | P2 | pending | sign.pkcs11 |
| REC-D07 | [ ] Multi-recipient signing envelopes | P2 | pending | sign.request-esignatures |
| REC-D08 | [ ] Browser signing with strong key-handling policy | P2 | pending | sign.web-signing |
| REC-E03 | [ ] Complete CJK and complex-script editing coverage | P2 | pending | edit.rtl-cjk-editing |
| REC-E06 | [ ] Rotated text editing and move/resize | P2 | pending | edit.rotated-text-editing |
| REC-E09 | [ ] General vector object editing | P2 | pending | edit.vector-edit edit.object-properties |
| REC-F07 | [ ] Collect responses and export a clean dataset | P2 | pending | form.distribute-track |
| REC-F10 | [ ] Safe script inspection debugging and trust controls | P2 | pending | form.js-host form.js-debugger form.edit-all-javascripts |
| REC-H06 | [ ] Protected recipient-specific links with expiry/revocation | P2 | pending | misc.share-links |
| REC-H07 | [ ] Recipient roles and domain-limited guest review | P2 | pending | '- |
| REC-H08 | [ ] Web viewer for invited guests without editor installation | P2 | pending | '- |
| REC-H09 | [ ] Threaded reviews mentions and assigned tasks | P2 | pending | comment.shared-review comment.mentions-live-review |
| REC-H10 | [ ] Review dashboard deadlines reminders and digest | P2 | pending | comment.review-tracker |
| REC-H12 | [ ] Tamper-evident activity and approval event log | P2 | pending | '- |
| REC-H14 | [ ] Offline comments queue and reconnect reconciliation | P2 | pending | '- |
| REC-H15 | [ ] Self-hosted and approved-region sharing providers | P2 | pending | misc.share-links misc.document-cloud-storage |
| REC-H16 | [ ] Cloud-drive check-in/out and change notifications | P2 | pending | misc.connected-storage |
| REC-H17 | [ ] Preview-scoped project links and QR handoff | P2 | pending | '- |
| REC-H18 | [ ] Upload/request-files portal for suppliers | P2 | pending | '- |
| REC-H19 | [ ] Watermarked recipient view and download policy | P2 | pending | '- |
| REC-H20 | [ ] Retention legal holds deletion and evidence export | P2 | pending | '- |
| REC-I02 | [ ] OneDrive SharePoint and Microsoft Teams handoff | P2 | pending | misc.connected-storage |
| REC-I03 | [ ] Google Drive and Workspace handoff | P2 | pending | misc.connected-storage |
| REC-I08 | [ ] Power Automate and no-code connector | P2 | pending | '- |
| REC-I09 | [ ] DMS adapters for Aconex Procore or existing project system | P2 | pending | '- |
| REC-I10 | [ ] Accounting ERP and invoice-processing export | P2 | pending | '- |
| REC-N03 | [ ] Batch slip-sheeting with markup preservation | P2 | pending | '- |
| REC-N04 | [ ] Batch hyperlinks from sheet/detail references | P2 | pending | '- |
| REC-N06 | [ ] Count angle volume and formula takeoffs | P2 | pending | '- |
| REC-N07 | [ ] Quantity schedules and spreadsheet handoff | P2 | pending | '- |
| REC-N10 | [ ] As-built and O&M handover binder builder | P2 | pending | '- |
| REC-N11 | [ ] Site photo and location evidence linked to drawings | P2 | pending | '- |
| REC-N12 | [ ] Bilingual contract/tender comparison report | P2 | pending | '- |
| REC-O06 | [ ] True editable-text OCR output | P2 | pending | ocr.editable-text-output |
| REC-O09 | [ ] Browser OCR with explicit resource and privacy limits | P2 | pending | ocr.ocr-web |
| REC-O10 | [ ] Mobile camera scan to desktop handoff | P2 | pending | '- |
| REC-O11 | [ ] Scan compression and searchable-PDF size presets | P2 | pending | ocr.adaptive-compression ocr.ocr-downsample |
| REC-P09 | [ ] Portfolio viewing and safe extraction | P2 | pending | organize.portfolio-view organize.portfolio-extract |
| REC-P10 | [ ] Duplicate blank and missing-page detection | P2 | pending | '- |
| REC-Q01 | [ ] General preflight profiles and fixups | P2 | pending | optimize.preflight optimize.preflight-fix optimize.preflight-profiles |
| REC-Q03 | [ ] PDF/X and production print preflight | P2 | pending | optimize.pdfx-validate optimize.pdfx-convert |
| REC-Q04 | [ ] Output preview overprint and separation tools | P2 | pending | print.output-preview print.separations print.overprint-preview |
| REC-Q07 | [ ] Advanced colour conversion ink limits and print marks | P2 | pending | print.convert-colors print.ink-manager print.printer-marks print.total-area-coverage |
| REC-Q08 | [ ] Certificate-encrypted and legacy document compatibility | P2 | pending | core.open-public-key core.usage-rights-preserve |
| REC-Q09 | [ ] PDF/A-3 associated XML e-invoice packaging | P2 | pending | optimize.einvoice-pdfa3 |
| REC-Q10 | [ ] Deterministic PDF serialization and web linearization | P2 | pending | core.deterministic-save core.linearization |
| REC-S06 | [ ] Recipient-certificate encryption | P2 | pending | protect.certificate-encryption protect.recipient-permissions |
| REC-S10 | [ ] Purview sensitivity-label integration | P2 | pending | protect.mip-labels |
| REC-T05 | [ ] Optional SSO MFA and tenant provisioning for collaboration | P2 | pending | '- |
| REC-T08 | [ ] Consent-only product health metrics | P2 | pending | '- |
| REC-V03 | [ ] Persistent local full-text search index | P2 | pending | view.search-index |
| REC-W04 | [ ] Offline-capable installable web app | P2 | pending | '- |
| REC-W10 | [ ] Page/comment deep links tied to document revision | P2 | pending | '- |
| REC-X03 | [ ] PDF slides to PowerPoint | P2 | pending | create.export-pptx |
| REC-X05 | [ ] HTML and URL-to-PDF with isolated fetching | P2 | pending | create.from-html create.from-web-page |
| REC-X06 | [ ] Markdown and accessible text export/import | P2 | pending | create.from-markdown create.export-accessible-text |
| REC-X10 | [ ] Structured JSON and region-based extraction | P2 | pending | '- |
| REC-Z04 | [ ] AI-assisted PII marking with human apply step | P2 | pending | protect.redact-ai-suggestions |
| GAP-comment.record-audio | [ ] Sound comments | P3 | pending | REC-C09 |
| GAP-core.usage-rights-preserve | [ ] Preserve usage-rights (UR3) signatures from Reader-extended files | P3 | pending | REC-Q08 |
| GAP-optimize.einvoice-pdfa3 | [ ] Embed e-invoice XML in PDF/A-3 | P3 | pending | REC-Q09 |
| GAP-protect.mip-labels | [ ] Open Microsoft Purview-protected PDFs and apply labels | P3 | pending | REC-S10 |

## Future (88 records)

pending: 65, scope_review: 23

| ID | TODO | Priority | Status | Related tasks |
|---|---|---|---|---|
| SCOPE-comment.enable-reader-commenting | [ ] Enable commenting and measuring in Reader (usage rights) | N/A | scope_review |  |
| SCOPE-comment.mentions-live-review | [ ] '@mentions, presence and live co-review | N/A | scope_review | REC-H09; REC-H13 |
| SCOPE-comment.review-tracker | [ ] Review tracker | N/A | scope_review | REC-H10 |
| SCOPE-comment.shared-review | [ ] Send for comments / shared review | N/A | scope_review | REC-H09 |
| SCOPE-create.cloud-office-conversion | [ ] Cloud conversion from the macOS Office add-in | N/A | scope_review |  |
| SCOPE-edit.adobe-express-edits | [ ] Adobe Express image edits (remove background, generative fill) | N/A | scope_review |  |
| SCOPE-form.autofill-profile | [ ] Autofill collection synced to an Adobe account | N/A | scope_review |  |
| SCOPE-form.distribute-track | [ ] Distribute and track forms, collect responses | N/A | scope_review | REC-F07 |
| SCOPE-form.web-forms | [ ] Acrobat Sign web forms | N/A | scope_review |  |
| SCOPE-misc.adobe-account | [ ] Adobe account sign-in | N/A | scope_review |  |
| SCOPE-misc.adobe-ai-assistant | [ ] Adobe AI Assistant | N/A | scope_review |  |
| SCOPE-misc.adobe-express | [ ] Adobe Express integration and generated images | N/A | scope_review |  |
| SCOPE-misc.connected-storage | [ ] Connected third-party storage accounts in-app | N/A | scope_review | REC-H16; REC-I02; REC-I03 |
| SCOPE-misc.cross-device-sync | [ ] Sync signatures, stamps and preferences across devices | N/A | scope_review |  |
| SCOPE-misc.document-cloud-storage | [ ] Adobe Document Cloud storage | N/A | scope_review | REC-H15 |
| SCOPE-misc.flash-swf | [ ] Flash/SWF content | N/A | scope_review |  |
| SCOPE-misc.pdf-spaces | [ ] PDF Spaces | N/A | scope_review |  |
| SCOPE-misc.share-links | [ ] Share links and invitations | N/A | scope_review | REC-H06; REC-H15 |
| SCOPE-ocr.adobe-scan-sync | [ ] Adobe Scan mobile capture sync | N/A | scope_review |  |
| SCOPE-protect.rights-management | [ ] Server-based rights management (AEM/LiveCycle) | N/A | scope_review |  |
| SCOPE-sign.aatl | [ ] Adobe Approved Trust List | N/A | scope_review |  |
| SCOPE-sign.cloud-signatures | [ ] Cloud signature (CSC) digital IDs via Adobe | N/A | scope_review | REC-D09 |
| SCOPE-sign.request-esignatures | [ ] Request e-signatures (Acrobat Sign) | N/A | scope_review | REC-D07 |
| REC-M07 | [ ] Secure receive-from and send-to OS share sheets | P1 | pending | '- |
| GAP-a11y.alt-text-suggestions | [ ] Suggest alternate text via an AI provider | P2 | pending | REC-Z05 |
| GAP-comment.geospatial | [ ] Geospatial location and measuring | P2 | pending | REC-Z10 |
| GAP-misc.ai-ask | [ ] Ask questions with citations to pages | P2 | pending | REC-Z01 |
| GAP-misc.ai-provider | [ ] AI provider interface (local model or own endpoint), off by default | P2 | pending | REC-Z01 |
| GAP-misc.ai-summary | [ ] Summarize a document | P2 | pending | REC-Z02 |
| GAP-sign.eutl | [ ] EU Trusted Lists | P2 | pending | REC-D09 |
| REC-M02 | [ ] Offline project packs and explicit sync state | P2 | pending | '- |
| REC-M03 | [ ] Camera scanning batch crop and reorder | P2 | pending | ocr.camera-perspective |
| REC-M04 | [ ] Touch-first forms and on-site signatures | P2 | pending | '- |
| REC-M05 | [ ] Stylus eraser palm rejection and quick palettes | P2 | pending | '- |
| REC-M06 | [ ] Photo-backed punch inspections and checklists | P2 | pending | '- |
| REC-M08 | [ ] Biometric app lock and managed wipe | P2 | pending | '- |
| REC-M09 | [ ] QR-based drawing and equipment lookup | P2 | pending | '- |
| GAP-a11y.class-map | [ ] Class map editor | P3 | pending |  |
| GAP-create.distiller | [ ] PostScript/EPS to PDF (Distiller) | P3 | pending |  |
| GAP-create.job-options | [ ] PDF settings presets (job options) | P3 | pending |  |
| GAP-create.pdf-printer | [ ] Print to PDF from other applications | P3 | pending |  |
| GAP-create.translate | [ ] Translate documents | P3 | pending | REC-Z02 |
| GAP-edit.action-goto-embedded | [ ] Go to a target in an embedded file (GoToE) | P3 | pending |  |
| GAP-edit.action-media | [ ] Play sound / media / rich-media actions | P3 | pending |  |
| GAP-edit.action-thread | [ ] Read-an-article action | P3 | pending |  |
| GAP-form.folder-level-js | [ ] Folder-level JavaScript | P3 | pending |  |
| GAP-misc.3d-view | [ ] View 3D (U3D/PRC) content | P3 | pending | REC-Z09 |
| GAP-misc.ai-charts | [ ] Charts from document data | P3 | pending |  |
| GAP-misc.ai-conversational-edit | [ ] Natural-language editing through registry commands | P3 | pending | REC-Z06 |
| GAP-misc.ai-podcast | [ ] Generate an audio overview | P3 | pending |  |
| GAP-misc.ai-presentation | [ ] Generate a presentation from documents | P3 | pending |  |
| GAP-misc.contract-analysis | [ ] Contract key terms and multi-contract compare | P3 | pending | REC-Z03 |
| GAP-misc.legacy-multimedia | [ ] Legacy multimedia (screen annotations, renditions) | P3 | pending |  |
| GAP-misc.prefs-catalog | [ ] Preferences: catalog / index | P3 | pending |  |
| GAP-misc.rich-media-playback | [ ] Play video and sound via the platform | P3 | pending |  |
| GAP-misc.rich-media-poster | [ ] Show posters for rich media | P3 | pending |  |
| GAP-misc.rich-media-preserve | [ ] Preserve 3D, video and sound content | P3 | pending |  |
| GAP-misc.send-email | [ ] Send the file by email (system mail client) | P3 | pending |  |
| GAP-ocr.remove-halo | [ ] Remove halos | P3 | pending |  |
| GAP-optimize.lines-to-curves | [ ] Convert smooth lines to curves | P3 | pending |  |
| GAP-optimize.merge-image-fragments | [ ] Detect and merge image fragments | P3 | pending |  |
| GAP-optimize.pdfx5-reference-xobjects | [ ] Show PDF/X-5 reference XObjects | P3 | pending |  |
| GAP-optimize.preflight-audit-trail | [ ] Embed preflight audit trail | P3 | pending |  |
| GAP-organize.base-url | [ ] Base URL for relative links | P3 | pending |  |
| GAP-organize.page-templates | [ ] Page templates | P3 | pending |  |
| GAP-organize.portfolio-create | [ ] Create PDF Portfolios | P3 | pending |  |
| GAP-print.jdf | [ ] JDF job definitions (read-only) | P3 | pending |  |
| GAP-print.trap-presets | [ ] Trap presets (stored as data) | P3 | pending |  |
| GAP-protect.recipient-ldap | [ ] Find recipients in a directory (LDAP) | P3 | pending |  |
| GAP-protect.remove-hidden-on-close | [ ] Remove hidden information when closing or sending | P3 | pending |  |
| GAP-protect.security-envelope | [ ] Security envelopes | P3 | pending |  |
| GAP-view.articles-panel | [ ] Articles panel and article reading | P3 | pending |  |
| GAP-view.model-tree | [ ] 3D model tree panel | P3 | pending | REC-Z09 |
| REC-D09 | [ ] Trusted service provider and remote signing adapters | P3 | pending | sign.cloud-signatures sign.eutl |
| REC-H13 | [ ] Real-time annotation synchronization and presence | P3 | pending | comment.mentions-live-review |
| REC-M01 | [ ] Dedicated iOS/Android capture and review app | P3 | pending | '- |
| REC-M10 | [ ] Voice notes with optional local transcription | P3 | pending | '- |
| REC-Z01 | [ ] Local/BYO-provider document Q&A with page citations | P3 | pending | misc.ai-provider misc.ai-ask |
| REC-Z02 | [ ] Bilingual summaries and side-by-side translation | P3 | pending | misc.ai-summary create.translate |
| REC-Z03 | [ ] Contract risk and obligation extraction | P3 | pending | misc.contract-analysis |
| REC-Z05 | [ ] AI-assisted alt text and structure suggestions | P3 | pending | a11y.alt-text-suggestions |
| REC-Z06 | [ ] Natural-language actions through approved command plans | P3 | pending | misc.ai-conversational-edit |
| REC-Z07 | [ ] Semantic project search across authorized revisions | P3 | pending | '- |
| REC-Z08 | [ ] Drawing symbol search and assisted quantity takeoff | P3 | pending | '- |
| REC-Z09 | [ ] 3D PDF and BIM-linked inspection | P3 | pending | misc.3d-view view.model-tree |
| REC-Z10 | [ ] Geospatial drawings and field positioning | P3 | pending | comment.geospatial |
| REC-Z11 | [ ] Handwriting search and recognition | P3 | pending | '- |
| REC-Z12 | [ ] Immutable project closeout and evidence timeline | P3 | pending | '- |

## Component verification records

### B001: Reject paths as atomic-save staging filenames

- Status: **complete**; parent(s): REC-R01.
- Acceptance: Reject traversal, absolute paths, empty/dot names and NUL before filesystem access or suffix consumption; reject Windows streams; preserve valid native Unicode/hidden filenames and both existing naming schemes.
- Audit: First audit reproduced a real escape from the selected directory. Added validation before truncation; second audit checked native filename semantics, Windows streams, call sites, side effects and existing collision/attempt behavior.
- Verification Limit: Local full workspace gates were unavailable because the craft-libs checkout was missing. Remote Linux/Windows/wasm, ARM64 and FreeBSD checks passed on the verification commit. macOS hardware acceptance, full durability and all of REC-R01 are not claimed.
- Ci: passed
- Local evidence: 7 staging tests passed on Linux using rustc 1.92.0-nightly.
- Local evidence: Production and test modules passed standalone clippy-driver with warnings denied.
- Local evidence: Two new regression tests failed before the fix and passed afterward.
- Local evidence: cargo fmt --all -- --check passed.
- Local evidence: CUPS fixture: existing default assertion and new regression reproduced failures with one harness thread before the fix; all 4 actual CUPS tests passed with both 1 and 2 threads after the fix.
- Local evidence: Actual spool module and extracted CUPS tests passed standalone clippy-driver with warnings denied.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40192697828
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40192697831
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40192697825
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40192697845
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40192697834

### B002: Audit and harden flush-before-replace in automation saves

- Status: **complete**; parent(s): REC-R01.
- Acceptance: Scope and reproduce durability/failure behavior before changing it; preserve the desktop's supported-volume flush fallback, clean up failed staging writes and keep original bytes intact.
- Audit: Baseline automation wrote, closed and renamed without a flush. Three injected ordering/failure regressions failed before the fix. Shared the desktop flush helper verbatim, including macOS ENOTSUP/ENOTTY fallback; second audit checked write/flush/close/rename order, error propagation before mark_saved, cleanup after descriptor close, root handling and dependency relocation.
- Verification Limit: Full local workspace gates were dependency-blocked; remote Linux/Windows/wasm, native ARM64 and FreeBSD gates passed, including new save/retry coverage. Native macOS/SMB/FUSE execution remains unverified; the fallback was moved verbatim and macOS-only coverage was added but not executed here. Parent-directory synchronization and hostile parent replacement remain outside scope.
- Ci: passed
- Notes: The user confirmed continuation on 2026-10-25; implementation began only after all B001 gates passed. B002 is implemented, audited and verified at 8191bbd. All replacement CI gates passed. Await explicit approval before the next component.
- Local evidence: 18 standalone automation/staging tests passed; three new regressions failed before the fix.
- Local evidence: 16 standalone desktop/staging tests passed.
- Local evidence: Standalone Clippy passed for the actual automation/desktop save functions and staging module.
- Local evidence: cargo fmt --all -- --check passed.
- Local evidence: Desktop flush helper moved verbatim; dependency version unchanged.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40195716756
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40195716771
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40195716697
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40195716751
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40195716706

### B003: Create Unix atomic-save staging files with private permissions

- Status: **complete**; parent(s): REC-R01.
- Acceptance: Request 0600 in the Unix exclusive-creation syscall before writing bytes, honor stricter umasks, preserve collision refusal and bytes/modes of planted files, and cover desktop plus headless Save/Save As/confined output. Do not change Windows ACL or unconfined stream behavior.
- Audit: Reproduced default Unix staging mode 0666 under an isolated umask 000 before the first byte. The fix supplies mode 0600 to OpenOptions::create_new, never a post-create chmod. Re-audit checked both naming schemes, restrictive umask behavior, collision metadata, child-filter receipts, unchanged Windows code path and both caller pipelines.
- Verification Limit: Local full workspace gates were dependency-blocked; remote Linux/Windows/wasm, native ARM64 and FreeBSD checks passed, including Unix permission and tool-level integration coverage. Native macOS execution and network filesystems remain unverified. This is a Unix creation-mode policy, not Windows ACL hardening, ownership/ACL preservation, parent-directory race protection or full power-loss durability.
- Ci: passed
- Notes: The user approved the next basic component on 2026-10-25 after B002 verification. New/replaced Unix atomic outputs intentionally retain private mode rather than copying broader sharing permissions; full ownership/ACL preservation is outside scope. All five replacement workflows passed on fc5fd97. Stop and await explicit approval before another component.
- Local evidence: Permission regression failed before the fix: observed 0666, expected 0600.
- Local evidence: 11 staging tests passed, including isolated child umasks 000/022/077/777 and unchanged collision permissions.
- Local evidence: 20 actual automation/staging standalone tests passed.
- Local evidence: 19 actual desktop/staging standalone tests passed.
- Local evidence: Standalone Clippy with warnings denied and non-test staging compilation passed.
- Local evidence: cargo fmt --all -- --check passed.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40200837989
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40200837981
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40200837971
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40200837965
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40200838063

### B004: Deterministic atomic-save write and rename fault coverage

- Status: **complete**; parent(s): REC-R01.
- Acceptance: For both automation and desktop atomic writers, inject partial-write disk-full and post-flush rename failures for existing/new targets; preserve original bytes or absence of new targets, return errors and remove staging. Verify recoverable Interrupted/short writes finish before replacement, and on Windows verify the staging writer is closed before rename. Keep fault controls private and production I/O unchanged.
- Audit: Prior code already propagated write/rename errors, but portable post-staging failure tests were missing (the existing real rename-denial fixtures were Windows-only). Introduced private I/O seams with unchanged standard operations in production. Re-audit checked exact call order, descriptor scope, unchanged cleanup/error mapping, failure cases for existing/new outputs, retry semantics and no public runtime fault switches.
- Verification Limit: Local workspace gates were blocked by the missing craft-libs checkout; remote Linux/Windows/wasm, native ARM64 and FreeBSD gates passed, including Windows exclusive-handle reopening checks. The new tests inject operation errors against real staging files; they do not physically fill a volume, kill a process, simulate power loss or validate native macOS/network filesystems. Cleanup remains best-effort when unlink itself fails; broader recovery/metadata/parent-directory guarantees remain outside this component.
- Ci: passed
- Notes: The user approved continuation on 2026-10-26. This closes a deterministic coverage gap, not a newly reproduced production data-loss defect. It does not complete the broad REC-R01 release gate. All five replacement workflows passed at db25dbb. Stop and await explicit approval before another component.
- Local evidence: 23 actual automation/staging standalone tests passed.
- Local evidence: 22 actual desktop/staging standalone tests passed.
- Local evidence: Four scratch mutation checks rejected swallowed write/rename errors in both save pipelines.
- Local evidence: Standalone Clippy with warnings denied passed for both actual save pipelines.
- Local evidence: cargo fmt --all -- --check passed.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40274000272
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40274000472
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40274000276
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40274000403
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40274000545

### B005: Process-termination boundaries and safe retry for atomic saves

- Status: **complete**; parent(s): REC-R01.
- Acceptance: For automation and desktop save pipelines, kill real children during a partial staging write, after flush/before rename and immediately after rename, for existing/new targets. Before replacement keep old bytes/target absence; after replacement keep complete new bytes. Verify private Unix orphans survive pre-rename kills and retry skips them without clobbering. Reap children on assertion/timeout paths. No production fault switch or behavior change.
- Audit: Added only cfg(test) cases using B004 private seams. Real children signal phase-specific fresh-file barriers before the parent calls Child::kill and wait; Unix status must report SIGKILL. Re-audit added a reaping guard that does not kill an already reaped child, rejects stale/empty-filter barriers and checks retry collision behavior plus Unix orphan mode. Production code and safety deadlines are unchanged.
- Verification Limit: Local workspace gates were dependency-blocked by the missing craft-libs checkout; remote Linux/Windows/wasm, native ARM64 and FreeBSD gates passed, including the new child-termination unit tests in both callers. The tests use local-filesystem synthetic byte payloads, not PDF semantic/conformance checks or whole-application recovery. Pre-rename kills deliberately leave private staging orphans; no automatic orphan cleanup/recovery is added. Physical volume-full, power loss, parent-directory durability, native macOS/network filesystems and restart/session recovery remain outside this component.
- Ci: passed
- Notes: The user approved the next basic component on 2026-10-26 after B004 verification. This is controlled process-kill coverage with synthetic bytes, not full application crash recovery, physical disk-full or power-loss certification. All five replacement workflows passed at 4b3a22b. Stop and await explicit approval before another component.
- Local evidence: 24 actual automation/staging standalone tests passed.
- Local evidence: 23 actual desktop/staging standalone tests passed.
- Local evidence: Each new test exercises three phases for existing/new targets: 12 real child terminations across both callers.
- Local evidence: Four scratch mutation checks rejected in-place target corruption and unsafe orphan reuse in both pipelines.
- Local evidence: Standalone Clippy with warnings denied passed for both actual save pipelines.
- Local evidence: cargo fmt --all -- --check passed.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40279282248
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40279282322
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40279282211
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40279282228
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40279282235

### B006: Retry recovery autosaves until complete persistence succeeds

- Status: **complete**; parent(s): REC-R01.
- Acceptance: Do not consume an unsaved revision when selecting an autosave snapshot. Acknowledge only after PDF and metadata writes both succeed; retry failures without another edit, independently per document. Reject acknowledgements for newer/closed/clean documents and keep autosaved documents dirty. Cover real filesystem refusals, prior/new entries, encrypted/plain PDFs and fresh-app recovery after retry.
- Audit: Baseline selection advanced snapshot_generation before RecoveryStore::write; a failed write was not retried without another edit. A regression against the extracted actual selection method failed before the fix. Selection is now read-only; a private revision token and current-byte identity guard the engine acknowledgement, called only after the whole store write returns Ok. Re-audit checked all callers, dirty/undo/save/close behavior, per-document state, metadata-write ordering and unchanged encryption/storage paths.
- Verification Limit: Full local workspace Clippy/test/wasm gates remained dependency-blocked by the unavailable craft-libs checkout; remote Linux/Windows/wasm, native ARM64 and FreeBSD gates passed, including the actual engine and filesystem/app integration regressions. The new integration tests drop/reopen app instances, not real processes. Directory/rename refusals are controlled filesystem errors, not physical volume-full or power loss. RecoveryStore still writes PDF then JSON separately; pair-transactionality, concurrent sessions, hostile store contents, automatic orphan cleanup, native macOS/network filesystems and web recovery are outside this component.
- Ci: passed
- Notes: The user approved continuation after B005. B006 fixes a reproduced snapshot-selection bug; it does not implement orphan cleanup, a transactional PDF/metadata pair, web recovery or power-loss guarantees. All five replacement workflows passed at 7f77ac6. Stop and await explicit approval before another component.
- Local evidence: Five standalone tests of actual extracted engine selection/acknowledgement and UI autosave-loop methods passed, using lightweight document/store stubs (not full-engine or filesystem integration).
- Local evidence: Baseline actual selector failed the unacknowledged-retry regression.
- Local evidence: Three scratch mutation checks rejected selection-time consumption, stale acknowledgement and acknowledgement before store success.
- Local evidence: Standalone Clippy with warnings denied passed.
- Local evidence: cargo fmt --all -- --check passed.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40289115131
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40289115132
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40289115141
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40289115171
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40289115231

### B007: Validate recovery keys and bind metadata to its entry filename

- Status: **complete**; parent(s): REC-R01.
- Acceptance: Reject path/stream/device/control/oversized recovery keys before read/write/remove filesystem access, including before write creates the store; keep generated and ordinary Unicode keys compatible. Require each discovered JSON key to match its filename before probing/returning its PDF. Invalid removal requests are no-ops. Preserve outside files and normal plain/encrypted recovery/discard.
- Audit: All key-derived read/write/remove paths share a private validator; list validates the key and corresponding JSON file before its PDF probe, allowing native canonical-equivalent filenames without accepting a different regular file. The policy bounds keys to 128 UTF-8 bytes before case-fold allocation, rejects portable separators/streams/controls/device aliases and preserves normal Unicode/hidden/generated keys. Re-audit found and fixed allocation-before-length-rejection; added canonical filename comparison to preserve normalizing-filesystem spellings; confirmed no change to original document path metadata, atomic-save or B006 acknowledgement ordering. Invalid JSON is cleaned only at the discovered store path.
- Verification Limit: Full local workspace gates remained dependency-blocked by the unavailable craft-libs checkout; remote Linux/Windows/wasm, native ARM64 and FreeBSD gates passed, including the actual recovery-store and full-app plain/encrypted recovery/discard regressions. The local harness uses actual store/write/staging code and real Serde/JSON at Cargo.lock versions, but omits the GUI/engine and stubs only portable-mode directory selection (not used by these tests). This is lexical key validation, not symlink/hardlink/hostile-parent or concurrent-replacement protection, metadata/original-path authenticity, resource-bounded JSON/PDF loading, transactional pair recovery, physical volume-full, power-loss or web recovery. Native macOS/network filesystems remain unverified.
- Ci: passed
- Notes: The user approved continuation after B006. Baseline actual-store tests reproduced outside reads, replacement/deletion via traversal keys and alias metadata impersonating another entry. This is lexical key safety and filename binding, not a complete recovery-store sandbox or metadata authenticity guarantee. All five replacement workflows passed at 6f19614. Stop and await explicit approval before another component.
- Local evidence: Five new regression tests failed before the fix against actual RecoveryStore, desktop atomic writer and staging source with real pinned Serde/JSON.
- Local evidence: 17 actual-source store/staging tests passed serially and in parallel, including six new store tests.
- Local evidence: Standalone Cargo Clippy with all targets and warnings denied passed.
- Local evidence: Four scratch mutations rejected unchecked keys, unchecked removal, filename-alias acceptance and directory creation before validation.
- Local evidence: cargo fmt --all -- --check passed.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40295728212
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40295728273
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40295728229
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40295728210
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40295728476

### B008: Keep failed recovery offers retryable and serialize password prompts

- Status: **complete**; parent(s): REC-R01.
- Acceptance: A read or parse failure leaves the recovery entry on offer and retryable after the store is repaired; only a successful open (or the password prompt that owns its bytes) consumes an offer. Recovering several encrypted snapshots must not overwrite a pending password prompt, and an unrelated document's prompt must not be replaced. Duplicate keys never open duplicate tabs.
- Audit: Focused harness of the actual recover() method: five of six tests failed before the fix (both read and open failures consumed offers, duplicate keys opened twice, an unrelated prompt was replaced, the second encrypted snapshot overwrote the first prompt). After the fix only successful opens or their pending prompt consume an offer; iteration stops while a prompt is pending; cancelled/failed metadata returns to the offer without duplicates; the dialog is re-shown for remaining offers. submit_password returns the association for failed or cancelled recovery and keeps it for wrong-password retries. Re-audit checked dialog sequencing, notification paths and that no view/undo/save behaviour changed.
- Verification Limit: Full local workspace gates remain blocked by the missing craft-libs checkout; the new full-app regressions are compile-verified patterns but execute in remote CI only. The loop harness uses the actual recover() source with stubbed document opening, so it is not GUI/engine integration evidence. Serializing prompts trades parallelism for correctness: recovering several encrypted snapshots now requires answering one prompt at a time. Not claimed: PDF-load resource bounds, transactional pair recovery, whole-process restart, power-loss durability or metadata authenticity.
- Ci: passed
- Notes: The user authorized implementing all remaining basic components as a batch with a post-code audit. The audit of the recovery flow reproduced three defects: failed opens removed the offer while the files stayed in the store, a second encrypted recovery overwrote the pending prompt so the first snapshot lost its offer and association, and recovery could replace an unrelated password prompt. All five replacement workflows passed at 9ddec76.
- Local evidence: Six actual-source recovery-loop tests pass; five failed before the fix.
- Local evidence: Standalone clippy-driver with warnings denied and cargo fmt --check pass.
- Local evidence: Four new full-app regressions cover repair-and-retry after read or parse failure, duplicate keys, sequential encrypted recovery with wrong/cancelled passwords, and an unrelated pending prompt.
- Local evidence: Two scratch mutations (no per-key consumption, no prompt serialization) each failed two tests.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231270
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231324
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231256
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231352
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231317

### B009: Bound recovery metadata reads

- Status: **complete**; parent(s): REC-R01.
- Acceptance: Listing the recovery store reads each metadata file within a fixed byte budget and rejects metadata whose name or original path exceeds a fixed length, cleaning those entries inside the store like other invalid metadata. Complete bounded entries, including long native names, still list and recover unchanged.
- Audit: Audited the discovery path after B008. Metadata was read whole into memory and deserialized without any length bound, so a corrupt or hostile entry could allocate arbitrarily, and unbounded name/path strings flowed into the recovery dialog and save path. Reads now open the file, take at most 64 KiB + 1 bytes, reject anything larger, and require name and path within 4,096 bytes before listing; rejected entries are removed only at their discovered path inside the store, consistent with existing incomplete-entry cleanup. Re-audit confirmed the PDF probe still happens after key/filename binding, that the document-bytes read is unchanged and still engine-limited, and that the byte cap is defense-in-depth while the acceptance check is what tests can observe. CI then showed the new store test depends on directory iteration order: an invalid metadata file removed only its JSON, leaving the paired snapshot until a later listing happened to visit it. Invalid metadata now takes its paired snapshot with it, which makes the existing cleanup deterministic and keeps the test assertion unchanged.
- Verification Limit: Full local workspace gates remain blocked by the missing craft-libs checkout. The bound applies to recovery metadata only: document PDF bytes, engine loading and rendering remain limited by existing engine budgets, not this component. Not claimed: metadata authenticity, transactional pairs, symlink/hostile-parent protection, power-loss durability or recovery of over-budget entries (they are cleaned up like other invalid metadata). Native macOS/network-filesystem behaviour remains unverified.
- Ci: passed
- Notes: Batch follow-up to the B007 key/filename work: discovery still used an unbounded std::fs::read for JSON and accepted unbounded name/path strings. Metadata is now capped at 64 KiB per file with name/path at 4,096 bytes; document bytes remain engine-limited. All five replacement workflows passed at 9ddec76.
- Local evidence: A new actual-source store test failed before the fix and passes now (18 store/staging tests total, serial).
- Local evidence: The test rejects a padded 64 KiB+1 metadata file and 4,097-byte name/path entries, keeps a 4,096-byte name, and checks rejected pairs are cleaned inside the store.
- Local evidence: Removing the post-read size and string checks was rejected by that test.
- Local evidence: Removing the read byte cap alone is not detectable in tests and is recorded as defense-in-depth, not as covered behavior.
- Local evidence: Standalone Clippy with warnings denied and cargo fmt --check pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231270
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231324
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231256
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231352
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40312231317

### B010: Refuse to overwrite a file another program changed on disk

- Status: **complete**; parent(s): REC-R05.
- Acceptance: Saving in place when the file's bytes differ from what the app loaded or last wrote must not write; the app keeps the other program's version, explains the conflict and offers Save As, Overwrite or Cancel. Unchanged files, new files, Save As to another path and the first save of a document without a prior stamp keep working without a prompt.
- Audit: Traced every write: desktop save_doc_to and automation write their own bytes; this component covers the desktop in-place path, which is the one that replaces a file the user has open. Stamps are taken from the bytes on disk at open and re-read after each successful write, so the comparison is against what the app itself last saw rather than a timestamp. Identical bytes rewritten by another program are not a conflict (nothing is lost) and a vanished file is not one either (writing recreates it). The prompt is a modal like the save prompt, defaults to the non-destructive choice, treats Escape or an outside click as Cancel, and is compiled out on wasm where the path save does not exist. Re-audit after wiring: the overwrite agreement is a one-shot flag consumed by the next save, Cancel clears both the prompt and the flag, and the reminder stamp is refreshed inside the same success branch that marks the document saved.
- Verification Limit: Full local workspace gates remain blocked by the missing craft-libs checkout, so the new full-app regressions execute in remote CI only. This is a check between two filesystem operations, not a lock or a transaction: another program can still write between the check and the rename. Automation saves, physical volume-full behaviour, power loss and hostile parents/links are outside this component. REC-R05 stays open for rename/delete/move detection, external-change notification while idle, and merge or reload choices.
- Ci: passed
- Notes: Bounded part of REC-R05 (external-file change and save-conflict detection), which stays open. Detection is content-based (length plus a streamed 64-bit hash of the loaded bytes), recorded when a file is opened from disk and again after every successful save. The batch audit for this stage found no existing check at all: save_doc_to wrote straight over the path. CI is pending.
- Local evidence: Three standalone tests of the new stamp module pass, including same-length-different-bytes detection and a 300 KiB file that crosses read-buffer boundaries.
- Local evidence: The stamp module passes rustc with warnings denied as a standalone test binary.
- Local evidence: cargo fmt --all --check passes.
- Local evidence: Full-app regressions cover unchanged in-place saves, a blocked save with the other version preserved, Overwrite replacing it, and Cancel keeping it with the conflict raised again on the next save (executed in CI only).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330474
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330329
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330634
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330320
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330428

### B011: Create the recovery folder private to its user

- Status: **complete**; parent(s): REC-S08.
- Acceptance: The recovery folder is created with owner-only access on Unix (mode 0700 in the creation call, so no looser window exists), a folder an earlier version created looser is tightened when the app opens it, the snapshots and metadata inside are readable only by their owner, and a path that is a link or a file is refused instead of followed or written through. Other platforms keep their per-user profile defaults.
- Audit: Traced every writer into the recovery folder: RecoveryStore::write creates it, ReadDir/list and read_metadata only read, and remove is limited to validated entry paths. The two files per entry already inherit the staging file's 0600 through the rename, so the exposure was the directory listing (0755 under the usual umask), not the bytes; a test now pins both modes so a later change to the staging creation cannot silently reopen it. The helper refuses symlinks, dangling links and plain files via symlink_metadata before any creation, so a tampered path never becomes a write target and never changes the mode of a directory the app does not own. The mode is changed through an open handle rather than the path, so a swap between the check and the change cannot redirect it. Tightening only removes access, and its failure is ignored on the write path so a filesystem without Unix modes cannot turn a permission bit into a failed autosave; listing still works even when the folder cannot be tightened. Re-audit: the AlreadyExists branch covers a concurrent creator, non-Unix builds only verify that the folder exists, and the store documentation now states that a folder replaced by a link is still listed but not written through.
- Verification Limit: Full local workspace gates remain blocked by the missing craft-libs checkout, so the store regressions run in remote CI only. This is not a sandbox: replacing the folder or its parent between two filesystem operations is outside the component, and filesystems without Unix modes (FAT/exFAT, some network shares) keep their own behavior. Thumbnails, saved settings, printed spool output and local history are not covered, and REC-S08 stays open.
- Ci: passed
- Notes: Bounded part of REC-S08 (secure temporary files, thumbnails and local history), which stays open. The audit found that recovery snapshots were already written through the staging file, which is created 0600 (B003), but the folder itself was made with std::fs::create_dir_all and the process umask, so 0755 was normal and other local accounts could list the entry names. The new helper is used for the folder on every recovery write, and opening an existing store tightens it. Thumbnails, settings, printed output, the portable data folder and the automation side are untouched. CI is pending.
- Local evidence: Six standalone tests of the new helper pass: new folder 0700, existing 0755 folder tightened and kept usable, missing parents created private, symlink refused with its target left at 0755, dangling symlink refused without creating the target, file at the path refused.
- Local evidence: The helper compiles as a standalone test binary and cargo fmt --all --check passes.
- Local evidence: The two new store regressions (folder and snapshot modes, tightening on open, linked folder refused) execute in remote CI only.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330474
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330329
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330634
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330320
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40331330428

### B012: Notice a file renamed, moved or deleted while it is open

- Status: **complete**; parent(s): REC-R05.
- Acceptance: An open document whose file is renamed or moved inside its folder, deleted, or rewritten by another program says so while the user is working, once per new situation, without writing, moving or reopening anything; an untouched file raises nothing, and saving keeps working on the document afterwards.
- Audit: Traced what the app remembered about a file: only a content stamp, taken from the bytes it had just read or written, so after a rename there was nothing to recognise the file by and no way to tell a rename from a deletion. The record now also holds the file's identity (device and inode on Unix) and its modification time. The poll is ordered cheapest first: one metadata call; if the size and time still match and this is not the deep pass, nothing is read; otherwise the contents are compared, which is the same comparison the save uses, so a replacement holding identical bytes is not reported and one holding different bytes is a conflict whether or not the name is the same. Identity is consulted only when the path holds no regular file, and only inside the document's own folder, so a file moved elsewhere is reported as gone instead of chased. Nothing is reported while a dialog or prompt is open, and state is compared with the last reported one so an idle window does not fill with toasts. Re-audit found that size plus modification time alone can hide a same-length rewrite inside one timestamp tick, so the deep pass compares contents every 60 seconds as well as on every explicit check, which then forced the distinction between the cheap and deep paths into the tests. The web build has no path-based save, so its tick is a no-op.
- Verification Limit: Full local workspace gates remain blocked: this checkout cannot resolve the craft-libs git dependency or the crates.io packages offline, so the full-app regressions run in remote CI only. Identity needs Unix metadata; elsewhere a rename is reported as a missing file. The poll is a check between two filesystem operations, not a lock, and it reads the document file (never the whole disk) at most every three seconds for metadata and every sixty seconds for contents. Merge or reload choices, automation saves and notification while the app is closed remain open in REC-R05.
- Ci: passed
- Notes: The second bounded part of REC-R05 (external-file change and save-conflict detection), which stays open for merge/reload choices and automation saves. B010 made a save refuse to overwrite a changed file, but only when the user saved: a file renamed or deleted in the meantime stayed invisible. This adds a 3-second poll of the open documents' files with a 60-second content confirmation, plus 16 translated notices.
- Local evidence: Nine standalone tests pass: an untouched file is fine and is not read again, a different length and a same-length rewrite are both changes, identical bytes rewritten are not a change, a deleted file is gone, a renamed file is found by identity, a replacement is reported by its contents, and a missing folder is not a conflict.
- Local evidence: The module and its dependency compile together as a standalone test binary with clippy warnings denied.
- Local evidence: cargo fmt --all --check passes.
- Local evidence: The two full-app regressions (rename then deletion reported once each while the document stays open and still saves; an idle document reporting an external write) execute in remote CI only.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467873226
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872809
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872868
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872891
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872916

### B013: Keep the recovery folder within a disk budget

- Status: **complete**; parent(s): REC-R01, REC-S08.
- Acceptance: The recovery folder stays within fixed entry and byte budgets by deleting the least recently saved snapshots and their metadata; the snapshot just written and the newest snapshot are never deleted, so the folder is never emptied and a snapshot larger than the whole budget is still kept; a folder within budget is untouched and the same folder always produces the same decision.
- Audit: Traced every way an entry is created and removed: write replaces a pair atomically, remove deletes a validated pair, clear empties the folder, and list cleans leftovers. Nothing bounded growth, and the folder's total size was never read. Pruning therefore reads only the metadata files (bounded to 64 KiB each by B009), pairs each with its snapshot's size, and asks the pure budget module what to delete, so the decision is testable without a filesystem. Metadata is deleted before its snapshot, so an interrupted prune leaves a snapshot without metadata, which the next listing cleans, rather than an entry promising bytes that are gone. Pruning runs only after the metadata write succeeded and its own failure is ignored: losing the new snapshot over housekeeping would be worse than an over-budget folder. Ordering is by recorded save time with ties broken by key, so listing order cannot change the outcome. Selection never deletes the entry just written or the newest entry, and never empties the folder: a single snapshot over budget is the user's only copy of unsaved work, and is removed by the next save or clean quit anyway. Re-audit: the zero-budget and overflowing-size cases exposed a rule that could delete every entry, so the newest is now always kept and a test pins it; a same-timestamp folder is pinned to a key order so the decision is deterministic.
- Verification Limit: Full local workspace gates remain blocked: this checkout cannot resolve the craft-libs git dependency or the crates.io packages offline, so the store regression runs in remote CI only. The budget is fixed rather than configurable in Preferences; only the recovery folder is pruned, not thumbnails, the portable data folder or local history elsewhere in REC-S08. Nothing here makes the PDF/metadata pair transactional or claims power-loss durability, so REC-R01 stays open.
- Ci: passed
- Notes: Bounded part of REC-R01 (save-integrity and crash recovery) and REC-S08 (local history hygiene), both of which stay open. The audit found that snapshots were only removed when the user saved, discarded or quit cleanly, so a crash plus weeks of not opening the app, or a long session with many large documents, left snapshots nothing would ever look at again, with no ceiling on the folder at all. Recovery now prunes after each successful metadata write.
- Local evidence: Seven standalone tests of the budget module pass: within budget, entry count, byte count, the just-written entry, a never-emptied folder, deterministic ordering and saturating sizes.
- Local evidence: The budget module compiles as a standalone test binary with warnings denied.
- Local evidence: cargo fmt --all --check passes.
- Local evidence: The store regression (two-entry/2,500-byte budget: the oldest is evicted with its metadata, the fourth snapshot larger than the budget is kept alone) executes in remote CI only.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467873226
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872809
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872868
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872891
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40467872916

### B014: Make the settings folder and its record of recent documents private

- Status: **complete**; parent(s): REC-S08.
- Acceptance: The settings folder is created owner-only on Unix, a settings file (app.ron) or log folder an earlier launch left readable is tightened to owner-only at the next launch without rewriting it, a link at the settings path is left alone rather than followed, a missing settings file is not an error, and the portable data folder is created owner-only from the start. Other platforms keep their per-user profile defaults, and a mode that cannot be set never stops the app.
- Audit: Started from every file the app keeps that names a document: app.ron (recent files and preferences), logs, recovery snapshots, new digital IDs. Recovery was handled in B011; the settings folder and the logs were not, and portable mode created its whole data folder with create_dir_all. The settings file is written by eframe at exit, so its mode cannot be chosen at creation: the mode is therefore tightened at the next launch, which is stated as the trade-off rather than hidden, and the folder itself is created owner-only now, so a first-time user's reload, logs and settings are never exposed. The mode is changed through an open handle after confirming by symlink_metadata that the path is a regular file, so a link planted there is neither followed nor changed and a swap between check and change cannot redirect it. Contents are never rewritten, and a failure is logged rather than fatal: an app that cannot set a mode must still open documents. Portable mode's own write probe still runs after the folder is created, so a read-only medium still turns portable mode off. Re-audit: the log subfolder is tightened only when it exists (the logger creates it later), the Windows and macOS builds compile the same module with a no-op, and nothing user-facing is added, so no translation changes.
- Verification Limit: Full local workspace gates remain blocked: this checkout cannot resolve the craft-libs git dependency or the crates.io packages offline, so the app-shell wiring and the portable assertion run in remote CI only. The settings file is tightened one launch after it is written, not at creation, because the framework owns that write. Non-Unix platforms keep profile defaults, and Unix modes do not protect against another process running as the same user. Thumbnails, printed output and the rest of REC-S08 stay open.
- Ci: passed
- Notes: Bounded part of REC-S08 (secure temporary files, thumbnails and local history), which stays open. The audit found that the settings folder was created by the framework and the portable folder by create_dir_all, both with the process umask: app.ron holds the recent-document list with full paths and the log files name documents, so 0755/0644 let another local account read what this person had open. B011 covered only the recovery folder.
- Local evidence: Six standalone tests of the settings module pass (fresh folder 0700, an existing 0644 settings file tightened to 0600 with its contents unchanged, a 0755 log folder tightened, a symlink left alone with its target's mode unchanged, a missing settings file not an error, and an unwritable folder not stopping protection).
- Local evidence: The module compiles as a standalone test binary together with the platform folder helper with warnings denied.
- Local evidence: cargo fmt --all --check passes.
- Local evidence: The portable-mode assertion (the data folder is 0700) runs with the existing portable tests in remote CI.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40479225078
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40479224982
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40479225262
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40479225181
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40479224958
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40472751178
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40472751157
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40472751141
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40472751124
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40472751134

### B015: Stable exit codes and machine-readable failures for the command line

- Status: **complete**; parent(s): REC-B02.
- Acceptance: Every failure the command line reports carries one documented kind with its own exit code (1 failed, 2 usage, 3 unsupported, 4 malformed, 5 refused, 6 partial) that is never renumbered, --error-format=json writes exactly one parseable JSON line to standard error with that kind, code and message, a message that contains quotes or control characters cannot break the JSON, the default prose line stays byte-identical, and a failure after earlier work (a script step, some pages of text) is reported as partial rather than failed.
- Audit: Started from every failure path in the command: the option check, required arguments, option values, document opens through the renderer and the engine, automation tool errors and the control-file reader. The kinds follow what the failure actually means, not where it happened: a bad invocation is usage even when it is a page number, a document that will not open is malformed, a tool name this build does not have is unsupported, and the control file the tool refuses to trust is refused. Two existing behaviours needed a decision rather than a rewrite: a page that could not be read after other pages were printed is partial only when text actually reached stdout (with nothing printed it stays failed, so the existing reading of that case does not change), and a script step that fails after earlier steps ran is partial because their work stands. The envelope is built by hand with the JSON escaping rules, one line, so no message can add a line or end the string; it also keeps the module dependency-free, which is why it can be tested on its own. Re-audit: the prose default is unchanged byte-for-byte (an existing test asserts the exact line), the broken-pipe special case still exits 0, the exit code comes from the failure rather than from the report succeeding, and --error-format is stripped before any command sees it so no command has to know about it.
- Verification Limit: The command-line crate cannot be built in this checkout: it depends on the engine and on the craft-libs git dependency, which need the network. The unit tests of the exit module were run standalone with a local rustc; everything that touches the real commands, the new end-to-end test and both updated expectations (a bad option value now exits 2) run in remote CI only. Not claimed: versioned automation schemas, a `refused` code for a document that forbids an operation (a wrong password still reports malformed, since the engine does not type the difference), or the same codes for the MCP server, which reports errors inside the protocol.
- Ci: passed
- Notes: Bounded part of REC-B02 (versioned schemas, stable exit codes and structured errors), which stays open: the automation JSON Schemas are not versioned here, and the tool schemas themselves are unchanged. Before this, every failure exited 1 and its reason was prose, so a script had to parse English to tell a mistyped option from a damaged file.
- Local evidence: Six standalone tests of the exit module pass with warnings denied (one documented code per kind, no shared codes, the envelope fields, a message with quotes/backslashes/newlines/control characters, only the JSON-required escapes, and the display form).
- Local evidence: cargo fmt --all --check passes.
- Local evidence: The command-line crate, its new unit tests and the new end-to-end test compile and run in remote CI (the crate depends on the engine and its vendored dependencies, which cannot be built offline here).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40499132125
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40499132161
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40499184176
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40499132083
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40499132082

### B016: Account for every network path, and fail the build when the list drifts

- Status: **complete**; parent(s): REC-S09, REC-S03.
- Acceptance: Every place the editor or the command line can move bytes off the computer, or hand an address to another program, is listed with what limits it; the list is checked against the source, so a file that gains network code without an entry, a listed file that loses the code its entry names, and a crate that gains an HTTP client nobody explained all fail the check; and the update check is proven reachable only from the menu command, with no check at start.
- Audit: The audit started from the README's privacy claim and asked what the code actually does: it scanned every product source folder for socket, HTTP-client, browser-launch and URL-handoff code, and read each hit. Five places exist. One can leave the machine: Help ▸ Check for updates, one HTTPS GET to the GitHub API, reachable only from that command through a closure the app installs and nothing else mentions (the script enforces that: the function may appear exactly once, on the line that installs it). Two are loopback: the opt-in --control listener on 127.0.0.1 with a random port and a token from an owner-only file, and the CLI that connects to it after refusing a control file that is a link, another user's, or readable by others. One hands an address to the browser, never fetching it here, and only after the document's own address has passed engine::links::document_url and the user has confirmed the full address. One only parses a printer address as an IPv4 host. Two things looked like egress and are not: rustls_cng in the sign crate is the Windows certificate store, not a TLS client, and the sign crate's timestamp authority is a trait the caller supplies — the app supplies none. Re-audit: comment lines are stripped before scanning (a comment about the webbrowser crate is not a path off the machine) while trailing comments are kept, so the cost of an oddity is a false alarm and not a silent gap; test code is scanned too, since a test that opens a socket is still code in the repository; dev-dependencies and build-dependencies are excluded from the HTTP-client rule because neither ships, and that exclusion is itself tested.
- Verification Limit: Static, source-level evidence: it proves what the code in this repository can do, not what a future dependency does at run time, and it is not a runtime sandbox. The browser (or mail program) that receives a confirmed address is outside it, as are the operating system's own services. No dashboard or offline-only switch is claimed, since the audit found no automatic request to switch off — a future automatic network feature has to be added to the inventory, and the check will demand its restraint before it can pass. Thumbnails, spooler content and the rest of REC-S09 stay open.
- Ci: passed
- Notes: Bounded part of REC-S09 (privacy dashboard with an offline-only switch) and REC-S03 (explicit document network access controls), both of which stay open: there is no dashboard and no switch yet, because the audit found there is nothing to switch — the app makes no request of its own. What the README has claimed since the beginning ('no background network requests; the only activity is the optional update check') is now checked by CI rather than asserted.
- Local evidence: The checker passes on this checkout: five places accounted for, each naming real code.
- Local evidence: 19 new unit tests pass: the real checkout is covered, and a fixture tree proves that an unlisted networking file, a place that lost its code, a place that lost one of its tokens, a new HTTP client, a removed one, a startup update check, an update check not installed as the source, an unknown kind, an empty restraint, a duplicate entry and an unexplained dependency each fail the check, while a comment-only mention and a dev-dependency do not.
- Local evidence: The whole docs test suite CI runs passes locally: 29 tests.
- Local evidence: cargo fmt --all --check passes (no Rust changed).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40518858485
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40518858529
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40518858497
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40518858783
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40518858661

### B017: Fetch the OCR models from a source that can be pinned, and pin what it serves

- Status: **complete**; parent(s): REC-T03, REC-T06.
- Acceptance: Release packaging gets the two OCR models again, from a source whose bytes a maintainer can check without trusting whatever a bucket serves that day: the SHA-256 pinned in ATTRIBUTION.toml comes from the publisher's own record of the file, a mismatch stops the download, the engine loads the format the files are in, an installation that still has the previous format keeps working, and every place that names the model files (packaging scripts, workflow greps, the MSI test) names the current one.
- Audit: Started from the failing step: `cargo xtask models` asks for `text-detection.rten` and the host answers 403. Upstream's announcement (issue #282) deprecates the `.rten` variants, says they were 'temporarily made unavailable at their original URLs' as a brownout, and points consumers at the ONNX models; the ocrs 0.13.1 release's own download script fetches `text-detection.onnx` and `text-recognition.onnx` from the same bucket. The decision (the user's) is to migrate. Two things then had to be true at once, and only one could be had from the bucket: the files must exist, and their SHA-256 must be known before they ship. The bucket's contents cannot be hashed from this workspace at all, so pinning a number guessed from it would have been a coin toss dressed up as supply-chain verification. The publisher's model card on Hugging Face carries the same models with git-lfs pointers, whose `oid sha256` is the SHA-256 of the file: that is a hash a maintainer can re-read at review time, and the two files were pinned from there (detection c15df092…, recognition 3774cdfe…). Consequences the audit found and fixed in the same change: `ocrs` and `rten` were built with the `.rten` format only, so the ONNX files would not have loaded (both features are now on, and the `.rten` support is kept so an installation that still has the old files keeps working, which is also what the new model lookup does: current format first, previous format second, and one file of a pair is not a pair); the FreeBSD and release workflows grepped the packages for `models/*.rten`, and `packaging/windows/test-msi.ps1` counted `.rten` rows in the MSI's file table, so both would have failed a correct package; and `Cargo.lock` gains `rten-onnx` (checksum read from the crates.io index, no other new package). The download check now reports the hash the server actually served, so the next time a host changes its bytes the log says what to pin instead of only that the pin is wrong, and `cargo xtask models --print-hashes` fetches to a temporary folder and prints size and SHA-256 without touching the project, which is the deliberate way to re-pin. Re-audit: the manifest is valid TOML with 64-hex hashes and https URLs, the model files keep their canonical local names while the card's own file names stay in the source line, the licence and its hash are unchanged, `ATTRIBUTION.md` was regenerated from the manifest rather than hand-written, and no test, deadline or budget was relaxed.
- Verification Limit: The workspace cannot be built here (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs git dependency needs the network), so nothing in this change was compiled, linked or run locally: the Rust edits, the Cargo.lock edit and the feature selection are verified by CI or not at all. The pinned hashes are the publisher's own LFS content hashes for the files on the model card; that the bucket serves the same bytes could not be checked from here, and if it does not the download stops with a mismatch instead of shipping different models. Model behaviour is not re-baselined: the ONNX files are the models the `.rten` files were converted from, but this change does not claim identical OCR output. Where packages are published, how a package is signed and the rest of REC-T03 and REC-T06 stay open.
- Ci: passed
- Notes: Bounded part of REC-T03 (portable and offline-install packages) and REC-T06 (dependency and provenance policy), both of which stay open: this fixes how the OCR models are fetched and pinned, not how they are chosen or where packages are published. It exists because upstream deprecated the `.rten` model files on 2026-10-27 (robertknight/ocrs#282) and the host that served them answers HTTP 403, which had stopped release packaging for every commit; the user chose to migrate to the ONNX models rather than drop OCR or host the old files.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: ATTRIBUTION.toml parses, and both model entries carry 64-hex sha256 and https URLs (checked with Python's tomllib against the same rules xtask validates).
- Local evidence: ATTRIBUTION.md's two model rows are regenerated from the manifest in the generator's own column order and escaping.
- Local evidence: The docs suite that CI runs passes locally (29 tests).
- Local evidence: No packaging script, workflow step or ATTRIBUTION entry still names a `.rten` file except the deliberate previous-format fallback.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40644285341
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40644285428
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40644285315
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40644285360

### B018: Keep same-named form fields apart when documents are combined

- Status: **complete**; parent(s): REC-P04.
- Acceptance: Combining documents never leaves two top-level fields with the same fully-qualified name: a field whose name the merged form already uses is renamed deterministically ("name", then "name (2)", "name (3)"…, skipping suffixes the form already holds), each field keeps its own value and its own widgets, a name that does not collide is left exactly as it was (so extract, split, page moves and a single-file combine do not rewrite anything), and a name in UTF-16 or PDFDocEncoding is compared as text and written back as a text string.
- Audit: Started by reading register_fields, the one place a combined document's /AcroForm /Fields is built: it appended every copied top-level field and never looked at the names already in the list. ISO 32000-2 §12.7.3.2 makes that a defect rather than a taste question — a field's fully-qualified name is its /T below its ancestors', and two fields with the same fully-qualified name are the same field — so combining two files that each have a field called `name` produced a document in which both widgets share one value, and whichever edit came last won. The fix renames rather than merges, because merging would silently drop one file's answer; the suffix scheme is the one this file already uses for duplicate attachment names (" (2)"), so the two conflicts behave alike. Three details came out of the audit. Only fields actually being added are renamed (the existing-ref guard runs first), so a page move inside one document, an extraction, a split and a single-file combine keep every name byte-identical — the fidelity the old behaviour had. Names are compared as decoded text, not raw bytes, so a UTF-16BE `/T` and a PDFDocEncoding spelling of the same name are recognised as the same name; the renamed value keeps the original's hex/literal form and is written with PdfString::text, so a non-ASCII name becomes a proper text string instead of ASCII bytes glued onto a UTF-16 name. And the search skips suffixes the form already uses (a file that already has `name (2)` keeps it), with a saturating counter so the loop cannot wrap; it terminates because each candidate is distinct and the taken list is finite. Unnamed fields (a widget that is its own field with no /T) are left alone, since readers do not merge those by name. Re-audit: the automation catalogue's doc_combine description now states the rule, because the renamed names are what a script reads back; the parity record moves from planned to partial with the four new tests cited; and nothing was changed in /V, /Kids or widget parenting, so values and appearances travel exactly as before.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so neither the new tests nor clippy have been run here: the Rust changes are verified by CI or not at all. Not claimed: choosing the new field name or merging two fields interactively, showing the rename in the interface, renaming inside a single document (there is no conflict there), or any change to field values, widgets or appearance.
- Ci: passed
- Notes: Bounded part of REC-P04 (merge form-name conflict resolution), which stays open: the conflict is resolved automatically and deterministically, but the user cannot choose the new name, merge the two fields or see the rename in the interface. The data-loss path was real: two fields with one fully-qualified name are one field to every reader.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: parity/acrobat-features.toml still parses, and each cited evidence entry names a test function that exists in the file it points at.
- Local evidence: The docs suite CI runs passes locally (29 tests).
- Local evidence: Four new unit tests in crates/organize: two files with the same field name, three files with a pre-existing "name (2)" in the mix, a single-document extract/split-duplicate/single-file combine that must not rename, and a non-ASCII name that must stay a text string.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40655257449
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40655257492
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40655257413
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40655257397
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40655257504

### B019: Take the page's own copy of itself when it is redacted

- Status: **complete**; parent(s): REC-S01.
- Acceptance: Every page a redaction touches loses the page-level data that still describes it as it was before — its thumbnail image (/Thumb) and the producing application's private data (/PieceInfo) — while a page no mark touched keeps both; the counts are reported; and the saved file, which an applied redaction forces to be a full rewrite, contains neither.
- Audit: Started from the module's own promise — content under the marks is removed 'for good' — and asked what a reader could still show after a redaction. The glyph, image, vector, annotation, field, tag and old-revision paths were already handled (each has a test, and applying a redaction calls require_full_save so a write_incremental becomes a full rewrite). Two page-level objects were not: /Thumb is an image of the page as it was, and /PieceInfo is the producing application's private data, which may contain its own copy of the page description; both are attached to the page dictionary, both are copied into the saved file by the full rewrite while the key is present, and neither can be reached by a mark. They are now removed from every page the operation touched, and counted in the report (thumbnails, private_data). Three decisions came out of the audit. The removal is per redacted page rather than document-wide, because a page nobody marked still has a correct thumbnail and its own private data — tested with a two-page document where only the first page is marked. It is unconditional: a thumbnail is exactly the picture the redaction exists to destroy, so leaving it to a separate optimisation would be a footgun (readers regenerate thumbnails; the file loses a cache). And it happens after the annotation pass on the same page object, so a page whose annotations were rewritten cannot keep a stale copy. Re-audit: the counts are per page and saturate nothing; both keys are optional in ISO 32000-2 (§12.5.3 /Thumb, §14.5 /PieceInfo) so a missing one is not an error and no shape is assumed; the key names are matched on the page dictionary only, so an /XObject named Thumb in resources is untouched; and the parity record for applying redactions now states it, with the two new tests cited.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so none of the Rust — production or test — was compiled or run here; it is verified by CI or not at all. Not claimed: XFA packets, document /Info and XMP metadata, or attachments, which a redaction does not remove and a user can clear with Sanitize document; a share-copy report that states what was covered; and any change to the appearance of the redacted page.
- Ci: passed
- Notes: Bounded part of REC-S01 (verified redaction and a sanitized share copy), which stays open: the content under the marks, the tags that described it and the next save were already handled, and this closes the copy of the page that sat beside the content, reachable by no mark. The audit asked what else in a document is a picture or a description of a page as it was, and found two things redaction ignored: /Thumb, an image every reader shows as the page's thumbnail (so a hover or a file manager revealed what the black box covered), and /PieceInfo, the producing application's private data, which can hold its own description of the page. Both are optional caches no reader needs, so a redacted page loses them and pages without marks keep theirs. Still open in REC-S01: XFA packets, document /Info and XMP (a redacted phrase can also live in the title), attachments a user did not ask to remove, and a share-copy report that lists what was and was not covered.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: parity/acrobat-features.toml parses, and each cited evidence entry names a test function that exists in the file it points at.
- Local evidence: The docs suite CI runs passes locally (29 tests).
- Local evidence: Three new tests: a redacted page loses both keys and the markers inside their objects while a page without marks keeps its own; the same through the automation tools (open, mark by find, apply, save), reading the saved bytes; and the per-page split of the counts.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40682881690
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40682881658
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40682881592
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40682881581
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40682881590

### B020: Say the same thing about what works everywhere a user reads it

- Status: **complete**; parent(s): REC-R12.
- Acceptance: The README's recommended-tool table and the interface's own tool catalogue name the same tools, in the same order, under the catalogue's labels; every command the README prints is in the command registry; every tool group the catalogue does not call Ready is listed with the catalogue's own count of working tools and its own milestone; a tool the interface calls planned is not a command that already runs nor a feature the parity inventory records as shipped; and CI fails when any of these drift apart.
- Audit: Started from the recommendation's acceptance line — "README UI tools and release notes agree on supported operations and partial implementations" — and from the ledger's warning that this was a proposal with no exact parity mapping, so the first job was to bound it. The audit read the four surfaces and compared them mechanically: `README.md` (Recommended Tools), `crates/engine/src/catalog.rs` (23 groups, 145 items, each with an `Availability`), `crates/engine/src/commands.rs` (181 registered commands) and `crates/ui-egui/src/home.rs` (the `RECOMMENDED` cards), with `parity/acrobat-features.toml` (833 records) as the fifth, independent opinion on what shipped. Four disagreements came out, listed in the notes. Five decisions came out of fixing them. (1) The README table is now machine-checkable: each row names its tool group as a code span and exactly one command, so the check can bind a row to a group and a command to the registry, and prose stays prose. (2) The check parses the real catalogue rather than a copy, and raises `LookupError` when the parse stops matching the file (a renamed struct, a missing file), because a checker that quietly reads zero groups passes forever. (3) The group-level `Planned` convention — "this group completes in Mx; items marked Ready work today" — was already implemented (`panels.rs` prints exactly that banner) and was documented rather than changed; what was wrong was two items inside a Ready group claiming to be planned. (4) The new README section "What is not finished yet" is a table of counts, so a user can see that Edit a PDF is 13 of 14 tools rather than read a claim of completeness; its numbers come from the catalogue and the check compares all three cells. (5) The catalogue-versus-registry rule lives in Rust next to the existing `every_ready_catalogue_item_is_a_registered_command`, and the catalogue-versus-parity rule lives in Python because that inventory is TOML. Re-audit: every rule has a fixture test that breaks exactly that rule in a throwaway copy of the real five files (21 drift cases plus the gate), so a rule that stops firing fails the suite; the rules were then run against the clean tree, which passes; and the boundaries were re-checked by hand — the README's remaining prose about capabilities (the Features list) still matches the catalogue's Ready items, and nothing here claims Acrobat parity, which `parity/acrobat-features.toml` scores separately.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so the three Rust changes — two catalogue items moving from Planned to Ready, the Home card array gaining `redact`, and the new converse test — were not compiled or run here; they are verified by CI or not at all. The Python side was run. Not claimed: generated or checked release notes; per-item readiness in the README; a machine-readable capability manifest; any change to how the interface reports a planned group (only the two stale items were corrected); or Acrobat parity for any Ready tool. One stale artefact remains and is recorded rather than fixed: `docs/images/linkco-home-dashboard.png` still shows the eight-card dashboard with hand-written blurbs and a v0.3.0 footer, so it predates both the current card rendering and the ninth card; rendering a new one needs a build and a display, neither of which this checkout has.
- Ci: passed
- Notes: Bounded part of REC-R12 (stable capability and limitation disclosure), which stays open. What this closes is the contradiction inside the repository: three places tell a user what the build can do — the README's Recommended Tools table, the tool catalogue the interface draws, and the Home cards — and nothing compared them. The audit found four disagreements: the README named `organize`, `edit`, `export`, `fill_sign` and `protect` in a column headed Primary Commands, but those are catalogue group ids, not commands; one row named `file.reduce_size`, a command that has never existed (the group is `compress`, the commands are `optimize.reduce` and `optimize.advanced`); redaction, five Ready tools and a flagship of the product, was on neither the README table nor the Home dashboard; and the two annotation items `Cloud` and `Stamp` were marked `Planned("M5")` while their commands were registered, reachable from the interface (the cloud tool in `crates/ui-egui/src/comments.rs`, the stamp palette) and recorded as shipped in `parity/acrobat-features.toml` with UI tests — working tools telling users they were coming in a milestone. All four are fixed, and the agreement is now checked rather than intended: `docs/implementation/check_disclosure.py` (run by the docs step in CI, 22 unit tests) reads the real files and fails on drift, and `crates/engine/src/commands.rs` holds the catalogue-versus-registry promise in both directions. Still open in REC-R12: release notes are per-release history and are not generated or checked; the README discloses readiness per tool group, not per tool; there is no machine-readable capability manifest for a support desk or a partner to read.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: python3 docs/implementation/check_disclosure.py --check passes on this checkout, and --summary lists all 23 tool groups.
- Local evidence: python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes: 51 tests, 22 of them new (one gate on the real files, 21 drift cases).
- Local evidence: python3 docs/implementation/build_backlog.py --check passes after regeneration.
- Local evidence: Each README row's claim was checked by hand against the items of its group in catalog.rs.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40702890770
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40702890909
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40702890816
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40702890916
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40702890720

### B021: Copy what is on screen at the resolution it is shown at

- Status: **complete**; parent(s): REC-R02.
- Acceptance: A snapshot of a region is rendered at exactly the scale the page is drawn on screen (zoom × 96/72 × pixels per point), so the copied image holds one pixel per screen pixel and is never resampled; a selection too large for the renderer's tile limit (4096 pixels a side) is copied whole at a lower scale instead of being cropped; and the size the editor reports is the size of the image it copied.
- Audit: Started from a report that the pixels of a snapshot are blurry, and asked which surfaces raster a page and at what scale. Six did: the canvas (`canvas::render_scale`: zoom × PT × pixels per point), the print preview (`print_ui`, page-on-sheet scale × pane scale × pixels per point), the accessibility dialog's figure picture (380 × pixels per point over the figure's width), image export and the command line (dpi / 72), the automation `page_render` (dpi / 72) and the snapshot. Five of the six were device-exact; the snapshot was the exception, and its own comment said 'at the current zoom', which is what the code did rather than what the user sees. The arithmetic is a 4/3 shortfall at every zoom and every screen scale. Three decisions came out of the audit. (1) The scale is now the canvas's, written once as `snapshot_scale` and compared against `canvas::PT` in a test, so the two cannot drift apart again. (2) The renderer draws a tile of at most 4096 pixels a side and silently clamps anything larger, which would have cropped a big selection down to its top-left corner; the scale is now reduced to fit that tile, so the whole selection is copied. (3) The arbitrary 8-pixels-per-point ceiling is gone: it made a deeply zoomed-in snapshot softer than the screen, and the tile limit is the real constraint. Re-audit: the size the editor reports comes from the renderer's own output width and height, so a lowered scale is reported honestly; the start corner still floors to a whole pixel so the copy does not drift by a fraction; a degenerate zoom or rectangle returns a finite scale or an error rather than NaN (three unit tests); and the UI test now measures the copy against the area's size on screen instead of only checking that something was copied. The other five surfaces were re-read and left alone.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so neither the change nor its tests were compiled or run here; they are verified by CI or not at all. Not claimed: any change to the rendering of the page on screen (it was already device-exact), to colour management, or to the clipboard's own colour handling; a fidelity benchmark against a reference renderer; or a regenerated README screenshot — `docs/images/capture.sh` now captures at 2× without the resampling `--width` used to apply, but the committed images were made by an older build and replacing them needs a machine that can run the renderer.
- Ci: passed
- Notes: Bounded part of REC-R02 (independent rendering-fidelity benchmark), which stays open. The defect was in one line: `Edit ▸ Take a Snapshot` rendered the selection at `zoom × pixels per point`, while the canvas draws the page at `zoom × 96/72 × pixels per point` (`canvas::render_scale`). Every snapshot therefore held three quarters of the pixels the same area showed on screen — a copy that is soft the moment anything scales it back up to the size it came from, however sharp the page looked. Two smaller faults were in the same function: the scale was capped at 8 pixels per point, so a snapshot taken deeply zoomed in was coarser than the screen, and the area was only bounded by a 64-megapixel error rather than by the 4096-pixel tile the renderer actually draws, so a selection over that (about 34 × 34 inches at 120 dpi) was refused instead of copied. The snapshot now uses the canvas's own device scale, comes down only as far as one renderer tile requires, and copies a large selection whole at the lower resolution. Still open in REC-R02: a fidelity benchmark against a reference renderer, colour-management checks, and the tests that would show a rendering regression rather than a copying one.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: The three new unit tests in crates/ui-egui/src/zoom_snap.rs assert the scale equals canvas::render_scale for five zoom/screen-scale pairs, that a 2000 × 1500 point selection is fitted to one 4096-pixel tile, and that a degenerate zoom never yields a zero, NaN or infinite scale.
- Local evidence: crates/ui-egui/tests/viewer.rs::marquee_zoom_and_snapshot now asserts the copied image is as wide and as tall as the same area on screen (within a pixel and a half), which is the assertion that fails against the old formula.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes (51 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40824850924
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40824850797
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40824850836
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40824850820
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40824850900

### B022: One malformed page or a failed export does not spoil the rest

- Status: **complete**; parent(s): REC-R06.
- Acceptance: A page the renderer refuses says why on the page, states how often it has been tried, and is retried on a short backoff a bounded number of times instead of being either given up on at the first error or asked for again for ever; an edit, a rotation or a zoom tries it again; only that page is reported, and neighbouring pages, thumbnails, print previews and other open documents keep drawing; and an export that fails reports why, leaves the document open and unchanged, and the next export to a real folder works.
- Audit: Started from the recommendation's acceptance line — one malformed page or a failed export leaves other tabs and the original document usable — and asked what the interface does with a failure today. `DocView.errors` was a `HashMap<usize, String>`: set once by `receive_result`, cleared only by `page_changed` (an edit) or `invalidate_content`, and used in three other places as a permanent 'do not ask again' flag. Four defects came out. (1) A failure with a passing cause was permanent: the page stayed blank, with its error box, until the document was reopened — the one recovery the reader had was to close the file. (2) The field's own comment said 'never re-requested', but the demand loop in `draw` pushed the page's raster every frame and only the queue's de-duplication (`if queue != last_queue`) prevented a render storm: a fragile invariant that nothing tested. (3) Thumbnails, print previews and organize-grid renders were blocked for that page for ever, so a page that failed at one zoom never even got a thumbnail. (4) Nothing told the reader the page had been tried more than once. Five decisions came out of the audit. A failure is a record rather than a string. The retries are bounded (two, after 1 s and 4 s) because a genuinely broken page must not cost a render per frame. Only the document view's own demand — a whole-page raster or a tile — can clear a failure when its tag changes; thumbnails and print previews are gated by the same schedule but never clear it, because two kinds of request with different tags would otherwise keep reviving each other for ever. Rotation clears the failure explicitly, because rotating the view does not change the render scale and so would not otherwise retry. And the page says how often it was tried, so a repeated failure is visible rather than mysterious. Re-audit: `waiting_since` is dropped when a failure is recorded, so the 'Still rendering' hint cannot contradict an error; the automatic attempts are counted in the record and stop at three (`attempts` includes the first failure), tested at the boundaries; the export side was checked too — the atomic writer already leaves the target intact — and a new automation test proves a failed export leaves the document open, unchanged and exportable again. Three more findings came out of the re-audit and are fixed with it. A retry that succeeds must clear the record, or the error card would keep covering a page that has drawn — `receive_result` now drops a failed page's record when a whole-page or tile render comes back, and a thumbnail that comes back says nothing about the page itself. A failure reported by a demand other than the one that failed first must not restart the schedule, or a page failing as a page and as a thumbnail in turn could keep reviving itself; only the recorded demand is counted. And the retry needs no new command: zoom and rotate are the existing ways to change the demand, the card names them, and the agent control channel already reports `page_errors` per document. The state machine is driven directly rather than through a synthetic file: hayro substitutes A4 for a degenerate page box (`base_dimensions`), so a refusal cannot be produced from a PDF the UI would accept, and the renderer has no other refusal a synthetic file can reach. A first attempt at a shell test with a zero `/MediaBox` page asserted an error that never came, which is how that was found; it was replaced by a DocView test with real `RenderRequest`s and `RenderedPage`s. Not changed: a renderer panic inside a worker is still handled by worker replacement, which was already tested.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so none of the Rust — production or test — was compiled or run here; it is verified by CI or not at all. The Python side was run. Not claimed: a job centre that lists and cancels work in progress; per-document rollback beyond the atomic save; a diagnostics bundle; recovery from a renderer panic beyond the existing worker replacement; a UI-level test of a renderer refusal, because hayro substitutes A4 for a degenerate page box and the renderer has no other refusal a synthetic file can reach, so the state machine is driven directly with real requests and results instead of through the shell; and any claim that a transient failure is always recovered — the retries are bounded on purpose, and the page then says so.
- Ci: passed
- Notes: Bounded part of REC-R06 (recoverable per-document operation failures), which stays open. What this closes is the page that was broken for the life of the tab: a renderer refusal was stored as a bare string and cleared only by an edit, so a failure with a passing cause — a retired worker, a brief allocation failure, a page that lost its race with a resize — left the page blank until the document was reopened, while the comment on the field said it was 'never re-requested' and the demand loop went on demanding it every frame. A failure is now a record: the reason, the demand that failed, how many attempts it has had and when the next is due. It is retried after 1 s and 4 s and then waits for the demand to change, so a page that is genuinely broken costs two extra renders rather than one per frame, and thumbnails and print previews — which used to be blocked for that page for ever — follow the same schedule. Changing the view (a zoom, a rotation), editing the page or reopening it tries again, and the page says how often it was tried. Still open in REC-R06: a job centre that lists work in progress and cancels it, per-document transaction rollback beyond the atomic save, a diagnostics bundle, and recovery from a renderer panic inside a worker beyond the existing worker replacement.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/ui-egui/src/canvas.rs::tests::a_failed_page_is_retried_twice_and_then_waits_for_the_view_to_change checks the schedule at its boundaries (not due before 1 s, due at 1 s, then 4 s, then never).
- Local evidence: crates/ui-egui/src/canvas.rs::tests::a_refused_page_is_retried_twice_then_waits_for_a_new_demand drives a real DocView: sixty frames of demand inside the first second ask for nothing, the two retries are admitted and counted, a spent failure is not admitted even at t = 100 000 s, a new demand is a fresh attempt, and a render that comes back removes the card.
- Local evidence: crates/automation/tests/automation.rs::a_failed_export_leaves_the_document_open_and_usable exports into a path that is a file (the error is reported), checks the open documents are unchanged, then exports into a real folder and finds the PNG.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes (51 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40843250000
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40843250166
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40843250147
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40843250027
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40843250254

### B023: See what the other version changed before replacing it

- Status: **complete**; parent(s): REC-R05.
- Acceptance: When the file of an open document changed on disk, the save-conflict prompt says what the other version holds — how many pages and when it was written, read from the file itself — and offers to open that version beside the document and show the differences with the existing compare, so the reader chooses between comparing, saving a copy and overwriting with the facts in front of them; comparing writes nothing and leaves the document unsaved, and its copy cannot be saved over the original; a version too large or too damaged to open is refused with a reason instead of freezing the window; and the automation control channel reports both the change and the held save.
- Audit: Started from the recommendation's acceptance line — concurrent modification prompts for compare, save-copy or explicit overwrite instead of silent loss — and asked which of the three the interface actually offers. Two were there. Overwrite and Save As… were bounded by B010, and Cancel writes nothing; the poll added by B012 notices a rewritten, renamed or deleted file while the document sits idle. Compare was not: the prompt named the situation and left the reader to guess its size. The audit also found that the parity table had no entry for any of the three components, that the control channel reported neither the disk state nor the held save, and that SaveConflict carried only the document and path, so the prompt had nothing to say about the other version. Six decisions came out of it. The facts are read from the file at the moment the conflict is raised, not per frame, because a prompt is raised once per save attempt. They are bounded by READ_LIMIT (32 MiB) with a capped read that stops one byte past the limit, so a huge file is never loaded to discover that it is huge; a version that cannot be parsed still gets a prompt, with no page count claimed for it. Compare opens the other version with no path, so it cannot become an accidental second way to overwrite the original. The comparison is the existing doc.compare path — the same one the Compare Files dialog runs — with the file on disk as the older version and this document as the newer one, so the panel, the shading and the report behave exactly as elsewhere. The held save is dropped, not re-attempted: comparing must not write, and the next save asks again. The disk state and the held save are exposed on the control channel, which is the automation surface this feature can have without inventing a headless duplicate of a modal. Re-audit: the facts are re-read on every raise, so a second attempt after another program wrote again describes the new bytes; a rotation of state — compare, then cancel, then overwrite — leaves no stale comparison pointing at a closed document (the copy is an ordinary tab the user can close); the password prompt a pathless encrypted copy would raise is cancelled and reported instead of stacking two dialogs; and the five new strings are in all sixteen catalogs with the catalogs' SHA-256s re-recorded in ATTRIBUTION.toml. A last finding is about the audit trail itself: `cargo xtask parity` is not one of the five workflows, so nothing has been validating the feature table. Run by hand, it rejected five evidence references B021 and B022 had written as `path.rs::tests::fn`, which the validator splits at the first `::`; those are corrected to the `path.rs::fn` form the rest of the file uses. It also reports three `print.*` features citing tests that no longer exist under those names (`crates/print/src/tests.rs::windows_printers_carry_one_default_and_keep_their_names`, `::the_print_script_renders_the_job_and_reaches_the_spooler`, `::the_windows_job_is_the_environment_of_the_print_script`). That drift predates this component and is left alone rather than repointed at a test whose claim would have to be guessed; the finding is recorded here instead.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so none of the Rust — production or test — was compiled or run here; it is verified by CI or not at all. The Python side was run. Not claimed: the CLI's conflict check, a web-build equivalent, identity-based rename detection off Unix, Acrobat parity for the prompt's wording or options (the table's entry for this feature marks it partial and says so), and any guarantee that a comparison of two very large documents is quick.
- Ci: passed
- Notes: Bounded part of REC-R05 (external-file change and save-conflict detection), which stays open for the command line. B010 already refused to overwrite a file another program changed, offering Save As, Cancel or Overwrite, and B012 already polled the open files and reported a rewritten, renamed or deleted one. What neither did was the third option the recommendation names: a comparison. The prompt said a file changed, not what changed, so the reader decided between losing their work and losing the other program's work without seeing either. The prompt now states the other version's page count and when it was written, and Compare opens that version beside the document and runs the app's own text and visual compare, marking the differences on this document's pages. The copy is opened without a path, so it cannot be saved over the file it came from; the deferred save is dropped rather than performed, so the document stays unsaved and saving again asks the same question. Both the facts and the compare read the file at most up to 32 MiB (conflict::READ_LIMIT) and through the parser's own catch-unwind, so a hostile or huge file is refused with a sentence rather than stalling the window. The facts also go to the agent control channel: each document reports its disk state (changed, renamed to a path, or gone) and a top-level save_conflict reports the held save with the other version's pages and bytes. Still open in REC-R05: the CLI's pdfcraft-cli edit --out writes with std::fs::write and checks nothing, so a command line edit can still replace a file another program wrote; the web build has no local path to watch; and the identity-based rename notice is Unix-only.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: The three new unit tests in crates/ui-egui/src/conflict.rs read a real two-page file (page count, size and modification time), show that an unparseable file is still described without claiming pages, and prove the capped read stops at the cap rather than loading the file.
- Local evidence: crates/ui-egui/src/editing.rs::the_other_version_opens_under_a_name_that_names_it keeps the copy's title recognisable and its extension intact.
- Local evidence: crates/ui-egui/tests/conflict.rs::the_other_version_can_be_compared_before_anything_is_written drives a real conflict through the shell: the prompt knows the other version has 3 pages, clicking Compare opens it, the compare runs with the disk version as the older document, nothing is written and the document stays unsaved.
- Local evidence: crates/ui-egui/tests/control.rs::a_file_that_changed_on_disk_is_reported_with_the_held_save reads the disk state and the held save back through the control channel.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes (51 tests).
- Local evidence: All 247 recorded asset SHA-256s match their files, including the sixteen edited catalogs.
- Local evidence: Every evidence reference this component adds was checked against the function it names, and every command and tool it lists against the two registries the parity validator reads.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40870833445
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40870833461
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40870833439
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40870833434
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40870833451

### B024: Stop any background job, and see what every one of them is doing

- Status: **complete**; parent(s): REC-R04.
- Acceptance: While the app is working on something that leaves the interface thread, one card at the bottom of the window names each job, says what it is doing now and how far it has got, and offers a Cancel that stops that job and no other; a stop is safe — the item in hand finishes and its file is written whole or not at all, no further item starts, and the card says Cancelling… until the worker reports — and it is answered the same way by the optimizer, by text recognition on one document, by text recognition on a folder of files, by an action run over files, and by an export; the same jobs and the same stop are on the agent control channel, so a script sees what the person sees and stops the job the person would; and nothing that runs off the interface thread can freeze editing while it runs.
- Audit: Started from the recommendation's done-when — OCR, print, convert and batch jobs show stages, can cancel safely, and do not freeze editing — and asked, for each of the five kinds of work that leave the interface thread, three questions: does the reader see a stage, can they stop it, and can it hold up editing. The answers were uneven, and the audit named why. The optimizer had a card and a Cancel; text recognition had a cancel flag (`cancel_ocr`) that nothing in the interface ever called, so an OCR run could not be stopped at all; export and action runs reported into the toast, a single slot shared with every other notice, so a save confirmation hid the progress of the job that was running; the folder-based recognizer had no progress reporting beyond a lock the poll read. The four stop flags were four separate designs (an AtomicBool here, a `cancelled` field there, a closure returning false there), which is how the unevenness happened. Five decisions came out of that. One stop type (Cancel, an Arc around one AtomicBool) is shared by the card, the control channel and the worker, so a stop asked from a screen reader, from a script or from the card is one stop. One batch loop (run_batch) answers a stop the same way for every job: the item in hand finishes, no further item starts, and the outcome says whether anything was given up — so a stop that arrives after the last item is a finished batch, not a cancellation, and the summary does not claim otherwise. A stop is cooperative and answered between items, because an item is one page's recognition or one file's write and a job that cannot be interrupted must not pretend it can; nothing kills a thread. A job is registered before its worker starts and removed by the poll that was already waiting for it, so no watchdog is needed and a job that finishes in the same call (tests and automation run inline) never leaves a row behind. And the card is the report: the same list is drawn on screen and serialized on the control channel, so an agent cannot see a job a person does not, or stop a different one. Re-audit found four faults of this component's own, all fixed here: the export registered its job before the folder picker returned, so dismissing the picker would leave a ghost row with no worker — registration moved inside the branch that knows the folder; the Host trait grew the two new methods twice (a duplicate block from the same edit) — the copy is gone; ActionRun carried a stale Default derive after it gained a job id, which cannot default — the derive and the stray doc comment are gone; and the folder recognition's summary counted only files it wrote while the wording said "in {n} files", which is now the same number the loop reports. Two smaller corrections: a stopped export now says so in the sentence the toast already wraps in "to {dir}", and cancel_ocr stops the folder batch as well as the single document, since both are recognitions the reader started. Three more came from CI and from the new tests. The export test showed that a stop between pages reported the count from before the page in hand, so the card said 0 of 2 after one file had been written: the count is now stored before the stop is answered. The Czech catalog test refuses leading or trailing whitespace in a translation, and the stopped-after note begins with a space because it is a suffix, so that entry is not in the Czech catalog, which covers the menus only; the other fifteen carry it. And the card test is about routing rather than clicking after all: a click on one of two identical Cancel labels, and then on the single one left, cancelled nothing in that harness even with a document open, while the optimizer card test's click on the one Cancel of a one-job card works, so the multi-row test drives the stop through the call show_progress makes (cancel_job with the clicked row's id) and leaves the click itself to that test; the finding — that a synthetic click on this card is not reliable in the harness — is recorded rather than papered over. The audit also noted a drift it did not cause: docs/localization.md still describes the catalogs as holding 2,000-2,140 entries and names 2,047 for Ukrainian, 2,000 for Brazilian Portuguese and 2,137 for Arabic, while the sixteen files now hold 2,215-2,233 each, so those figures have been stale for some components and no test reads them; the counts are left as written rather than replaced by numbers this component would have to keep current by hand.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and the craft-libs dependency needs the network), so none of the Rust — production or test — was compiled or run here; it is verified by CI or not at all. The Python side was run. Not claimed: print jobs and the Word/HTML/RTF conversions, which still run on the interface thread and are therefore still open in REC-R04; a job queue, since each kind still runs one at a time; any promise that stopping is immediate — an item in hand (one page at 600 dpi, one large file) finishes first, by design; and Acrobat parity for the card's wording or placement, which the feature table's entry marks partial and says so.
- Ci: passed
- Notes: Bounded part of REC-R04 (the cancellable background-job centre), which stays open for print jobs and for the Word, HTML and RTF conversions. Before this component the five kinds of background work each reported themselves in their own way, and only one of them could be stopped: the optimizer had a private card with a Cancel button, text recognition had a cancel flag but no button anywhere that reached it, and the other three rewrote a toast every few hundred milliseconds, which any ordinary notice then replaced. There is now one job centre (crates/ui-egui/src/jobs.rs): a job id, a cooperative stop request shared with the worker, the list the card draws and the control channel reports, and one batch loop every multi-item job runs, so a stop means the same thing everywhere. The card lists up to three jobs with their own eased progress bars (further ones are counted), the Cancel belongs to its own row and is withdrawn once a stop is asked for, and the toast is lifted above the card instead of over it. The jobs are also on the control channel: ui.state reports each job's id, kind, name, stage, done and total, fraction and whether a stop was asked for, and ui.jobs with {"cancel": id} asks one to stop and answers with the list. Four new strings (the folder-recognition name, the file stage, the stopped-after note and the counted remainder above three jobs) are in all sixteen catalogs, and the page stage reuses the catalogs' existing Page {p} of {n}.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/ui-egui/src/jobs.rs::a_stop_request_is_shared_idempotent_and_never_goes_back proves one flag behind every clone, and that asking twice does nothing new.
- Local evidence: crates/ui-egui/src/jobs.rs::a_batch_stops_before_the_next_item_and_keeps_what_it_finished stops during the second of four items and shows that exactly two started, both finished, and the outcome says the batch was cancelled.
- Local evidence: crates/ui-egui/src/jobs.rs::a_batch_stopped_before_it_starts_touches_nothing, ::a_batch_records_each_failure_and_carries_on, ::a_stop_that_arrives_after_the_last_item_is_not_a_cancellation and ::progress_is_reported_before_each_item cover the other three edges of the stop contract and the progress the card is given.
- Local evidence: crates/ui-egui/src/jobs.rs::the_centre_lists_what_is_running_and_forgets_what_finished registers two jobs, stages one, refuses a NaN fraction, cancels one and proves the other untouched, then refuses to cancel a finished job.
- Local evidence: crates/ui-egui/src/optimize_ui.rs::the_progress_card_shows_the_stage_and_cancels drives the card through a real shell: the row reads "Optimize PDF…: Optimizing… image 4 of 10" at the stage's own 0.275 fraction, Cancel asks the worker's token and the row becomes "Optimize PDF…: Cancelling…" with no second Cancel, and the row goes when the worker reports.
- Local evidence: crates/ui-egui/tests/ui.rs::the_jobs_card_lists_each_job_and_shows_which_one_is_stopping lists two concurrent jobs with a Cancel each, stops one by its row id — the call show_progress makes with the clicked row's id — and proves the other job's worker was not asked to stop, that the stopped row says Cancelling… and offers no second Cancel, that only the running job is still offered one, and that finishing a job removes only its own row.
- Local evidence: crates/ui-egui/tests/control.rs::jobs_are_listed_and_stopped_one_at_a_time reads the jobs back through ui.state and ui.jobs, stops one of two by id, and gets an error rather than silence for a job that is not running and for a cancel that is not an id.
- Local evidence: crates/ui-egui/src/export_ui.rs::a_stop_between_pages_keeps_the_page_in_hand_and_starts_no_other stops an export while its first page is being written and shows that the first page's PNG was written whole, the second page never started, and the message and the card both say 1 of 2.
- Local evidence: crates/ui-egui/src/export_ui.rs::a_stop_before_the_first_page_writes_nothing shows a stop that arrives before the first page writes no file at all.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- Local evidence: All 247 recorded asset SHA-256s match their files, including the sixteen edited catalogs.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40904320313
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40904320485
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40904320284
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40904320636
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/40904320289

### B025: Say what a destructive batch would write before it writes it

- Status: **complete**; parent(s): REC-B03.
- Acceptance: Before a batch that writes files runs, the reader can ask what it would do and get, for every input, the exact file the run would write (the name it would pick, including a numbered one when the plain name is taken), whether a file is already there and would be replaced, what the input itself holds (size, pages, title, whether it is encrypted or unreadable), and what about the run cannot be undone — with nothing written, no folder created and no document touched; the answer carries the call that would carry the plan out, and the names in it are the names the run then picks.
- Audit: Started from the recommendation's done-when — users inspect targeted paths, pages and metadata and irreversible changes before execution — and asked which destructive calls in this build a reader can inspect before running. Two answers came quickly: none, and the two that most need it are the batch writers, because they write a whole folder of files at once and their output names are chosen by the run, not by the caller. Four decisions followed. The plan is a tool rather than a flag, because a flag on action_run would still have to be trusted to skip the writing, while a read-only tool that shares the writers' naming code cannot drift from them; the shared functions are batch_input_name and action_output, and a test proves the plan's own approve call lands where the plan said. The plan is read-only in the tool table, which is what the MCP layer reads to tell an agent a call changes nothing, and it is tested to leave the tree byte-identical — no folder created, no output written. It reports what it knows and refuses to guess: an input that is missing, unreadable, or unopenable without a password is a per-file note saying the run would fail on it, and a file over the read cap is described by size and destination with its pages left unknown rather than loaded to be counted. And the destination is described with its context — whether the folder exists, whether a file is already there, and what that means (a replaced file cannot be brought back, because nothing in this path keeps a copy) — because "writes 3 files" is not a warning, while "replaces results/a.pdf, which is already there" is. Re-audit found four things. First, the plan and the run disagreed about a repeated file name: two inputs called report.pdf both went to report.pdf in a first draft of the plan, while the run writes report.pdf and then report (2).pdf — a plan that promises a file the run will not write is the one failure this component exists to prevent, so the run's numbering now takes the names an earlier input already claimed, and a test runs the plan's approve call to prove both files land where the plan said. Second, an OCR batch writes under the input's own name, so a repeated name there is not a number but a replacement of the earlier input's result, and the plan says so. Third, a path outside --root now refuses the plan outright: OCR refuses the whole call for one, and describing a batch that cannot be carried out would be as misleading as describing it wrongly. Fourth, two duplications in the code it touched. The action parser was about to exist twice, once in action_run and once in the plan, and a plan that parsed a different action than the run would be exactly the lie this component exists to prevent, so both now call plan::action_from_args. And the output-name logic in action_run was inline (a target check plus an unused-name search), which the plan would have had to re-implement; it is now one function that both call (action_output, which action_run calls with no names taken and the plan with the ones it has already promised). What the audit did not do, and records as a limit: the interface's own Action Wizard and Recognize Text in Files dialogs still start their runs without showing this plan, because that surface has no place for a confirmation yet; this component makes the plan available and truthful, and REC-B03 stays open for putting it in front of the reader.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so none of the Rust was compiled or run here: the production code and all seven tests were compiled and run by CI (see ci). The Python side, the formatting check and the asset hashes were run here. Not claimed: the same plan shown in the interface before a dialog's run (REC-B03 stays open for it), an approval step that can refuse (this only describes; the caller still decides), and a guarantee against the folder changing between the plan and the run — the plan is a statement about the moment it is asked, not a lock on the folder.
- Ci: passed
- Notes: Bounded part of REC-B03 (dry-run and destructive-operation approval plan), which stays open for showing the plan in the interface and for an approval step. Two automation tools take a list of files and a folder and write a result for each: action_run (an Action Wizard run) and ocr_recognize_files (a searchable copy). Both could only be discovered by running them on real files, and — found later, when REC-B09's profiles came to read the table's destructive flags — neither was even marked destructive, so a profile that trusted the table would have let both write files while believing they changed nothing; B026 marks them. batch_plan now answers the same call and writes nothing: the destination of every input, whether it would replace a file (with the file named), the input's size, pages, title, encryption and repair notes, the steps an action would run over it (or what OCR would change), a list of what cannot be undone, and an approve block holding the exact tool call that would do it. The naming rule is shared, not copied: batch_input_name and action_output are the functions the writers themselves call, action_run reuses the same action parser the plan uses (plan::action_from_args), and a test runs the plan's own approve call and checks the run picks the same names. Reading is capped at 32 MiB per input (plan::PLAN_READ_LIMIT, the same budget the interface gives the other version of a saved file) so a huge file is planned from its size and destination without being loaded. What this cannot promise: the folder's contents can change between the plan and the run (the plan says what is true when it is asked), and the approval itself — a token, a prompt, a confirmation the interface draws — is not built here.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/automation.rs::batch_plan_names_the_files_the_run_would_write_and_writes_nothing plans a three-input action run, proves the tree is unchanged afterwards, checks every destination and the pages and bytes taken from the files themselves, and then runs the plan's own approve call and gets the names the plan promised, including the a (2).pdf chosen because a file was already there.
- Local evidence: crates/automation/tests/automation.rs::batch_plan_reports_the_files_it_would_replace plans an OCR batch over a folder holding one earlier result and gets that file named as replaced, with the reason a replaced file cannot be brought back and what OCR's settings would do, while the planted file's bytes are untouched.
- Local evidence: crates/automation/tests/automation.rs::batch_plan_refuses_what_it_cannot_plan covers an unknown operation, an empty path list, an action that is neither named nor given steps, a name that is not a built-in action, an unknown step, an unsupported OCR language and a path or folder that leaves the root — and checks the tool is registered read-only and non-destructive and that a refused plan created no folder.
- Local evidence: crates/automation/tests/automation.rs::batch_plan_numbers_a_repeated_input_name_as_the_run_does plans two inputs called report.pdf, gets report.pdf and report (2).pdf, runs the plan's own approve call and gets those two files, then plans again over the folder and gets report (3).pdf and report (4).pdf.
- Local evidence: crates/automation/tests/automation.rs::batch_plan_reports_a_repeated_input_name_in_an_ocr_batch shows a repeated name in an OCR batch reported as a replacement of the earlier input's result, with no folder created.
- Local evidence: crates/automation/tests/automation.rs::batch_plan_takes_malformed_arguments_without_panicking shoots every argument with a null, array, object, number, string or wrong-typed value and asserts no call panics; the existing hostile-argument and root-confinement suites also run batch_plan.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- Local evidence: All 247 recorded asset SHA-256s match their files.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41175585317
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41175585231
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41175585277
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41175585232
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41175585327

### B026: A session may only do what it was started to do

- Status: **complete**; parent(s): REC-B09.
- Acceptance: A session can be started read-only, project-scoped or destructive; a read-only session lists and runs only the tools that change nothing, a project session writes only inside its root and runs a destructive tool only when it was started with that tool's name, and a destructive session runs everything as before; a refused call is refused before its arguments are read, names the profile and what would allow it, and changes nothing; and no document — its text, scripts, links, form fields, comments or embedded files — can move a session from one profile to another, because the profile is set where the session starts.
- Audit: Started from the recommendation's done-when — read-only, project-scoped and destructive profiles that document instructions cannot escalate — and asked what "permission" can even mean in this program today. The answer: a root (--root) that confines paths, MCP annotations that tell a client which tools are destructive, and nothing else. An agent could delete pages or overwrite the file it had just read, and its only limit was the folder. Four decisions followed. First, the profile is a rule kept by the server rather than advice given to the client: the check sits in Automation::call, the one door every tool call goes through, so it covers the CLI, the MCP server and any library caller, and it runs before the arguments are read — otherwise a caller could learn the schema of a tool it may not use, and a refusal could be masked by a malformed call. Second, the refusal says three things: which profile refused it, what the tool would do, and what would allow it (--approve <tool>, or --profile project/destructive). A refusal that only says no teaches an agent to retry; one that says what would allow it lets the person who started the server decide. Third, approval is by tool name at start-up, not by a token an agent could pass: a PDF cannot approve anything, and the model cannot manufacture consent, which is exactly the escalation the recommendation is about. Fourth, the default stays destructive. Making read-only or project the default would have been the safer-looking choice and the wrong one: every existing script and agent configuration would change behaviour without anyone asking, and a permission change nobody chose is the kind of surprise that gets a safety feature turned off. The profile is named in the server's instructions and in policy_status instead, so it is visible rather than assumed. Re-audit found four things, and the first was the one CI found for it: a read-only session could not open a file at all, because doc_open had never been marked read_only in the table — a profile called read-only that denies reading is useless, so opening is marked as the read it is. The two batch writers were not marked destructive in the table at all, so the project profile would have run them unapproved and the read-only profile would have run them as if they changed nothing — the table now marks both, and a test holds every file writer to it. The project profile could have been taken without a root, which would have promised confinement it had no folder to keep: with_policy now refuses it, and the CLI turns that into a usage error. And search found a second listing path — tool_search in compact mode — which would have advertised refused tools even after tools/list was filtered; it now filters through the same policy, and a name it cannot return says whether the tool is unknown or merely refused. What the audit did not build, and records as a limit: there is no interactive approval (a person clicking Allow, or a token per call) — the approvals are the ones the server was started with, decided by the person starting it; the profile is not shown anywhere in the desktop interface, so someone driving the app by hand cannot see what an agent attached to it may do; and the CLI's own run command has no --profile, because it runs one call in a process the person just typed, where the profile would only repeat the command.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so none of the Rust was compiled or run here: it was compiled and run by CI (see ci). The Python gates, the formatting check and the asset hashes were run here. Not claimed: an interactive approval step, a profile shown or changed in the desktop interface, protection against a person who can edit the server's own command line (they are the one granting permission), or any sandboxing beyond the tool boundary — a tool that is allowed still runs with the process's own file access inside the root.
- Ci: passed
- Notes: Bounded part of REC-B09 (MCP permission profiles and per-action approvals), which stays open for an interactive approval step and for showing the profile in the interface. Until now every session could do everything: the MCP server was opt-in and confined by --root, but nothing said that this agent may read but not write, and the destructive/non-destructive hints in the tool table were annotations for clients, not rules the server kept. There is now a Policy (crates/automation/src/policy.rs): a profile (read-only, project, destructive) plus the destructive tools a project session was started with by name. Automation::call checks it first — before the arguments — so the rule holds for pdfcraft-cli run, the MCP server and every direct caller, and a refusal is a ToolError::Refused (exit code 5, the CLI's existing refused kind). The MCP server lists and searches only what the policy allows, so an agent is not invited to call something that will be refused, and its instructions name the profile. pdfcraft-cli mcp takes --profile and --approve (repeatable, or comma-separated). policy_status reports the profile, approvals, counts and refusals so an agent can see its limits. The auditing that came with it found that the two batch writers, action_run and ocr_recognize_files, were not marked destructive at all — profiles that trusted the table would have let them write whole folders — so both are marked now and a test holds them to it. The default stays destructive, so no existing script or agent configuration is silently narrowed; narrowing is something a person asks for.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/policy.rs::the_read_only_profile_runs_only_the_tools_that_change_nothing compares a read-only session's own report with the table's read_only flags, reads a document through it, and checks that saving, rotating, a batch run and folder-wide OCR are all refused with a message naming the profile and the tool — and that a refusal comes before the argument check, and that nothing was written.
- Local evidence: crates/automation/tests/policy.rs::the_project_profile_allows_writes_inside_the_root_and_destructive_actions_only_by_name shows doc_save refused until approved by name, then written inside the root, with the other destructive tools still refused; approvals of an unknown tool, a non-destructive tool and under the read-only profile are errors; and the profile without a root is refused.
- Local evidence: crates/automation/tests/policy.rs::nothing_inside_a_document_can_widen_the_profile builds a PDF whose text, title property, comment and link URI all order the agent to grant itself every permission, opens it in a read-only session, reads the words back with text_extract, and shows the profile, the refusal list and the four refused calls unchanged — with no output created.
- Local evidence: crates/automation/tests/policy.rs::the_tool_table_marks_the_batch_writers_destructive holds action_run and ocr_recognize_files to the flags the profiles read.
- Local evidence: crates/automation/tests/automation.rs::file_writing_tools_are_not_read_only now covers the two batch writers as well as the three single-file writers.
- Local evidence: apps/pdfcraft-cli/tests/mcp_profile.rs::the_read_only_profile_lists_and_runs_only_tools_that_change_nothing starts the real server and compares its tools/list with the table, then checks a refused doc_save and a policy_status that says read-only.
- Local evidence: apps/pdfcraft-cli/tests/mcp_profile.rs::the_project_profile_needs_a_root_and_approves_destructive_tools_by_name checks the usage errors (no root, unknown tool, non-destructive name) and that the running server lists and refuses exactly the approved set.
- Local evidence: apps/pdfcraft-cli/tests/mcp_profile.rs::an_unknown_profile_is_a_usage_error names the three profiles in the error.
- Local evidence: The hostile-argument and root-confinement suites accept the new refusal as an answer, so every tool is still exercised with malformed and escaping arguments.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- Local evidence: All 247 recorded asset SHA-256s match their files.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41186112959
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41186112901
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41186112877
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41186112916
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41186112878

### B027: One session cannot eat the machine

- Status: **complete**; parent(s): REC-B07.
- Acceptance: A session can be started with a worker count, an input size limit, an output size limit, a batch item limit and a time limit; a file over the input limit is refused from its size before a byte is read, a result over the output limit is refused before its file is opened so nothing half-written is left, a batch over the item limit is refused before a single path is resolved, and a batch under a time limit stops between items, finishing the one in hand and reporting the rest as skipped rather than dropping them; every refusal names the flag that would allow it and changes nothing; and the session reports its limits and what they refused through limits_status, so the bound is visible rather than assumed.
- Audit: Started from the recommendation's done-when — concurrency, input and output quotas and timeouts that can be configured and audited — and asked what each part could mean in a program that is mostly one file in, one file out. Four decisions. First, the bounds belong to the session, not to a tool call: a call that could set its own limit could raise it, and the point is that the person who started the session decides what it may take. Limits is therefore a field of Automation, set with with_limits, and every tool reads it. Second, a quota must be answered before the work, not after: checking the size of a file you have already read into memory saves nothing, so doc_open stats before it reads, Budget::write checks before it opens the file — which is also why a refused save leaves no file at all — and the batch tools answer the item count before resolving a path or creating the folder they would write into. Third, the time limit is asked between items rather than enforced inside one. That is a bound on how much new work a batch starts, not an interruption: a file already being written is finished, and the files not started are reported as skipped so a caller can tell 'not done' from 'failed'. The alternative — killing an item mid-write — would mean the resource control could itself leave a half-written file, which is the fault the quotas exist to prevent. Fourth, and the least obvious: every quota defaults to zero, meaning no limit. A quiet 100 MiB default would have looked prudent and would have refused documents people already open, with an error about a limit they never set; the worker count is the only bound the build chooses for itself, because making the machine's core count a limit someone set would be a fiction. The audit is part of the answer, not decoration: checks, refusals by kind, batches stopped by the time limit and bytes written are counted per session and reported by limits_status, so a caller can see what the bound did. What the audit did not build, and records as a limit: the time limit is not a wall-clock kill inside an item, so one enormous file can still take as long as it takes; the desktop interface sets none of this (its own render pool has its own watchdog, untouched here); the counters live in memory for the session and are not persisted; and a limit is not a sandbox — an allowed call still runs with the process's own memory and file access inside the root.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so none of the Rust was compiled or run here: it was compiled and run by CI (see ci). The Python gates, the formatting check and the asset hashes were run here. Not claimed: a time limit enforced inside a single item, limits set or shown in the desktop interface, limits persisted between sessions, any sandboxing beyond the tool boundary, or a bound on the render pool — that pool has its own worker count and stuck-page watchdog and was left as it was. The batch item limit counts the files a batch is given, not the files it can produce: page_extract with separate, doc_split and doc_create with separate still write as many files as the document has pages or parts, because the recommendation's quota is about the work a caller asks for, not about the shape of the document.
- Ci: passed
- Notes: Bounded part of REC-B07 (bounded worker pools and resource controls). The recommendation asks for concurrency, input and output quotas and timeouts that can be configured and audited. Before this, there was no bound anywhere a session could set: doc_open read whatever it was given into memory, every tool wrote whatever it produced, action_run and ocr_recognize_files took as many paths as a caller listed, and the only concurrency constant was a private min(8) inside text extraction. There is now a Limits value and a per-session Audit in crates/automation/src/limits.rs. The quotas are answered where the work would start rather than after it: doc_open stats the file and refuses before reading it, every tool write goes through Budget::write (the twenty write_atomic call sites in this crate now go through it), and the batch tools answer their item limit before they resolve a path or create a folder — batch_plan included, because a plan that promised a batch the run would refuse would be a plan that lied. The time limit is asked between items, not during one: a file in hand is finished and the rest are reported as skipped, the same rule the job centre's stop follows, so a batch cannot leave a half-written file behind. The worker count replaces the private min(8) in extract_parallel. Defaults are the honest part of the design: every quota and the time limit default to zero, which means no limit, because a build that silently refuses a legitimate 900 MiB save is worse than one that does not, and because narrowing a session is something a person asks for. pdfcraft-cli run and mcp take --max-workers, --max-input-mib, --max-output-mib, --max-batch and --time-limit-ms, and limits_status reports the numbers and the audit.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/limits.rs::an_input_over_the_limit_is_refused_before_it_is_read opens a document under a 64-byte input limit and gets a refusal naming the limit and --max-input-mib, with no document opened and the refusal counted, then opens the same file under a limit that fits.
- Local evidence: crates/automation/tests/limits.rs::an_output_over_the_limit_leaves_no_file checks that a save over the output limit is refused before the file is opened, that no file exists afterwards, that the audit counts the refusal and zero bytes written, and that a generous limit writes and counts the bytes it wrote.
- Local evidence: crates/automation/tests/limits.rs::a_batch_over_the_limit_is_refused_before_anything_is_read refuses action_run and batch_plan with three paths under a two-item limit before the output folder exists, then runs the same batch under a three-item limit and gets three files.
- Local evidence: crates/automation/tests/limits.rs::a_time_limit_stops_a_batch_between_items_and_keeps_what_it_finished runs three files under a one-nanosecond time limit, gets the first written, the other two reported as skipped, timed_out true and exactly one file in the folder, then runs the same batch without a time limit and gets all three.
- Local evidence: crates/automation/tests/limits.rs::the_worker_count_is_clamped_and_reported checks that zero workers means one, that the default is between one and eight, that limits_status reports the count, and that extraction still covers every page under a limit of two.
- Local evidence: crates/automation/tests/limits.rs::a_session_without_limits_reports_zeroes_and_still_counts_what_it_did checks the default report is all zeroes (no limit) and that ordinary work is still counted.
- Local evidence: apps/pdfcraft-cli/tests/limits.rs::the_limits_flags_reach_the_session starts the real MCP server with all five flags and reads them back from limits_status.
- Local evidence: apps/pdfcraft-cli/tests/limits.rs::a_bad_limit_is_a_usage_error checks that a zero worker count, a non-numeric value and a negative value are usage errors (exit 2) naming the flag, before the server starts.
- Local evidence: apps/pdfcraft-cli/tests/limits.rs::a_session_without_the_flags_reports_no_limits checks the default run reports no quotas and a worker count of one to eight.
- Local evidence: The hostile-argument and root-confinement suites exercise limits_status and batch_plan with malformed and escaping arguments.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- Local evidence: All recorded asset SHA-256s match their files.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41192318681
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41192318634
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41192318649
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41192318635
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41192318640

### B028: A caller can tell what it is talking to, and what went wrong

- Status: **complete**; parent(s): REC-B02.
- Acceptance: The tool table carries one version, printed with the whole table by `pdfcraft-cli schema` and reported identically by the MCP server in `initialize` and `tools/list`; a caller can ask whether the build speaks the revision it was written against and gets an answer it can act on (exit 3 when the major version differs) rather than discovering the mismatch mid-job; the rule for bumping the version is written down and the major number is held by a test; every failure the tools can raise carries one stable kind from the same vocabulary the command line uses for its exit codes, and the MCP server returns that kind as a value (`structuredContent.error.kind`) so a client branches on it instead of parsing the message.
- Audit: Started from the two halves B015 left open and asked what a version has to be worth. The first decision was that the version is a property of the table, not of a tool or a call: a per-tool version would multiply the things to keep in step, and the unit a caller depends on is the set of tools it can call. The second was that the number must be reported in every place a caller can look — the CLI, `initialize`, `tools/list` — from one constant, so the three cannot disagree; `tools/list` carries it in `_meta` rather than inventing a field on the protocol's own `tools` array. The third was the bump rule: a version with no stated rule is decoration. The module documents two lists (additive changes bump the minor; removing or renaming a tool, making an optional argument required, removing or changing a documented result field, or changing what a tool does to a document bumps the major), and a test holds the major at 1 so that a bump is a decision someone makes rather than a typo. Because the document is built from `tools()` at call time, the count it prints cannot drift from the tools that exist — the audit of B026 had already found one listing path that drifted from the table, so this time the description reads the table itself. Fourth, the compatibility answer: `--schema-version V` compares majors only, because that is exactly what the version promises; a minor difference is compatible in both directions and the document is printed either way so the caller can see which minor it actually got. The failure taxonomy came next, and the audit of it changed the design twice. The first draft reflected the error enum one-to-one, which would have given `unknown tool` and `invalid arguments` their own private names; reusing the command line's `usage`/`unsupported`/`refused`/`failed` instead means a person who has learned the exit codes has learned the kinds. The second draft put the kind only in the text block; the MCP result now carries it as `structuredContent.error`, because a client that has to regex a message has not been given a machine-readable error at all. The audit also found that `tool_search` collapsed 'refused' and 'unknown' into one message, which is the one distinction an agent most needs when a tool is missing from its list; it now returns the kind with the message. What the audit deliberately did not do, and records as a limit: the engine's own errors are not typed, so a damaged document still arrives as `failed` at the tool boundary — typing them would touch every engine return path and is not what this component is for; there is no negotiation inside a session (the version is what the build has, not what the caller asked it to be); and the desktop interface neither reads nor shows the version, because it calls the same library in the same process, where a mismatch cannot arise.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so none of the Rust was compiled or run here: it was compiled and run by CI (see ci). The Python gates, the formatting check and the asset hashes were run here. Not claimed: typed engine errors (`malformed` stays a command-line kind; a damaged document is `failed` at the tool boundary), per-call or per-session schema negotiation, a persisted schema history (the version is a constant in the source, and the module's documentation is the record of what changed), a frozen snapshot of every past schema, or the desktop interface reading the version.
- Ci: passed
- Notes: Bounded part of REC-B02 (versioned schemas, stable exit codes and structured errors), whose exit-code half was B015. What was missing was the other two halves: nothing said which revision of the tool table a build speaks, so a script written against one version had no way to check the one in front of it, and a failure at the tool boundary was prose — an agent could not tell a misspelled argument from a refused profile from a damaged file without reading English. There is now `crates/automation/src/schema.rs` (TOOL_SCHEMA_VERSION, schema_document, tool_json, parse_version) and `ToolError::kind()`/`ToolError::json()`. `pdfcraft-cli schema [--schema-version V]` prints the document; with V it answers `compatible` by major version and exits 3 (`unsupported`) when it is not, printing the document anyway so the caller can see what the build does speak. The MCP server reports the version in `serverInfo.toolSchemaVersion` and `tools/list`'s `_meta.schemaVersion`, and every failed call now carries `structuredContent.error: {kind, message}` — in the direct path, through `tool_call`, and in `tool_search` (which now distinguishes `refused` from `unsupported` instead of returning one message for both). The kinds reuse the command line's vocabulary on purpose: one script can act on an exit code or a tool failure with the same match. `docs/api-stability.md` writes the promise down, including what is explicitly not promised (message text, list order, the number of tools).
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/schema.rs::the_document_describes_the_table_it_is_built_from compares the versioned document with the table itself: same tools in the same order, same read-only and destructive flags, and the identical input schema (one copy, not two).
- Local evidence: crates/automation/tests/schema.rs::every_tool_is_callable_by_a_name_that_is_unique_and_has_a_schema checks unique lower-case names, an object schema with described properties, and that every required key is described.
- Local evidence: crates/automation/tests/schema.rs::the_version_is_well_formed_and_still_the_first_major holds the major at 1, so a bump has to be a decision, and checks the version parses.
- Local evidence: crates/automation/tests/schema.rs::every_failure_kind_is_the_one_documented checks the kind of each ToolError variant against the documented vocabulary, that json() carries the kind and the same message as the display form, and that no two kinds share a name.
- Local evidence: crates/automation/tests/schema.rs::the_schema_document_is_json_a_client_can_read round-trips the document through text and finds doc_open in it.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_schema_document_carries_its_version_and_every_tool runs the real command and checks the version, the count, and that schema and tools list the same names in the same order.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_same_major_version_is_compatible_and_says_so asks for the current version, its `.0` and a `.99` minor and gets compatible true each time.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::a_different_major_version_is_unsupported_and_still_reports_the_table gets exit 3, the unsupported JSON envelope naming the asked version, and the document with compatible false on stdout.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::a_value_that_is_not_a_version_is_a_usage_error checks four malformed versions: exit 2, no document printed, usage on stderr.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_command_says_what_it_does_not_understand checks an unknown option, an unexpected argument, and that --help names the command and its flag.
- Local evidence: apps/pdfcraft-cli/tests/mcp_errors.rs::the_server_names_its_schema_version_in_both_places starts the real server and reads the version from initialize and from tools/list's _meta.
- Local evidence: apps/pdfcraft-cli/tests/mcp_errors.rs::a_failed_call_carries_its_kind_not_only_its_message checks usage for a malformed argument and failed for a missing file, with the text block still present.
- Local evidence: apps/pdfcraft-cli/tests/mcp_errors.rs::a_refused_tool_says_refused_and_an_unknown_one_says_unsupported checks refused under the read-only profile (with the profile named in the message) and the protocol error for a name that is not a tool.
- Local evidence: apps/pdfcraft-cli/tests/mcp_errors.rs::the_compact_meta_tools_carry_the_kind_too checks unsupported through tool_call, usage through tool_search, and refused for a tool the profile hides from tool_search.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- Local evidence: All recorded asset SHA-256s match their files.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41202464786
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41202464806
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41202464781
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41202464792
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41202464798

### B029: Every tool shows a call that works, and the call survives a save

- Status: **complete**; parent(s): REC-B01.
- Acceptance: Every tool that changes an open document carries a worked example in its own schema; the example is a valid call for that schema (no unknown keys, every required key present, the types and enum values the schema declares) and it is the same object the schema publishes; applying it, saving the document and reopening the saved file in a session that has never seen it shows the change; and a tool that changes a document without an example states why, with a test that fails a new writer that does neither.
- Audit: Started from REC-B01's done-when and from what a caller actually lacks: not a longer description of each tool — those are already written — but a call it can believe. Four decisions. First, an example is a *claim*, so it has to be executed: every example is run, saved, reopened in a session that has never seen the document, and checked, which is the only version of "documented" that survives refactoring. Second, the example lives in the schema rather than in docs, and the test consumes the published object rather than a copy, so there is one place to be right. Third, completeness had to be enforced, or the table would cover what was easy and miss what was added later: every non-read-only tool must have an example or a stated reason, and the test fails on a writer that has neither — the same shape the B026 policy audit used for the destructive flags, for the same reason (a table nobody checks drifts, and the drift is invisible). Fourth, the fixture is shared and described in the module: a three-page PDF opened as document 1 reading "Page 1", "Page 2", "Page 3", so every example reads alike and a reader can run them in order. Writing the examples was itself an audit of the schemas: it turned up tools whose arguments are not guessable (redact_mark takes a rect, or a find, or a pattern, or whole_pages), tools that need something before they make sense (measure_distance needs a scale), and tools whose name suggests the document but which write a file instead (doc_reduce, doc_optimize). What the audit decided not to do, and records as a limit: no examples for the read-only tools (they change nothing, so there is nothing to save), no example for the 81 writers that write files, print, sign, run OCR, act on the session or need a second document or a picture — a fabricated example for, say, sign_document would be a lie, and 80 of them are named in the test suite (the eighty-first, redact_clear, needs a mark to remove, which one call cannot have made first, and its reason says so); the default round-trip check for the remaining tools is the invariant every edit must keep (three pages, each still reading its own text), while the tools with a visible effect assert that effect (rotation, page order, labels, a bookmark, a comment, a link, a field, edited text, a script); and the examples are illustrations of a working call, not a matrix of every argument.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so none of the Rust was compiled or run here: it was compiled and run by CI (see ci). The Python gates, the formatting check and the asset hashes were run here. Not claimed: examples for read-only tools, examples for the 81 writers excluded with reasons (file writers, printing, signing, OCR, session and view tools, and the ones needing a second document or a picture), a proof that every argument of every tool is exercised (the examples are one working call each), a general JSON Schema validator (the test checks the subset the table uses: keys, required, types, minimum, enum), or anything about the desktop interface, which calls the same library in the same process.
- Ci: passed
- Notes: Bounded part of REC-B01 (complete tool coverage for the shipped GUI workflows), whose done-when is that every claimed headless feature has schema examples and end-to-end save/reopen tests. Before this, a tool's schema said which arguments it took and nothing about what a working call looked like: an agent had to infer one, and the only save/reopen tests were ones someone had thought to write (the page-editing round trip in automation.rs). There is now crates/automation/src/examples.rs — one example per tool that changes a document (26 of them, from page rotation to PDF/A conversion), and a reason for each of the other 81 writers — surfaced as `examples` inside the tool's schema by schema::schema_with_example, so `pdfcraft-cli schema`, `pdfcraft-cli tools` and the MCP server's tools/list and tool_search all show it. The example is single-sourced: the test runs the same object the schema publishes, so the two cannot drift. crates/automation/tests/roundtrip.rs holds three claims: completeness (every writer is exempled or explained, every read-only tool is neither), validity (a small schema check of every example), and the round trip itself (open a three-page fixture, apply the example, save, drop the session, reopen the file in a new session, check the effect). The example is a new key in every tool's schema, which is an addition a caller may ignore, so the schema version goes to 1.1 by the rule B028 wrote down — and the tests ask the constant rather than a literal, so nothing else moved.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/roundtrip.rs::every_document_changing_tool_is_exempled_or_explained walks the table and requires exactly one of an example or a reason for every tool that changes a document, and neither for a read-only one.
- Local evidence: crates/automation/tests/roundtrip.rs::every_example_matches_the_schema_it_sits_in checks every example against the schema it is published in (unknown keys, required keys, types, minimum, enum) and that the published example is the table's own object.
- Local evidence: crates/automation/tests/roundtrip.rs::every_example_survives_a_save_and_a_reopen runs all 26 examples on a three-page document, saves, drops the session, reopens the file in a new one and checks the change: rotation, page order, page count, labels, title, a bookmark, a comment, a link, a form field, edited text, added text, a document script — and for doc_protect that the saved file refuses to open without its password.
- Local evidence: crates/automation/src/examples.rs::tests checks the two tables never both describe one tool, and that every example is an object naming document 1.
- Local evidence: The published examples appear in the same place for all three readers: pdfcraft-cli schema, pdfcraft-cli tools and the MCP server's tools/list and tool_search (schema::schema_with_example).
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- Local evidence: All recorded asset SHA-256s match their files.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41216657569
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41216658391
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41216657755
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41216658031
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41216658508

### B030: A folder becomes a list of files once

- Status: **complete**; parent(s): REC-B04.
- Acceptance: A batch tool takes files or folders in `paths`; a folder is walked to a stated depth, with exclusion patterns, leaving out dot-names unless asked and leaving out the folder the run writes into; the same file reached twice — two spellings of one path, two overlapping folders, a link — appears once and the repeat is reported; a link to a folder is never followed, so a link cannot make a loop; what is left out is reported with a reason; and the plan, the preview and the run all describe the same list, because one function makes it.
- Audit: Started from REC-B04's done-when — loops, exclusions and duplicate events must not cause duplicate destructive processing — and from the two tools that could do that damage today. Three decisions. First, the guarantee has to be made once, before the destructive tool sees the list: a check inside the loop would have to be repeated in both writers, and the second copy is the one that goes stale. So expansion is a function, and every path in (two writers, the plan, the preview) goes through it. Second, the list a caller gets back must be the list the run uses: `batch_expand` reports the same expansion without writing, `batch_plan` plans it, and the plan's `approve` block now names the *files* the plan was made from rather than the original folder — approving is not a re-walk that could find something else, which was the honest gap in B028's shape before this. Third, what is not done must be refused rather than approximated: a folder over MAX_FILES is refused (a truncated batch that looks complete is worse than no batch), a depth over MAX_DEPTH is clamped and the clamp is in the schema, an empty exclude pattern is an error because it would silently match nothing, and a link to a folder is refused by rule so there is no counter to get wrong. The audit also looked for the ways a walk leaks or hangs: every file goes through `resolve`, so a link out of the root is refused with the same message as any other outside path; a junction is caught by canonicalising each folder and refusing one already walked or outside the root; and `batch_expand` is `read_only`, with a test that the filesystem is unchanged after it. What the audit found and fixed while writing the tests: a duplicate would have changed the *name* of an output (the second `a.pdf` would become `a (2).pdf`), which is precisely the duplicate destructive processing the record is about; and the plan's `approve` args had to carry broken paths as well as files, or a run approved from a plan would report fewer errors than the plan described. Not done, and said so in the record rather than implied: no watcher (a thread and a queue belong to the process that watches, and the app has neither), no resume of a batch interrupted by a crash, and no coordination between two jobs started at once.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so none of the Rust was compiled or run here: it was compiled and run by CI (see ci). The Python gates and the formatting check were run here. The two link tests run on Unix only, by construction (a Windows junction cannot be made in a test without administrator rights); the Windows behaviour they guard — a junction being walked twice or leaving the root — is covered by canonicalising every folder and refusing one already walked or outside the root, but no test exercises a real junction. Not claimed: watching a folder, resuming an interrupted batch, and coordinating two jobs that run at once.
- Ci: passed
- Notes: Bounded part of REC-B04 (folder watch and recursive batch workflows), whose done-when is that file loops, exclusions and duplicate events cannot cause duplicate destructive processing. The half that was missing was the folder: `action_run` and `ocr_recognize_files` took a list of files and nothing else, and nothing stopped the same file being listed twice — a destructive tool would process it twice and overwrite its own output. There is now crates/automation/src/folder.rs: `Wanted` (the arguments, read once), `Expanded` (the list, in the caller's order) and one `expand` that both batch writers, `batch_plan` and the new read-only `batch_expand` call, so the plan, the preview and the run cannot disagree about which files a job covers. Folders are walked in name order to a depth, `*`/`?` patterns exclude by name or by the path below the folder, dot-names are left out unless `include_hidden`, the output folder is left out, links to folders are never followed (a loop is impossible rather than merely unlikely), a folder already walked is not walked again (what a Windows junction would otherwise do), and a file is keyed by its resolved path so two spellings or two routes are one entry. What was left out and why is in the answer as `skipped`, on the plan as well as the run. The limits that bound it live in limits.rs with the others: MAX_DEPTH 32, MAX_FILES 10000 (a folder over it is refused, not truncated), MAX_EXCLUDES 100.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/batch_folder.rs::a_folder_is_walked_in_name_order_and_says_what_it_left_out walks a tree of three folders, asserts the exact file list, the folder count, and a reason for the excluded file and the hidden one, then takes the hidden one when asked.
- Local evidence: crates/automation/tests/batch_folder.rs::the_same_file_reached_twice_is_in_the_batch_once gives one file three times (folder, name, name with `..`) and gets one entry, in the folder's place, with the repeat reported.
- Local evidence: crates/automation/tests/batch_folder.rs::depth_stops_where_it_is_told_to holds depth 1 and 2 to the exact lists, and refuses depth 0.
- Local evidence: crates/automation/tests/batch_folder.rs::the_folder_a_run_writes_into_is_not_part_of_its_input shows an earlier output listed without a folder argument and left out with one.
- Local evidence: crates/automation/tests/batch_folder.rs::expanding_writes_nothing compares the whole tree before and after.
- Local evidence: crates/automation/tests/batch_folder.rs::a_plan_and_a_run_cover_the_same_files_and_approving_writes_exactly_them asserts the plan's targets, the approve block naming those files, the run covering them, and every planned output existing.
- Local evidence: crates/automation/tests/batch_folder.rs::a_run_processes_a_file_once_even_when_the_list_names_it_twice gets three files written from a list naming one of them three times.
- Local evidence: crates/automation/tests/batch_folder.rs::a_folder_with_more_files_than_the_batch_limit_is_refused_before_anything_is_written refuses the run and the plan and leaves the tree unchanged.
- Local evidence: crates/automation/tests/batch_folder.rs::a_file_that_is_not_there_is_still_a_per_file_error_in_order keeps a missing file where it was in the list.
- Local evidence: crates/automation/tests/batch_folder.rs::a_link_to_a_folder_cannot_make_a_loop and ::a_link_out_of_the_root_is_not_walked_or_listed cover the two ways a link could bite (Unix).
- Local evidence: crates/automation/src/folder.rs::tests checks the pattern matcher (* and ? spans) and the path spelling below a folder.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41225474134
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41225474282
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41225474176
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41225474137
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41225474159

### B031: A file that is not a document says so

- Status: **complete**; parent(s): REC-B02.
- Acceptance: A call that names a file which is not a document that can be read fails with the kind `malformed`, and nothing else does: a missing file, a document locked by a password, a document with no pages, one whose encryption this build cannot read, and a fault of the session itself stay `failed`, each with a message that says which it is. The same word reaches every surface — `ToolError::kind()`, the MCP server's `structuredContent.error.kind`, the exit code of a `pdfcraft-cli --script` step (4), and a batch plan's `targets[].problem` — so a plan, a script and an agent cannot disagree about one file.
- Audit: Started from the sentence REC-B02 left open and from the promise `docs/api-stability.md` already made — `malformed` for input that is not a document — then asked which of the two was wrong: the promise, or the code. The code was. Four decisions. First, the classification has to come from the engine, not from the message: matching prose would be a guess that breaks silently the next time a message improves, so the variants of `OpenError` were made to say whose problem a failure is, and `open_problem` only renames them. Second, `malformed` must accuse the file and nothing else, so every other reason had to be separated rather than lumped in: a locked document is the caller's to fix (they have the password), a document with no pages is a real document (this was an actual false accusation — `Invalid` said the file was not a readable PDF when it was a readable PDF with an empty page tree), an unsupported encryption is this build's limit, and a panic inside the open is our bug. That last one used to be reported as `not a readable PDF: reading it failed unexpectedly`, which blamed the file for a fault of ours; it is `Internal` now and reaches the caller as `failed`. Third, one word must reach every surface, or the interface is only as honest as its least updated corner: `kind()` (and so the MCP server, which passes it through), the command line's exit code for a `--script` step, and a plan's per-file facts, which now carry `problem` with the same word before the run, so a batch cannot promise a file it will then refuse. Fourth, the exit-code table was already documented: a script had to handle 4, but only some commands produced it. Fixing the tool boundary rather than documenting an exception keeps the table true. What the audit checked and found: `ToolError` is matched exhaustively in the command line, and one test listed every variant — both updated rather than left to a wildcard, so a new kind cannot slip past silently; `OpenError` gained two variants and its two other matchers (the command line's preview handler and the app's open) have catch-alls, so a locked or empty document reaches them as before; no tool other than `doc_open` opens a file it was given — the batch writers read bytes and hand them to the engine's action runner, which reports per file, and `doc_save` writes — so nothing else changed kind; and a document with no pages could only be reached through `inspect`, because `Session::open` calls it first, so the split is one place with one test. One thing the audit kept deliberately: a file that crashes the parser is still `malformed`, because bad input is the likeliest cause and the message already says the parser crashed; only a panic with no evidence about the file at all — the session's own guard — is `Internal`. Not claimed: the per-file errors of a completed batch are still prose in a result list (the call succeeds, some files are reported), a client that ignores unknown kinds must treat `malformed` as `failed` rather than break, and none of this changes what a message says for any file that opened successfully.
- Verification Limit: The kind is demonstrated on documents this repository's own fixtures can build (a text file and a renamed PNG, a zero-page PDF, a password-locked PDF) on Linux, Windows, Windows ARM64 and FreeBSD through CI. Not demonstrated: a file that damages the parser so badly it panics — that path reports `failed` as `Internal`, and no fixture here produces one deterministically; a document this build cannot decrypt, which needs a security handler the test corpus does not have; and a client that treats an unknown kind as `failed`. Whether an agent recovers better is a judgement about agents, not something these tests can show.
- Ci: passed
- Notes: Bounded part of REC-B02 (machine-readable failures), which B015 (stable exit codes) and B028 (a versioned tool table and a kind for every failure) started. The remainder the record itself named was this: the engine's failures were not typed, so a damaged document reached an agent as `failed` with prose, and the command line only decided `malformed` for the commands that open a file itself — a `--script` step that met one reported `failed` (1) and told the script to retry something that can never work. Now the engine says whose problem an open failure is (`pdfcraft_render::OpenError`): `Invalid` is the bytes, `NeedsPassword`/`WrongPassword` are the caller's, `Empty` is a real document with nothing in it (split out of `Invalid` by this component, because a valid file with no pages was being called unreadable), `Unsupported` is this build's limit, and `Internal` is ours — a panic inside the open is no longer reported as a damaged file. `ToolError::Malformed` carries the first of those; `open_problem` is the one place that naming happens, so `doc_open` and a batch plan's per-file facts cannot disagree. Still open in REC-B02: no per-call schema negotiation, and the interface does not read or show the version to the user. Also not typed here: the per-file errors of a batch that ran (`action_run`, `ocr_recognize_files`) are still messages in a result list rather than kinds, because the call as a whole succeeds with some files reported.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/automation.rs::a_file_that_is_not_a_document_is_malformed opens a text file and a PNG renamed to .pdf and gets `malformed` from each, with the file named in the message; a missing file and a document with an empty page tree in the same test stay `failed`, the second saying it has no pages; and the session still holds no documents afterwards, so neither attempt opened anything.
- Local evidence: crates/automation/tests/automation.rs::protecting_through_tools asserts that a locked document opens with `Failed` whose message says it is protected by a password: the caller can fix it by saying the password, so the file is not called damaged.
- Local evidence: crates/automation/tests/schema.rs::every_failure_kind_is_the_one_documented adds `malformed` to the documented vocabulary and checks no two kinds share a name.
- Local evidence: crates/automation/tests/batch_folder.rs::a_plan_says_which_file_it_could_not_read_and_why plans a batch holding a file that is not a PDF and one with no pages, and gets `problem: malformed` for the first (with no page count and a note that the run would fail) and `problem: empty` for the second, while a readable file carries no problem at all and the tree is unchanged afterwards.
- Local evidence: crates/engine/src/tests.rs::a_document_with_no_pages_is_empty_rather_than_damaged asserts a page tree with no pages is `Empty` and bytes that are not a PDF at all are `Invalid`, so the app and the tool boundary can tell them apart.
- Local evidence: apps/pdfcraft-cli/tests/exit_codes.rs::a_damaged_file_reaches_a_script_as_malformed runs `--error-format=json run --script` with one `doc_open` step on a damaged file: exit 4, one JSON line, kind `malformed`, and both the step and the file named.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41278617705
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41278617750
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41278617702
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41278617727
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41278617742

### B032: Every file the command line writes is written whole or not at all

- Status: **complete**; parent(s): REC-R05.
- Acceptance: Every file `pdfcraft-cli` produces — `edit`, `combine`, `extract`, `split`, `render`, `preview`, `command-batch` and the control-channel screenshot — is written the way the app saves a document: into a private staging file beside the target, flushed to the disk, closed, then renamed over it. A write that fails or is interrupted leaves the file that was already there untouched rather than truncated, leaves no staging file behind, and reports the target's path. A target that is a folder is refused before a byte is written.
- Audit: Started from the sentence REC-R05 left open — `pdfcraft-cli edit --out` writes with `std::fs::write` and checks nothing — and asked what the failure actually costs. Plain `std::fs::write` opens the target with truncation and only then writes, so a full volume, a quota, a denied permission or a killed process leaves the document that was there empty or half-written, and the command line is the tool nobody is watching. The app has been protected against that since B001–B005; the CLI had eight write sites, not one. Four decisions. First, the fix goes in `pdfcraft-platform`, where the staging primitives already are, not in the CLI: a third copy of write-flush-close-rename in `main.rs` would be the copy that goes stale. `replace_file` is the whole sequence for a caller with nothing to prove about the individual steps, and the module's documentation now says plainly which callers use it and why the other two keep their own sequencing. Second, the existing writers were not rebuilt on top of it: the desktop and automation versions have injected write/flush/rename seams that their deterministic fault tests drive (B002, B004, B005), and routing them through one function would either lose those seams or need them threaded through the platform crate. Trading proven fault coverage for tidiness is not a trade this component is allowed to make, and the honest note is in the module docs instead. Third, every output, not only `edit`: leaving `combine`, `extract`, `split`, `render`, `preview`, the batch report and the control-channel screenshot on `std::fs::write` would have made the promise true of one command and false of seven, which is worse than not promising it. Fourth, no silent behaviour changes were smuggled in with it: the folder is not created (a missing `--out` folder failed before and still fails; `split` creates its own `--out-dir` explicitly, as it did), and the target's path is still the prefix of the error message. What the audit found and decided: a target that is a folder is refused up front by `replace_file` (with `IsADirectory`) instead of failing at the rename, because staging beside a folder path is not a thing anyone meant to ask for; the file handle is dropped before the rename, which Windows requires; a failed write or a failed rename removes the staging file, so a private full copy of a document is never left in the user's folder; and the mode consequence was written down rather than glossed over — on Unix the staging file is created `0o600` and keeps that mode through the rename, so a file the CLI writes is private to its owner, and replacing a read-only file now succeeds where truncating it used to fail, because replacing needs only the folder's permission. Both are the app's existing save semantics, applied consistently, and both are in the verification limits. Clippy and formatting were run here; the tests could not be, because this checkout has no buildable toolchain (see verification limit).
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so the Rust was compiled and run by CI, not here: the Python gates and the formatting check are the local evidence. The failure test drives a real denied write (a read-only folder), not a full volume, a killed process or a power cut; `std::fs::write` would have failed the same assertion by truncating the target first, but that was not run against the old code in this checkout. Windows cannot make a folder unwritable in the way that test needs without an ACL dance, so the denied-write case is Unix-only there; the replacement test runs everywhere. Not claimed: fsync semantics on network filesystems beyond what `sync_staged` already does for the app (macOS plain-`fsync` fallback included), atomicity across two files at once, a durable-folder sync after the rename (the rename itself is not flushed to the folder), an overwrite prompt (the CLI replaces what it is told to replace), and the rest of REC-R05.
- Ci: passed
- Notes: The remainder REC-R05 named for the command line: `pdfcraft-cli edit --out` wrote with `std::fs::write`, which truncates the file it is replacing before the new bytes are on disk, and the same call sat in seven other places. The app's save was hardened against exactly this in B001–B005; the command line, which is the surface a script runs unattended, was not. `pdfcraft_platform::staging::replace_file` now does the whole sequence from the shared primitives (`create_staging` with an unpredictable 64-bit name and `0o600` on Unix, `sync_staged`), and every output in the CLI goes through one helper, `save_output`. The desktop save and the automation tools keep their own write/flush/rename sequencing rather than moving onto it: their tests inject a failure at each step in turn and need those seams, and rewriting them would trade proven fault coverage for tidiness. Still open in REC-R05: the web build has no local path to watch, and the identity-based rename notice needs Unix metadata.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/platform/src/staging.rs::replace_file_writes_replaces_and_leaves_no_staging_file writes a new file, replaces it with longer bytes, and then asserts the folder holds only the target — a staging file left behind is a full copy of a document under a name the user did not choose.
- Local evidence: crates/platform/src/staging.rs::replace_file_refuses_a_folder_and_writes_nothing_beside_it asserts the error is `IsADirectory`, that the folder is still a folder and that no staging name was created beside it.
- Local evidence: apps/pdfcraft-cli/tests/output.rs::an_overwritten_output_is_the_new_file_and_nothing_else_is_left puts a 4 KiB file at the output name, runs `edit --out` over it, and asserts the result is a complete PDF that ends in `%%EOF`, that the old bytes are gone, and that the folder holds exactly the input and the output.
- Local evidence: apps/pdfcraft-cli/tests/output.rs::a_write_that_cannot_happen_leaves_the_file_that_was_there makes the folder read-only (Unix, skipped when running as root, with a probe rather than an assumption), runs `edit --out`, and asserts the command failed, named the file, left the previous bytes exactly as they were, and left no staging file.
- Local evidence: grep: `std::fs::write` appears in apps/pdfcraft-cli/src/main.rs only in the doc comment of the helper that replaced it — all eight call sites now go through `save_output`.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41291409980
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41291410026
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41291410037
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41291410038
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41291409981

### B033: An approval names the batch it approves

- Status: **complete**; parent(s): REC-B03.
- Acceptance: A plan carries an approval token, and the two destructive batch writers accept it back: given the token, a run works out the batch it would carry out before it creates the folder or reads a file, and refuses (`refused`, nothing written, not even the output folder) unless that batch is the one the token names — same writer, same folder, same files, same settings, and no output that has appeared since the plan called its name free. A token names one batch only: another folder, another action's steps, another list, another resolution or language, and the other writer are all refused. The call the plan hands back names the files it planned, so a file that appears in a walked folder afterwards is not in the approved batch, and a call that names the folder again is refused as the grown batch it is. A call without a token behaves exactly as it did, and says so (`approved: false`). A token that is not one is a usage error.
- Audit: Started from the gap REC-B03 named — the plan is inspected, but approving it does not bind the run — and asked what an approval can honestly mean for a tool that writes files, given that a person cannot be in the loop in this crate. Four decisions. First, the thing to bind is the batch, not the permission: the session's profile already answers "may this tool run at all", so repeating that here would add a weaker copy of an existing check. What was missing was "is this the batch that was looked at", which is a claim about drift, and it is the only one the code can make. Second, the digest has to be of what the run would do, not of the arguments the caller typed: `paths` can name a folder, so the same arguments a minute later mean different files. That is why the token covers the expanded list with its destinations, and why the writers compute that list before touching anything — computing it after the first write would make the check describe a batch that had already half happened. Third, one place computes the list for all four users (the plan, both writers, the token): `approval::planned`. The audit found while doing this that the plan and the action writer were already using two different notions of the names a batch takes — the plan passed the names it had promised, the writer passed nothing and relied on the file existing a moment later — which happened to agree for every case the tests cover and would not have survived a folder where the first output is deleted mid-run. The writer now writes the plan's list, so the approval covers exactly the files the answer reports. Fourth, the token is optional and its absence is visible: making it required would break every existing script for a guarantee that a caller can already choose to have, and a caller that gets `approved: false` back knows exactly which mode it is in. What the audit checked: the settings that can change a file's contents are in the digest (action steps, resolution, language, skip_text_pages) and equal by value rather than by spelling, so `300` and `300.0` agree; a folder is bound by its resolved path, so `out` and `./out` are one approval while `out2` is not; an empty or odd-length token is a usage error rather than a mysterious refusal; the OCR check runs before the models are looked for, so the promise holds on a machine without them (and can be tested there); a refused run leaves no output folder behind, which the old code could not promise because it created the folder before the loop; and no token value is ever echoed back in an error message. A second audit, after CI refused two of the eight tests, found both were the tests' fault, and one was a real design question: the drift test offered the token with paths naming the folder and expected a refusal once the folder had grown, but the call a plan hands back names the three files, so that call could not grow — the test was asserting the opposite of what the plan's own arguments do. Both shapes are now tested (the folder-named call is refused, the plan's call is exact); the other failure was a step id (set_author) that does not exist, so that case answered usage instead of refused; and the README and the module docs now say which shape is which. Not claimed: that a person approved anything, that the token cannot be computed by a caller who has the crate, that a plan shown to a human is read or understood by one, that the interface shows a plan at all, and anything about time — an approval does not expire; it stops matching when the batch changes.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so the Rust was compiled and run by CI, not here: the Python gates and the formatting check are the local evidence. The digest is demonstrated on synthetic one- and two-page PDFs, and on the OCR path only as far as the refusal (the models are not installed here or on a CI runner, so an accepted OCR run is not exercised). The tests do not cover two writers running at once, a folder changed by another program between the digest and the write (the window is the length of the batch, and nothing locks the folder), a clock, or a token created by a different version of this crate — the digest includes nothing about the version, so a token from an older build matches if the batch is the same, which is intended but untested.
- Ci: passed
- Notes: The half of REC-B03 the record itself named after B025: the plan could be read, but the approval was a promise about the moment the plan was made, and a run started a minute later would carry out whatever it found — a file added to a walked folder, the wrong folder argument, another action's steps — while still being described, to anyone reading the plan, as the thing that was approved. Now a plan carries `approval.token`, a SHA-256 digest of what the batch *is* (writer, folder path, the settings that change the output, and every input with the file its result would go to), and `action_run` and `ocr_recognize_files` take it back as `approve_token`. The writers compute the whole target list before creating the folder (crates/automation/src/approval.rs::planned — the same function the plan uses, so the two cannot drift) and compare digests; a mismatch is refused with the number of files this call would write, so the caller can compare it with the plan in hand and plan again. One thing the approval has to say plainly, because it decides what /the same batch/ means: the token covers the expanded list, and the call `batch_plan` hands back names that list's files rather than the folder it walked. So handing the plan's own call back is exact — a file that arrives in the folder afterwards is simply not in the approved batch — while a call that names the folder again asks for the batch as it is now, and a folder that grew is refused with the count of what it would now write. Both halves are tested. The token is deliberately described as what it is: not a secret, not signed, not a permission — it cannot get a call past the session's profile or `--approve` list, and its only job is the drift question. Still missing in REC-B03, and said so in the record, the README and docs/api-stability.md: showing the plan in the interface and asking a person. The token is what such a prompt would hand to the run; the prompt is not built.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/automation/tests/approval.rs::the_run_a_plan_approves_is_the_batch_it_describes checks the token's shape (64 lowercase hex characters), runs the plan's own approve call with it, gets `approved: true`, and gets exactly the planned output files on disk in the planned order.
- Local evidence: crates/automation/tests/approval.rs::a_call_without_a_token_is_the_call_it_always_was runs the same batch with no token, gets `approved: false` and the same three files.
- Local evidence: crates/automation/tests/approval.rs::a_token_names_one_batch_and_nothing_else offers one plan's token to another folder, another action's steps, another paths list and the other writer, and gets `refused` each time with a message that says what to do next; the whole tree is unchanged afterwards, and the second folder was never created.
- Local evidence: crates/automation/tests/approval.rs::a_batch_that_grew_after_it_was_approved_is_not_the_one_that_runs adds a file to the walked folder and checks both shapes: a call that names the folder again is refused with four file(s) and writes nothing, while the plan's own call (which names the three files) is accepted and writes exactly those three, so the fourth is never approved; a fresh plan covers four files with a different token and writes the file that was added.
- Local evidence: crates/automation/tests/approval.rs::an_output_that_appeared_after_the_plan_makes_the_approval_stale plants a file at the planned destination and asserts the run refuses and leaves that file untouched.
- Local evidence: crates/automation/tests/approval.rs::a_token_travels_between_spellings_but_not_between_batches approves `out` and runs with `./out`, which is accepted.
- Local evidence: crates/automation/tests/approval.rs::a_token_that_is_not_one_is_a_usage_error checks empty, three-character, uppercase, 63-character and 65-character tokens: each is `usage` and names approve_token, and nothing is created.
- Local evidence: crates/automation/tests/approval.rs::a_text_recognition_batch_is_approved_the_same_way plans an OCR batch and gets a refusal for another resolution, before the models are looked for and with nothing created.
- Local evidence: python3 docs/implementation/build_backlog.py --check passes, and python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41313511683
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41313511649
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41313511788
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41313511631
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41313511608

### B034: A job whose worker dies ends instead of spinning for ever

- Status: **complete**; parent(s): REC-R06.
- Acceptance: A background job whose worker ends without reporting — it panicked, or no thread could be made at all — ends in the interface: its card leaves the job centre, the flag that refuses a second run of that kind is cleared, the reader is told the job stopped without finishing, and the document is left exactly as it was. A job that is merely slow is not touched: no deadline ends it. The same answer holds for all five kinds of background work (optimizing, recognizing text in one document, recognizing text in a batch, running an action over files and exporting), and a worker that cannot be started says so in the same frame rather than waiting for a report that will never come.
- Audit: Started from the gap REC-R06 named — recoverable per-document operation failures — and asked what happens to a *job* when the code carrying it out fails, as opposed to what happens to a document when an edit fails. The document side is already sound and was re-checked rather than assumed: `Session::apply` clones the editor state, runs the edit on the clone, wraps it in `guard`, and commits only on success, so a refused or panicking edit leaves the document, its dirty flag, its undo stack and its generation untouched — and a new engine test now says so in the terms the recommendation uses, with a second document open beside the failing one and a batch that fails on its second half (one good edit, then a refusal) to prove the good half does not land either. The job side was not sound. Five findings. (1) The interface had no way to tell a worker that had not finished from one that would never report, so a panic in a worker left `optimize_run`, `ocr_run`, `ocr_batch`, `action_run` or `export_status` set for the life of the session, and each of those is also the flag that refuses a second run of the same kind. (2) The first thing a reader would try — start it again — was refused with a message that was true and useless (already running) about a job that no longer existed. (3) Two of the five spawns were `.ok()`, so a thread that could not be created vanished without a word. (4) One poll returned silently when the progress mutex was poisoned, which is exactly the state a panicking worker leaves behind, so the one path that could have noticed the death was the one that said nothing. (5) The patterns were five separate copies, which is how they had drifted. Decisions. The signal is a lifetime handle, not a deadline: a worker that is slow is not a worker that is gone, and any timeout short enough to notice a panic quickly would be short enough to end real work on a large document, so the flag means only what is true — that the worker that was going to report has ended. The poll needs both halves (gone *and* no report) because a worker that ends properly writes its report before its handle drops, and a report without a death is an ordinary success; testing either alone would either retire live jobs or miss dead ones. The retirement path is the same code the failure paths already use — remove the card, clear the state, notify — so there is one way for a job to end, not two. The spawn failures reuse the same report the worker would have written, so the reader sees one sentence shape whatever went wrong, and the two new strings are in all sixteen catalogs. Nothing is retried on the reader's behalf: a panicking page is a genuine failure, and pretending to retry it would hide it. Re-audit: the inline path (tests and the web build, which run the work synchronously on the UI thread) ends the job in the same call, and the handle is already gone by then, so the dead-worker branch is guarded by the report being absent as well — otherwise every inline job would be declared dead in the frame that started it; that ordering is what the unit tests pin. A cancelled job still reports, so cancel is not mistaken for death. The optimize poll checks the handle before it asks the card to draw, so no stage sentence is written for a job that is already over. And the export path lost its duplicated body in the process: the folder-picking closure and the inline path now call one `begin_export`, so the card, the state and the worker's lifetime cannot disagree about which export is running. Not claimed: that a panic is prevented (the crash still happens and is still worth fixing), that a hung worker that never returns is noticed (a live thread that blocks for ever is not a dead one, and nothing here kills it), that the document-level effects of a panic inside the engine were re-proven beyond the existing guard and worker replacement, or anything about a diagnostics bundle, which stays open in REC-R06.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so the Rust was compiled and run by CI, not here: the Python gates and the formatting check are the local evidence. The tests drive the poll with a hand-held worker handle rather than by making a real worker panic, because the panic itself is not something a test can arrange without a test-only hook in production code; what is tested is the state the panic leaves (a worker gone, no report written) and the decision made from it. The worker-death path in a real panic is therefore exercised only in as much as the panic path is the same drop. Nothing here is claimed about a thread that blocks for ever without returning, about a worker that panics inside the engine while holding a document lock (the guard covers the edit, not the thread), or about a machine where threads cannot be created at all (that branch writes its message and is compiled, but is not reached by a test).
- Ci: passed
- Notes: The next part of REC-R06 after B022. B022 made one bad page recoverable; it did not make one bad *job* recoverable. A worker reports by writing its outcome where the poll reads it, and a poll cannot tell not there yet from never coming. If the worker panicked — a renderer refusal that unwinds on one awkward page is the realistic case — or if the thread could not be created, nothing was written, and every poll kept waiting: the card spun for ever, and worse, the flag that refuses a second run of that kind stayed set, so the session answered Optimization is already running, An action is already running or Text recognition is already running for every later attempt, on documents that were fine. The document itself was never damaged (the engine only commits edits that succeed), but the feature was gone until the application restarted. The fix is a lifetime handle (crates/ui-egui/src/jobs.rs): `Alive` is a shared flag, `Worker` is the worker's end of it, and dropping the `Worker` clears the flag — a return and an unwind both drop it, which is exactly the property a deadline cannot have. Each of the five workers now holds one for the length of its work, and each poll asks two things before waiting again: is the worker gone, and did it leave a report behind. Only when both say no — gone, and nothing written — does the job end, so a slow render of one huge page is untouched. A thread that cannot be started now writes the failure into the report instead of being dropped on the floor by `.ok()`, and the one poll that returned silently on a poisoned lock (the worker panicked while holding it) now ends the job and says so. The message is one shared string in every catalog — The job stopped without finishing — because the card already names which job it was.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/ui-egui/src/jobs.rs::a_worker_is_running_until_its_own_handle_is_dropped: the flag says running while a handle exists, is cleared when it drops, and a fresh Alive is a fresh worker.
- Local evidence: crates/ui-egui/src/jobs.rs::a_worker_that_unwinds_has_ended_too: the handle is dropped by an unwind as well as by a return, which is the property a deadline cannot have.
- Local evidence: crates/ui-egui/src/export_ui.rs::an_export_whose_worker_ended_without_reporting_ends_here: a live worker is left alone; once it is gone with no report the card retires, the job row leaves the centre and the reader is told; a worker that ended *with* a report is the ordinary path.
- Local evidence: crates/ui-egui/src/actions_ui.rs::an_action_whose_worker_ended_without_reporting_ends_here and ::an_action_that_reports_is_shown_as_it_always_was.
- Local evidence: crates/ui-egui/src/ocr_ui.rs::a_batch_whose_worker_ended_without_reporting_ends_here and ::recognition_of_one_document_whose_worker_ended_without_a_result_ends_here.
- Local evidence: crates/ui-egui/src/optimize_ui.rs::an_optimization_whose_worker_ended_without_a_result_ends_here.
- Local evidence: crates/engine/src/tests.rs::a_refused_batch_leaves_this_document_and_the_one_beside_it_alone: the good half of a failing batch does not land, the other tab keeps its own dirty state and history, and both stay usable afterwards.
- Local evidence: python3 docs/implementation/build_backlog.py --check, python3 -m unittest discover -s docs/implementation -p 'test_*.py', check_disclosure.py --check and check_egress.py --check pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41398074927
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41398074695
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41398074746
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41398074732
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41398074715

### B035: A batch of files is shown before it runs, and asked about again if it changed

- Status: **complete**; parent(s): REC-B03.
- Acceptance: Both of the interface's batch writers — Action Wizard and Recognize Text in Files — work out what they would write when the results folder is chosen, before anything is written or read, and ask: how many files, into which folder, and which of them would replace a file that is already there. Nothing runs until the question is answered, a cancelled question writes nothing and leaves the next run free, and the answer is checked: the plan is worked out again at the moment it is accepted, so a batch that changed under the question (a file appeared at a name the plan called free, or one it said would be replaced is gone) is not the batch that runs — it is shown again instead. The file written is the file that was shown, because the writer takes its destination from the approved plan rather than working one out again.
- Audit: Started from the sentence REC-B03 has carried since B025 — the plan can be read, but nobody is asked — and asked what asking would have to mean for these two writers. Five things came out. (1) There was no plan in the app at all: both writers chose their output names while writing, one file at a time. (2) The action writer's naming (`write_result`) and the OCR writer's (`dir.join(name)`) were not the same rule — the first steps past a taken name and never replaces, the second writes the input's own name and replaces — and neither was shared with the planner B025 added, so the app could not have shown a truthful plan without a third copy of both rules. (3) Every dialog in this app is one modal whose closing is decided after its body draws, and the Action Wizard closes itself as it starts a run — so a question opened from inside the wizard would have been closed again in the same frame by the code that closes the wizard. (4) A stale batch was not a thing anyone could notice: the writers computed each name as they reached it. (5) The web build has no folder — each result is a download — so what it would replace has no answer there. Decisions. One planner (`batch_plan::plan`) owns the two naming rules and is used by the plan, by the dialog and by both writers, which now write the plan's destinations: plan and run cannot disagree, and the rule lives in one place instead of two. The plan is data (input, output, replaces) so the staleness check is an equality test on the whole batch, worked out again when the answer is given — the token's rule from B033, with a person instead of a digest. A stale answer runs nothing and re-shows the plan as it is now, so the reader sees what changed rather than being told that something did. A dismissed question drops its batch: the app's dialog closing code clears it, and a batch that could be approved after its dialog went away is exactly the kind of ghost this component is meant to end. The frame problem is fixed at the one place that can know: a dialog a surface opens during a frame survives the dialog that closed in it, which is a general rule stated once rather than a special case for the wizard. The web build plans nothing and keeps downloading, because a download replaces nothing. What the audit checked on the way: the plan writes nothing (it only stats names), it reduces a path to its file name so a crafted name cannot write outside the folder, a name that is empty or has no extension still gets a destination, the two writers still report the same progress and summary they did, and every new string is in all fourteen catalogs with the asset hashes re-recorded. Not claimed: that a person reads or understands the list, that a file cannot be created between the answer and the write (the window is one item, as in B033), or anything about a batch started by an agent or the command line, which has no prompt and is meant not to.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so the Rust was compiled and run by CI, not here: the Python gates and the formatting check are the local evidence. The acceptance is a person's decision, and no test has a person in it: the tests click Run and Cancel, and what they check is that nothing happens before the click and that the batch that runs is the batch shown — not that the text is read, understood or adequate. The staleness window is the same one B033 records: a file created between the answer and the writer reaching that item is still written over, because nothing locks the folder. The plan's list shows the first six names and a count for the rest, so a very large batch is approved from a summary rather than read line by line. The web build is unchanged (a download replaces nothing, so there is nothing to ask) and is not covered by the new tests. A batch started by an agent or the command line has the token from B033 instead of this prompt, and the two are not the same code: `crates/ui-egui` does not depend on `crates/automation`, so the rules agree by construction within each surface but are not proven equal to each other by a test.
- Ci: passed
- Notes: The remainder REC-B03 has been waiting for since B025 and named again by B033. B025 could plan a batch for an agent and B033 made an approval mean something (a token naming the batch, refused if the run would carry out another), but in the app itself both batch writers still began the instant the folder was chosen: the first time a reader learned which files would be written — and that a searchable copy would replace the one already in the folder — was after it had happened, and the only undo was to notice and restore. This adds the person: a plan shown, a question asked, and the same staleness check the token gives an agent. The writers now take their destinations from the approved plan, so a plan and a run cannot name different files — the wiring that made that possible also removed a second copy of the action writer's naming rule (`write_result`, which stepped past a taken name) in favour of the plan's. Still open in REC-B03 after this: nothing — the recommendation's two halves are the plan (B025), the token (B033) and the prompt (B035). What is not claimed is in the verification limit: a person reading the list, a folder changed between the answer and the write, and the same prompt for a batch started from the command line or an agent, which has the token instead.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/ui-egui/src/batch_plan.rs::an_action_run_steps_past_a_name_that_is_taken_and_never_replaces_one: `report.pdf` on disk and twice in the batch gives `report (2).pdf` and `report (3).pdf`, a free name is used as it is, nothing is replaced, and the file on disk is untouched.
- Local evidence: crates/ui-egui/src/batch_plan.rs::a_recognition_run_names_the_file_already_there_as_replaced: the copy that already exists is the only one marked replaced, and recognition keeps the input's own name.
- Local evidence: crates/ui-egui/src/batch_plan.rs::a_name_with_no_extension_or_no_file_name_still_gets_somewhere_to_go: `notes` becomes `notes (2)`, an empty name becomes `document.pdf`, and `../escape.pdf` lands inside the folder.
- Local evidence: crates/ui-egui/tests/batch_approval.rs::the_batch_is_shown_and_writes_nothing_until_it_is_approved: the question names the action and the count, the folder is still empty while it is on screen, and the approved run writes the one file that was shown.
- Local evidence: crates/ui-egui/tests/batch_approval.rs::a_question_that_is_cancelled_writes_nothing_and_leaves_the_slot_free: cancelling closes the dialog, writes nothing, and a second run can be planned and approved afterwards.
- Local evidence: crates/ui-egui/tests/batch_approval.rs::a_folder_that_changed_under_the_question_is_not_the_batch_that_runs: a file planted at the planned name makes the answer refuse with the reason, leaves the planted file untouched, keeps the question up with the batch as it now is (`a (2).pdf`), and the second answer writes that one.
- Local evidence: crates/ui-egui/tests/batch_approval.rs::a_recognition_batch_names_the_file_it_would_replace_before_it_does: the plan of a recognition batch reports the copy already in the folder as replaced, and wrote nothing (no OCR models needed).
- Local evidence: crates/ui-egui/tests/actions.rs::run_and_create_actions, ::desktop_actions_preserve_duplicate_names_and_results_from_earlier_runs and the OCR batch test now answer the question before their runs, so the existing end-to-end coverage goes through the prompt.
- Local evidence: python3 docs/implementation/build_backlog.py --check, python3 -m unittest discover -s docs/implementation -p 'test_*.py', check_disclosure.py --check and check_egress.py --check pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41422693964
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41422693848
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41422693812
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41422693867
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41422693886

### B036: Word, HTML and RTF exports leave the interface thread, and can be stopped between pages

- Status: **complete**; parent(s): REC-R04.
- Acceptance: Exporting a document to Word, HTML or RTF no longer blocks the interface: the pages are read on a worker, the job centre shows the export with the page it is on, and the file is written once, atomically, when the last page is read. Stopping it before then writes no file at all and says so; a worker that ends without reporting ends its job rather than leaving a card spinning; and the document's own conversion is unchanged — the bytes a job writes are the bytes the document writes.
- Audit: Started from the sentence REC-R04 has carried since B024 — the conversions still run synchronously — and asked what it would take to make one of them a job like the other five. Three things came out, and each changed the design. (1) The conversion could not simply be moved: reading a page's blocks and images needs the document, which lives in the session on the interface thread, so a worker has nothing to read. The answer is the pattern the optimizer already uses — hand out an owned job — but here it must also hand out the *page geometry*, because the export's page sizes come from the document's info, not from the content. (2) There are now two page readers unless the old one is rebuilt on the new one, so `Document::export_pages` is a wrapper over it: the file a document exports and the file a job exports are built by one function, and a test compares them byte for byte. (3) A stop mid-file is only honest because the file is written at the end: the worker keeps its bytes in memory and the writer replaces the target atomically once, so a stop means no file, never 'half a file'. Decisions. The save location is asked for first and the conversion second, which is the opposite order to before, because a document that is going to take a while should not be converted before anybody has said where it goes. The job uses the kind the export already had (`jobs::Kind::Export`), so the centre, the control channel and the keyboard stop all treat it like the other exports, and its label is the format it writes. A worker that panics is caught by the engine's guard, so it reports rather than dies silently, and a worker that ends without reporting at all ends its job here (the `jobs::Alive` rule from REC-R06). What the audit checked on the way: the wasm build keeps its old path (it computes and downloads, with no file to replace and no job to watch), an export already running refuses a second one with a sentence instead of starting, a stop that arrives after the last page is not a failure, a document with no readable content still writes its (empty) file, and the four new strings are in all fourteen catalogs with the asset hashes re-recorded.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable from it), so the Rust was compiled and run by CI, not here: the Python gates and the formatting check are the local evidence. A stop is cooperative and is answered between pages, so a single page that takes a long time still finishes — and the conversion of the pages already read (the Word, HTML or RTF string building) is not interrupted either, because it happens after the last page in one call. The file is held in memory until the end, which doubles the peak memory of an export on a very large document. Print jobs are not covered: they still run on their own thread with no row in the centre and no single stop, and REC-R04 stays open for them. The wasm build is unchanged and the new job code is not compiled for it.
- Ci: passed
- Notes: The second half of REC-R04's remaining scope, and the one B024 named and left — R04 remains open for print jobs and for the Word/HTML/RTF conversions, which still run synchronously. The export path built the whole file on the interface thread before it even asked where to save: on a long document the window froze, the job centre knew nothing about it, and there was no way to stop it. What made this more than moving a call is that the expensive part — reading the text blocks and images of every page — needs the document, which belongs to the session on the interface thread, so a worker could not touch it. The engine now hands the work out (`Session::office_job` takes the content handle, the page sizes and the title; `OfficeJob::run(keep_going)` reads the pages and builds the file), the page reader is the same function `export_pages` uses, so a job and a document cannot disagree about what a page contains. On the interface side the file is written only at the end, which is what makes a stop simple and safe: nothing is half-written, so a stop means no file rather than a truncated one. Print jobs are what REC-R04 still waits for.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/engine/src/tests.rs::an_office_export_asks_between_pages_and_writes_nothing_when_stopped: a four-page document exports from the job to exactly what the document itself exports, the callback is asked before every page with its index and the count, and returning false before page three stops with no file.
- Local evidence: crates/ui-egui/src/export_ui.rs::a_word_export_runs_as_a_job_and_writes_one_file: an inline Word export finishes in the call, leaves no row behind, writes a file that starts with `PK` (a Word package) and says where it went.
- Local evidence: crates/ui-egui/src/export_ui.rs::a_stopped_export_writes_nothing_and_says_so: a worker that reported a stop leaves no file, says `Export cancelled`, and retires its row.
- Local evidence: crates/ui-egui/src/export_ui.rs::an_office_export_whose_worker_died_writes_nothing_and_retires: while the worker runs the card stays and its stage reads `Exporting… page 1 of 3`; when the worker ends without reporting, the run ends with the shared sentence instead of spinning.
- Local evidence: crates/ui-egui/tests/compare.rs::export_to_word_html_and_rtf still proves the three formats end to end, now through the job (inline).
- Local evidence: python3 docs/implementation/build_backlog.py --check, python3 -m unittest discover -s docs/implementation -p 'test_*.py', check_disclosure.py --check and check_egress.py --check pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41443271006
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41443270838
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41443271147
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41443270839
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41443270867

### B037: Print jobs are jobs in the centre, with a stop that is honest about the spooler

- Status: **complete**; parent(s): REC-R04.
- Acceptance: Printing a document is a job like any other: while the sheets the spooler needs are rendered, the row in the centre names the sheet it is on and how far it has got, and one stop stops that job and no other. A stop answered before the spooler takes the job sends nothing at all, so there is no print job in the printer's queue to cancel; once the spooler has the job the row stays and says it is sending, and its Cancel is withdrawn rather than offered for a stop that cannot happen. The spooler's answer, a stop and a failure each end the row with the words the notices already used, and a worker that dies without reporting ends its row instead of leaving it spinning.
- Audit: Started from the sentence REC-R04 has carried since B024 — print jobs still run on their own thread with no row in the centre and no single stop — and asked what 'a stop' can honestly mean for printing, where a spooler is involved. Four decisions came out of it. (1) A print has a point of no return. Rendering the sheets is ours and can be stopped between sheets; handing the job to the spooler is not, because lp and the Windows print queue belong to the system. The component therefore splits the promise: before the hand-over a stop is real and leaves nothing behind (no file, no queue entry), after it the row keeps the job but withdraws the stop instead of offering one that would be ignored. That is what the new Jobs::hand_over records, and the card and the control channel both read it, so a person and a script see the same fact. (2) The rendering needed a boundary to stop at. render_imposed_sheets rendered every sheet in one call, so the only options were 'wait' or 'nothing'; it now has a sibling, render_imposed_sheets_with, that asks before each sheet, and the original is that call with an answer that never refuses — one implementation, so the sheets cannot differ between the two. An engine test proves the ask is called before every sheet with the right numbers, that a refusal renders nothing further, and that the sheets it does produce are the same bytes either way. (3) The status a worker writes and the row the centre draws had to be two different things, because they change at different moments: the card must show the sheet being rendered (which the worker knows) and the hand-over (which happens on the worker but changes what the card offers). The status carries rendered, total and handed_over, and the poll turns those into the row's stage, fraction and stoppability each frame. (4) What counted as evidence. There is no printer in CI, so nothing here sends a job to a spooler; what is tested is the seam and the truth of the row — the ask that refuses the first sheet and the one that refuses the third, a pre-cancelled token that reaches the hand-over and returns stopped, the row's three states (rendering, sending with no Cancel, done), a stop that ends with 'nothing was sent', a failure that ends with the spooler's own words, and a worker that died leaving no row behind. Things the audit checked on the way: the wasm build keeps its in-place path and the new desktop pieces are compiled out of it; the old channel-per-job plumbing (which could only report, never stop) is gone rather than left beside the new one; a print job's label is the printer it goes to, so two prints are told apart; and the four new strings are in all sixteen catalogs with the hashes re-recorded, checked against every entry before writing this time.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust outside the job-centre module is compiled and run by CI, not here. No test sends a job to a real spooler: there is no printer in CI, and printing to one is what the untested line is. What is claimed is narrower than 'printing can be stopped': the rendering of the sheets can be stopped between sheets and before the hand-over, which leaves nothing behind, while a job the spooler has taken cannot be recalled from this app at all — the row says so and offers no stop. Windows is where the slow rendering happens and where the job therefore most needs the stop; on CUPS the PDF goes to lp almost at once, so the row is usually brief. Jobs are still not queued (each kind runs one at a time, and print jobs run alongside each other but in no order), which is the one thing REC-R04 still asks for. The wasm build keeps its old path and none of the new desktop code is compiled for it.
- Ci: passed
- Notes: The last part of REC-R04's own scope (REC-R04 still carries the queue). Printing already left the interface thread — on Windows every sheet is rendered at the printer's resolution before the spooler gets it — but it reported through the notice bar, so a progress sentence was replaced by any other notice, and nothing could be stopped at all. Now the print is a job in the centre: the rendering asks between sheets (a new engine hook, render_imposed_sheets_with, which the old render_imposed_sheets is expressed in terms of), the row says which sheet is being rendered, and one stop stops it. What made this different from the other five kinds is that a print has a point of no return: once the spooler has the job this app cannot recall it, and the system queue is not ours to empty. The job centre grew the honest answer to that (Jobs::hand_over): from that moment the row keeps its job and its stage but offers no Cancel, cancel refuses rather than recording a stop nobody will answer, and a stop that arrived a moment too late is cleared instead of showing Cancelling… for ever. The control channel reports the same fact as stoppable, and ui.jobs says a handed-over job can no longer be stopped rather than that it is not running. Four new strings (the job's name, the preparing stage, the sheet stage and the stop's sentence) are in all sixteen catalogs and the asset hashes re-recorded. Print jobs now run with their own thread each, so two prints can be in flight at once; the browser keeps its old path, which computes in place and downloads.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: The job-centre module compiles and its tests run on their own (rustc --test on crates/ui-egui/src/jobs.rs, the only dependency being std): 10 passed, including the new a_handed_over_job_refuses_the_stop_and_keeps_no_stopping_state.
- Local evidence: crates/engine/src/tests.rs::print_sheets_can_be_stopped_between_sheets: a stop before the first sheet is asked once and renders nothing, a stop before the third is asked with two sheets done and refuses the third (which is not rendered), and never refusing gives the same sheets as render_imposed_sheets byte for byte.
- Local evidence: crates/ui-egui/src/print_ui.rs::a_print_stopped_while_rendering_sends_nothing and a_print_stopped_before_the_hand_over_sends_nothing: a stop before anything is sent answers stopped, leaves handed_over false (the spooler is never called) and the ask refused the first sheet.
- Local evidence: crates/ui-egui/src/print_ui.rs::a_print_job_reports_its_sheets_and_loses_its_stop_at_the_spooler: the row reads Preparing the print job, then Rendering sheet 2 of 4 at 25%, then Sending to Front Desk… with no stop, and the spooler's answer ends the row and is shown.
- Local evidence: crates/ui-egui/src/print_ui.rs::a_stopped_print_says_nothing_was_sent, a_failed_print_says_why_and_ends_its_row and a_print_whose_worker_died_ends_its_row: each ends the row and says what happened.
- Local evidence: python3 docs/implementation/build_backlog.py --check, python3 -m unittest discover -s docs/implementation -p 'test_*.py', check_disclosure.py --check and check_egress.py --check pass.
- Local evidence: All 247 recorded asset SHA-256s match their files, including the sixteen edited catalogs.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41463669802
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41463669967
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41463669520
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41463669573
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41463669519

### B038: A second job of the same kind waits its turn in the centre instead of being refused

- Status: **complete**; parent(s): REC-R04.
- Acceptance: Asking for a job while another of the same kind is running is not an error: the request appears at once as a row in the job centre that says it is waiting its turn, it can be called off there (or on the control channel) before it starts anything, and it begins by itself when the job ahead of it ends — in the order the requests were made. Jobs of different kinds are not held up by each other. A job that waited does exactly what it would have done had it started immediately, with what the reader chose when they asked: the document, the pages, the settings, the folder and the approved plan all travel with the request rather than being re-read when its turn comes.
- Audit: Started from the last clause of REC-R04 — a queue that orders jobs rather than letting each kind run one at a time — and asked what a reader actually loses today. The answer was less a missing feature than four different bad behaviours for the same situation: the optimizer, text recognition on a document, text recognition on a folder and an action each refused the second request with a sentence that left nothing to come back to; the office export refused the second; and the image/text exports did not check at all, so a second export overwrote the first one's state — its card, its job row and its worker's report — and the first worker's result was then read by the second's poll. Decisions. (1) The queue belongs to the job centre, not to each feature, because the rule ('one of this kind at a time, oldest first') is the same rule everywhere and the card and the control channel already read that one list; a queue per feature would be five queues with five notions of order. (2) A waiting job is a real row rather than a note in a feature's state: it can be seen, it can be called off, and an agent sees it on ui.state with queued: true. Its Cancel means 'I withdraw this' and nothing has happened yet, which is exactly why it is honest to offer it. (3) Ordering is per kind, not global: a print does not wait for an optimization, and two prints to two printers are not made to take turns, because there is no resource they share. (4) The queue decides when, never what. Each call site hands over a closure that calls its own start function with owned arguments — the document id and page list, the settings and the discard list, the files and the plan the reader approved, the export's work item, the office job — so a queued run cannot pick up a different document because the reader switched tabs, and cannot write somewhere other than the plan that was approved. Two of those needed a small refactor to be possible at all: start_optimize and start_ocr read the dialog and the active tab, so the part that reads was split from the part that runs, and the queue takes the latter with its arguments. (5) Refusing nothing means the four 'already running' strings stop being true, so they are gone from the catalogs rather than left as dead entries, and the tests that asserted the refusal now assert the waiting row instead — one of them rewritten in this component. What the audit checked on the way: a waiting job does not make its kind busy (otherwise it would deadlock itself), the pump retires a waiting row before starting the work so the work registers its own row and the two cannot disagree, a waiting job that is called off is dropped rather than started, a kind whose job has ended starts its oldest waiter in the same frame the poll noticed the ending (the pump runs after the polls), and a closure that re-queues (because its kind became busy again in between) cannot grow the list without bound — it replaces its own row. Not claimed: that the queue survives quitting (it is in memory), that a stop of a running job is immediate, or that jobs are ordered across kinds.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust is compiled and run by CI, not here. The queue is in memory: quitting drops what was waiting, with no record that it was asked for. Ordering is per kind, so there is no single global order; a job whose kind is free starts in the frame it is asked for, which is why the queue is only visible when something is actually waiting. A stop of a running job is still answered between items. The wasm build compiles the same module but runs every job inline, so nothing ever waits there.
- Ci: passed
- Notes: The last item REC-R04 named, and the one B024, B036 and B037 each left behind. Before this, a second job of a kind that can only run one at a time was refused with a sentence (Optimization is already running, An action is already running, Text recognition is already running, An export is already running), and the image/text exports had no guard at all, so a second one silently replaced the first one's card. Now every such request gets a row, waits, and runs in turn. The mechanism is in the job centre: a per-kind queue that the frame pump advances (Jobs::is_busy, Jobs::begin_queued, PdfCraftApp::queue_job, PdfCraftApp::pump_queue), with the waiting row cancellable and reported on the control channel as queued. What it does not do is re-run the request from the reader's settings at the moment its turn arrives: each call site snapshots what it needs (the document id and pages for text recognition, the settings and the Remove Hidden Information list for the optimizer, the files and the approved plan for a batch, the export's work or the whole office job), so a queued run does what was asked for, not what the dialog happens to say later. Four strings that only said 'already running' are gone from all sixteen catalogs; two are new (the row's Waiting its turn and the called-off notice). Print jobs keep running side by side: two prints go to two printers, and nothing in the queue forces them to take turns.
- Local evidence: cargo fmt --all -- --check passes.
- Local evidence: crates/ui-egui/src/jobs.rs::a_waiting_job_has_a_row_but_does_not_make_its_kind_busy: a waiting row exists, is stoppable, has done nothing, and does not hold its kind once the running job ends.
- Local evidence: crates/ui-egui/src/jobs.rs::a_second_job_waits_in_order_and_other_kinds_are_not_held_up: a print of another kind starts in the same pump, the two exports wait, and they start oldest first, one per pump.
- Local evidence: crates/ui-egui/src/jobs.rs::a_waiting_job_called_off_is_never_started: the request's closure never runs, its row goes, the notice says so, and the running job is untouched (the row is retired by the pump's first pass, so a cancelled waiting job cannot be left behind).
- Local evidence: crates/ui-egui/src/widgets.rs::the_card_names_each_state_of_a_job: Waiting its turn, the stage, Cancelling…, and a bare label when there is nothing to say.
- Local evidence: crates/ui-egui/tests/control.rs::a_waiting_job_is_listed_as_waiting_and_can_be_called_off: ui.state reports queued: true and stoppable: true for the waiting job, ui.jobs cancels it, and only the running job is left.
- Local evidence: crates/ui-egui/src/optimize_ui.rs::a_second_run_waits_its_turn_instead_of_being_refused: the second optimization gets a queued row and no refusal, the running one still holds its kind, and a frame changes nothing while it runs.
- Local evidence: python3 docs/implementation/build_backlog.py --check, python3 -m unittest discover -s docs/implementation -p 'test_*.py', check_disclosure.py --check and check_egress.py --check pass.
- Local evidence: All 247 recorded asset SHA-256s match their files, including the sixteen edited catalogs.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41589249218
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41589249330
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41589249104
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41589249265
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41589249131

### B039: Publish a machine-readable capability manifest

- Status: **complete**; parent(s): REC-R12.
- Acceptance: docs/capabilities.toml exists, is valid TOML, and is generated — never hand-edited — from the real sources: every tool group and tool of crates/engine/src/catalog.rs with its availability and milestone, the automation tool table of crates/automation/src/tools.rs with its schema version from crates/automation/src/schema.rs (tool count, read-only and destructive counts, tool names), and every egress place of docs/network-egress.toml. `python3 docs/implementation/build_capabilities.py --check` fails when any source changes without regenerating the manifest; the generator raises instead of emitting a partial manifest when its parse stops matching the sources; the unit tests cover the gate plus one drift case per source and the stale-parse guard; CI runs the check and the tests; the README points a reader at the manifest.
- Audit: Started from the third of the three things B020 left open in REC-R12: no machine-readable capability manifest for a support desk or a partner to read. The audit asked what the four existing surfaces could not give a machine: the README's tables are Markdown for people, the catalogue is Rust, the automation table is Rust, the egress list is TOML with prose restraints. Decisions. (1) One generated file, docs/capabilities.toml, because a manifest is only trustworthy if it cannot drift — a hand-maintained copy would become the same lie B020 removed, one step removed. (2) The interface section reuses check_disclosure.py's parser for catalog.rs rather than adding a second one, so the two checks cannot disagree about what a group or an availability is; the generator inherits its guards (a gutted catalogue raises instead of parsing zero groups). (3) The automation section parses tools.rs with an anchored pattern for the tool names and reads the schema version from schema.rs's constant, counting .ro()/.destructive() only inside the tools() body, with guards (>=100 tools, unique names, major.minor version) that fail loudly when the file is rewritten. (4) The network section reads network-egress.toml with tomllib and copies file/kind/what, leaving the restraint prose in the source where check_egress.py polices it. (5) Emitted TOML is validated by the gate test parsing it back with tomllib, which caught the emitter's trailing commas before this file ever shipped. What the audit checked on the way: the counts the manifest reports (23 groups, 145 tools of which 115 ready, 127 automation tools of which 41 read-only and 22 destructive, schema 1.4, 5 egress places) against the sources by hand; that no label needs escaping beyond quotes and backslashes; and that check_disclosure.py still passes with the README sentence added outside the two sections it parses. Not claimed: per-item readiness prose in the README, or generated/checked release notes — the other two open items of REC-R12.
- Verification Limit: This component is documentation and Python only: no Rust changed, so no local Rust build was needed or attempted (the workspace cannot be built in this checkout — rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable — so any future Rust change is verified by CI, not here). The manifest describes the sources at generation time; it is a disclosure, not a runtime guarantee, and it says nothing about Acrobat parity, which parity/acrobat-features.toml scores separately.
- Ci: passed
- Notes: Bounded part of REC-R12 (stable capability and limitation disclosure), which stays open. This closes the machine-readable half: a support desk or a partner integration can read docs/capabilities.toml instead of scraping the README, and CI fails when the manifest drifts from the catalogue, the tool table or the egress list, so it cannot silently claim more than the build does. Still open in REC-R12: the README discloses readiness per tool group, not per tool, and release notes remain unchecked per-release history.
- Local evidence: python3 docs/implementation/build_capabilities.py writes docs/capabilities.toml: 23 interface groups (145 tools, 115 ready), automation schema 1.4 with 127 tools (41 read-only, 22 destructive), 5 network places.
- Local evidence: python3 docs/implementation/build_capabilities.py --check passes on this checkout.
- Local evidence: python3 -m unittest discover -s docs/implementation -p 'test_capabilities.py' passes: 9 tests (the gate, TOML validity and section checks, one drift case per source, the stale-parse guard, and --check failing on a drifted copy).
- Local evidence: python3 -m unittest discover -s docs/implementation -p 'test_*.py' passes (60 tests total), as do the docs/research/scripts tests.
- Local evidence: python3 docs/implementation/build_backlog.py --check, check_disclosure.py --check and check_egress.py --check all pass with the README and ci.yml edits.
- Local evidence: the generated manifest parses with tomllib and its section counts match the sources.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41626213571
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41626213572
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41626213625
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41626213668
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41626213792
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41638279148
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41638279218
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41638279165
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41638279194
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41638279168

### B040: Per-call schema-version negotiation for run and MCP tools/call

- Status: **complete**; parent(s): REC-B02.
- Acceptance: A caller can pin the tool-table revision one call was written against and be answered before anything runs, on both surfaces, through one shared rule: `pdfcraft-cli run <tool> … --schema-version V` (and `run --script … --schema-version V`) exits 3 (unsupported) when the major differs, 2 (usage) when V is not a version, and runs normally when the major matches — with no result printed on refusal; MCP `tools/call` with `params._meta.schemaVersion` gets a normal tool result with isError and structuredContent.error.kind = "unsupported" on a major mismatch (nothing ran), a -32602 protocol error when the value is not a version, and unchanged behaviour when _meta is absent. The rule lives in one place (schema::compatible) so the CLI and the MCP server cannot disagree, docs/api-stability.md documents both forms, and tests cover every branch on both surfaces.
- Audit: Started from the two halves REC-B02 still had open after B015/B028/B031: no per-call schema negotiation, and no way to pin a single call. The audit checked what existed: `schema --schema-version V` answers the question once, before a job, but `run` had no way to carry it, and the MCP server reported the version only in initialize/tools/list — a tools/call could not say which revision it expected. Decisions. (1) One shared rule, schema::compatible(asked) -> Result<bool, ()>, used by both surfaces, so "compatible" means the same thing everywhere; Ok(true) same major, Ok(false) different major, Err(()) not a version — the three outcomes map to run, refuse, usage respectively. (2) On the command line the pin is checked before the Automation session is even built, so a refused call creates no session, opens no document and prints no result (stdout stays empty, so a script never mistakes a refusal for output); it covers a whole --script, since the version is a property of the caller, not of one step. (3) On MCP the pin rides in params._meta.schemaVersion (the protocol's reserved extension field), so no tool's argument schema changes and the tool-table version is not bumped; a major mismatch is a tool result with kind "unsupported" rather than a protocol error, because the call itself was well-formed — the build just does not speak that revision — matching how the CLI's exit 3 is a well-formed invocation refused. A non-version value is -32602 (invalid params), since it is malformed input. (4) Refusals print nothing on stdout, which the tests assert. What the audit checked on the way: positional() already skips an option and its value, so the pin never becomes the tool name; validate_options refuses --schema-version on commands that do not take it; the compact tool_call route is unchanged (its _meta would be inside arguments, which is a tool's own schema, and the non-compact tools/call remains available for pinning); the schema.rs doc promise (additive within a major) is untouched because no tool, argument, result field or error kind changed. Not claimed: per-step version pins inside one --script (the pin is per invocation), or any change to protocolVersion negotiation.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust changes were not compiled here: the new unit test, the two CLI test files and the MCP test are verified by CI, not locally. The Python gates ran locally and pass. Not claimed: per-step pins inside one script, reading a version from a config file, or any protocolVersion change.
- Ci: passed
- Notes: Bounded part of REC-B02 (versioned schemas, stable exit codes, structured errors), which stays open. B015 gave the CLI its exit codes, B028 the version and error kinds, B031 the engine's refusal reasons; this closes the per-call negotiation half: a caller can now say, on the call itself, which schema revision it expects, and a mismatch is refused before any work — on the command line as exit 3 with an empty stdout, on MCP as an isError result with kind "unsupported" or a -32602 for a malformed version. Still open in REC-B02: the interface does not read the version back from a caller's config file, and there is no per-step pin inside one --script.
- Local evidence: crates/automation/src/schema.rs::a_caller_is_answered_by_major_only: compatible() answers same-major true, other-major false, and Err for non-versions.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::run_pins_the_schema_version_before_anything_runs: same-major runs policy_status (exit 0); wrong major exits 3 with kind unsupported and empty stdout even for a call that would otherwise fail (doc_open on a missing file), proving the refusal precedes the tool; non-versions exit 2; a whole --script is refused before step 1.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_help_names_the_run_pin: --help names the run pin.
- Local evidence: apps/pdfcraft-cli/tests/mcp_errors.rs::a_tool_call_may_pin_its_schema_version_in_meta: same-major runs; wrong major is isError with kind unsupported and both versions named, text block identical to the structured error; "banana" is -32602; no _meta is unchanged.
- Local evidence: python3 docs/implementation/build_backlog.py --check, build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41651110491
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41651110492
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41651110522
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41651110494
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41651110689

### B041: Enforce the session time limit inside a single item (REC-B07)

- Status: **complete**; parent(s): REC-B07.
- Acceptance: A session's time limit (--time-limit-ms, item_timeout) holds inside one item, not only between items. In action_run each file's per-step callback stops the action at a step boundary: nothing is saved for that file, the file is reported with "stopped" (not "error" and not written half-done), the batch result is timed_out: true, the remaining files are "skipped", and the audit counts exactly one batches_stopped_by_time. In ocr_recognize_files each file's per-page callback stops the OCR read at a page boundary: the file is reported "stopped" with pages_done/pages_total and its output is not written. In ocr_recognize the open document's per-page callback stops the read at a page boundary, the pages read so far are still added, and the result carries timed_out: true. Zero still means no limit and with no limit nothing changes. The engine changes are minimal and shared: actions::run_on's progress callback now returns bool and a stop is the error actions::stopped(i, n), recognisable with actions::is_stopped; Session::recognize_text takes the same progress callback OcrJob::run already had; Budget gains past_deadline, the same check without the audit count. Tests: crates/engine/src/tests.rs proves a run stopped by its progress stops at the step boundary and says where; crates/automation/tests/limits.rs proves a 1 ns limit stops the first batch file inside itself (nothing written, rest skipped, one stopped batch in the audit) and that an unlimited session finishes every file.
- Audit: REC-B07's open note said the time limit was not enforced inside a single item. The audit of what existed: Budget::timed_out(started) was asked only between files in the two batch loops (a11y.rs action_run and ocr_recognize_files), while the per-file work already had stop-capable plumbing that was ignored — pdfcraft_engine::ocr::recognize_file takes a progress: impl FnMut(usize, usize) -> bool that OcrJob::run uses to break the page loop (the automation callers passed |_, _| true), and Session::recognize_text hardcoded |_, _| true. actions::run_on's progress returned (), so it could not stop at all. Decisions. (1) Reuse the OCR bool callback rather than inventing new machinery: the batch and single-document OCR paths pass a closure that asks Budget::past_deadline(started). (2) Make the action path stop-capable the same way: run_on's progress is now -> bool, and a stop returns Err(actions::stopped(i, n)) at a step boundary before anything is saved, so a stopped file writes nothing — the same whole-or-nothing rule the job centre's stop follows. (3) recognize_text gains the progress parameter (five call sites updated: the RecognizeText action step and three engine tests pass |_, _| true, the automation single-document path passes the deadline closure, and the desktop actions_ui.rs passes |_, _| true, leaving the app's own stop rule untouched). (4) past_deadline is timed_out without the audit count, so the audit still counts batches stopped, not pages or steps; a mid-file stop counts the batch once by calling timed_out where the between-items check would have been skipped. (5) A file stopped mid-way is reported, never written partially, so a batch still cannot leave a half-written file behind; for OCR the pages read before the stop are still added to the open document in ocr_recognize (an undoable edit), while ocr_recognize_files writes no output file for a stopped input. docs/mcp.md's --time-limit-ms row now says the limit also holds inside one item. Not claimed: OCR mid-file stops exercised end-to-end without models (the test environment has no OCR models, so the engine OCR tests skip; the action_run mid-file stop is the tested path and the OCR wiring is the same callback compiled by CI), a persisted audit, or any limit in the desktop app.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust changes — the engine signature changes (run_on progress -> bool, recognize_text progress parameter, stopped/is_stopped), the new engine stop test, and the reworked automation limits test — were not compiled here and are verified by CI, not locally. The Python gates ran locally and pass. The OCR mid-file stop (ocr_recognize_files, ocr_recognize) is wired through the progress callback recognize_file/OcrJob::run already exposed, but no test exercises it end-to-end because the test environment has no OCR models (the engine OCR tests skip without them); the mid-file stop that is tested end-to-end is action_run's. Not claimed: a persisted audit, limits in the desktop app, or any change to the between-items rule.
- Ci: passed
- Notes: Bounded part of REC-B07 (bounded worker pools and resource controls), which stays open. This closes its open note 'the time limit is not enforced inside a single item': the limit is now asked at every page of an OCR read and every step of an action, and a stop lands on a boundary — a page or a step — with nothing half-written. Still open in REC-B07: the desktop interface sets none of this (the app has its own render pool and its own stop rule in the job centre), and the audit counts live in memory for the session rather than being persisted.
- Local evidence: crates/engine/src/tests.rs::a_run_stopped_by_its_progress_writes_nothing_and_says_where (CI on 90660de): run_on with a progress that refuses step 1 returns Err(stopped(1, 2)) = "stopped before step 2 of 2", which is_stopped recognises.
- Local evidence: crates/automation/tests/limits.rs::a_time_limit_stops_a_batch_inside_and_between_items (CI on 90660de): a 1 ns item_timeout stops the first file inside itself ("stopped", zero files written, the rest "skipped", timed_out true, batches_stopped_by_time = 1); the same batch with no limit writes all three files.
- Local evidence: python3 docs/implementation/build_backlog.py --check, build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41804821317
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41804821105
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41804820956
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41804821208
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41804821242

### B042: Per-step schema-version pin inside run --script (REC-B02)

- Status: **complete**; parent(s): REC-B02.
- Acceptance: One step of `pdfcraft-cli run --script steps.json` may carry "schema_version": "V" and is answered before that step runs, through the same shared rule as the invocation-level pin (schema::compatible): same major the step runs; a different major exits 3 (unsupported) and neither that step nor any later step runs — steps before it already ran, so a mid-script refusal is reported as partial (exit 6) with their results on stdout, and a refusal on the first step is a plain exit 3 with an empty stdout; a V that is not a version, or a non-string value, exits 2 (usage). Steps without the key are unchanged, the invocation-level --schema-version still covers the whole script, docs/api-stability.md documents the per-step form, --help names it, and tests cover every branch.
- Audit: REC-B02's remaining note after B040: no per-step pin inside one --script — the only pin was invocation-level, answered before step 1, so a script written against an older revision could discover the mismatch in the middle. The audit of the script loop: run() walked the steps and called run_step with no check between them; each step is a JSON object with tool/args/out keys, so a pin on the step object itself (not inside args) touches no tool schema — the same reasoning as B040's _meta choice, so TOOL_SCHEMA_VERSION does not move. Decisions. (1) Reuse schema::compatible unchanged, so "compatible" means the same for one call and for one step. (2) The refusal message names the step number (step 2: …) and both versions, like the invocation pin. (3) A mid-script refusal is partial (into_partial, exit 6) exactly like any other mid-script tool failure — earlier steps' work stands; a first-step refusal is a plain exit 3/2 because nothing ran. (4) A non-string schema_version is a usage error (exit 2), not silently ignored: a pin that cannot be read must not pass as if it matched. (5) docs/api-stability.md's per-call section gains the per-step form and --help names it. Not claimed: reading a pin from a config file, MCP-side per-step pins (an MCP tools/call is already one call, so _meta covers it), or any change to protocolVersion.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust changes — the per-step pin check in run()'s script loop, the help line, and the new schema.rs test — were not compiled here and are verified by CI, not locally. The Python gates ran locally and pass. Not claimed: config-file version reading, MCP per-step pins, or any protocolVersion change.
- Ci: passed
- Notes: Bounded part of REC-B02 (versioned schemas, stable exit codes, structured errors), which stays open. B042 closes the last per-call half: a single step of a --script can now say which schema revision it expects, and a mismatch refuses that step before it runs rather than after. Still open in REC-B02: the interface does not read the version back from a caller's config file.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::a_script_step_may_pin_its_own_schema_version (CI on e3a3144): matching pin runs the step; mid-script mismatch exits 6 (partial, message names step 2 and both versions, the earlier step's result is on stdout); first-step mismatch exits 3 with empty stdout; "banana" and a non-string pin exit 2 with empty stdout; unpinned steps and a matching pin on any minor both run.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_help_names_the_run_pin: --help names both the invocation pin and the per-step schema_version.
- Local evidence: python3 docs/implementation/build_backlog.py --check, build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41830371913
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41830371951
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41830371848
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41830371824
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41830371803

### B043: The command line refuses an in-place save of a file that changed since it was read (REC-R05)

- Status: **complete**; parent(s): REC-R05.
- Acceptance: `pdfcraft-cli edit <in.pdf> --out <in.pdf>` (and `combine`/`extract` whose --out names one of the inputs) records the input's stamp (length and modification time) when the file is read, and before writing refuses with exit 5 (refused, kind "refused") and changes nothing when the file changed on disk in between; a --out naming a different file is written as asked, and an unchanged in-place file is written as asked. --help names the rule. Tests: a unit test of the check (changed input refused with kind refused, different --out allowed, unchanged input allowed, missing stamp refused) and an integration test that an in-place edit lands in the same file when it is unchanged and that a different --out still works.
- Audit: REC-R05's open command-line half (named in B023's notes): B032 made every pdfcraft-cli output atomic, but `edit --out` still replaced whatever was at the output path without checking whether the file it had read was still the one on disk — so a script running unattended could clobber another program's write, the thing B010's app-side prompt exists to stop. The audit: edit/combine/extract read their inputs and then call save_output on --out with no comparison in between; the app's conflict module (Stamp, changed) lives in ui-egui and is not available to the CLI, so the CLI gets its own small stamp (length + mtime, the same cheap check the app's poll uses first). Decisions. (1) The check applies only when --out is the same file as an input (same_file compares canonical paths): replacing a different existing file is the caller's explicit choice, and only the file that was read can be stale. (2) The refusal is exit 5 (refused) with a message that says nothing was replaced and to re-read or write elsewhere — the command line has no prompt, so refusing and changing nothing is the only safe answer, matching B010's rule that a changed file is never silently overwritten. (3) split is not covered: its outputs are named {stem}-pN.pdf in --out-dir and can never name the input. (4) The stamp is taken immediately before the read, and compared immediately before the write, so the window is the edit itself. Not claimed: byte-level comparison of the input (the app's conflict path reads up to 32 MiB to compare contents; the CLI compares the cheap stamp only — a rewrite that keeps length and mtime is not detected here), file locking, or the web build.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust changes — the InputStamp/refuse_if_input_changed helpers, the wiring into edit/combine/extract, the unit test and the integration test — were not compiled here and are verified by CI, not locally. The Python gates ran locally and pass. The refusal branch is unit-tested (it is a race against another process, so it cannot be exercised deterministically end-to-end); the happy paths are integration-tested. Not claimed: content-level comparison of the changed input, file locking, split's outputs, or the web build.
- Ci: passed
- Notes: Bounded part of REC-R05 (external-file change and save-conflict detection), which stays open for the web build (no local path to watch) and non-Unix rename identity. This closes the command-line half B023 named: an in-place --out can no longer replace a file another program wrote after the CLI read it — it refuses with exit 5 and changes nothing. The atomic writer from B032 already guaranteed no half-written file; this adds the changed-since-read check on top.
- Local evidence: apps/pdfcraft-cli/src/main.rs (unit test, CI on 6ac42e4) an_in_place_out_refuses_when_the_input_changed_since_it_was_read: a changed input is refused with kind refused, a different --out and an unchanged input are allowed, a missing stamp is refused.
- Local evidence: apps/pdfcraft-cli/tests/edit.rs::an_in_place_out_edits_the_same_file_when_it_is_unchanged (CI on 6ac42e4): edit <in> --out <in> --rotate 1:90 exits 0 and the rotation lands in the same file; a different --out still works.
- Local evidence: python3 docs/implementation/build_backlog.py --check, build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41845593506
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41845593375
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41845593295
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41845593373
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41845593930

### B044: Resumable batches: --resume skips the files an earlier run already wrote (REC-B04)

- Status: **complete**; parent(s): REC-B04.
- Acceptance: action_run, ocr_recognize_files and batch_plan take an optional boolean resume. In a run with resume, an input whose result is already in the output folder under its own file name (crate::child(folder, batch_input_name)) is reported per file as {"path": …, "resumed": "the output is already there from an earlier run"} and skipped — not read, not written, not counted against the time limit — while the rest of the batch is done normally; without resume nothing changes (an action run still writes a taken name under the stepped-aside `name (2).pdf`, never replacing what is there). In batch_plan with resume, such targets carry resumed: true with a note, and the approve call carries resume: true so following the plan resumes; the approval token still names the same batch (resume is not hashed into it). The resume property is in the three tools' schemas and their descriptions. Tests (crates/automation/tests/resume.rs): a resumed run skips the pre-existing output and leaves its bytes untouched while doing the rest, and invents no stepped-aside name; a plain run still redoes the file under `b (2).pdf`; a resume plan marks only the finished targets and carries the flag; an approval token from the resume plan runs the resume call.
- Audit: REC-B04's open note: a batch over a folder is not resumable after a crash. The audit of what existed: action_output steps past a name taken on disk, so a re-run after a crash wrote the finished files again under `name (2).pdf` and left the originals — the batch could never continue where it stopped; ocr_recognize_files' child(folder, name) is the plain own name, so a re-run would have replaced the finished copies. Decisions. (1) The resume signal is the input's own name in the output folder (child(folder, batch_input_name(path))), for both writers — the name the first run would have written under, before any stepping. (2) A resumed item is reported and skipped before it is read, so it costs no input quota and no time-limit budget. (3) The approval token is unchanged (it hashes kind, folder, settings and path/output/replaces/error, not the resume flag): resume only skips items the plan already named, so a token from either plan still names the same batch, and batch_plan with resume marks the finished targets and puts resume: true in the approve call so following the plan resumes. (4) The check is a folder existence test, not a content comparison: a result file that exists is treated as done — anything else would need a digest of the run, which the plan token already provides for the approval half. (5) Schemas gain the optional resume property on the three tools (additive within the major, no version bump). Not claimed: resuming an OCR batch is wired identically to the action batch but not exercised end-to-end (no OCR models in the test environment), detecting that an existing output is stale or corrupt, coordinating two runs started at the same time, or a folder watcher.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust changes were not compiled here and are verified by CI, not locally. The Python gates ran locally and pass. The OCR resume path (ocr_recognize_files) is wired with the same check but cannot be exercised end-to-end without OCR models; the action path is tested. Not claimed: staleness detection of existing outputs, overlapping-job coordination, or a folder watcher.
- Ci: passed
- Notes: Bounded part of REC-B04 (folders, exclusions and deduplication in batches), which stays open. This closes the note 'a batch over a folder is not resumable after a crash': re-running a batch with resume continues where the earlier run stopped — finished files are reported as resumed and left byte-for-byte alone, the rest are done. Still open in REC-B04: a folder watcher (the app's job) and coordination of overlapping jobs started at the same time.
- Local evidence: crates/automation/tests/resume.rs::a_resumed_run_skips_the_files_an_earlier_run_already_wrote (CI on 7abe352): with resume, the pre-existing out/b.pdf is reported resumed and its bytes are untouched while a and c are written under their own names and no `b (2).pdf` appears; without resume, b is redone under `b (2).pdf` and out/b.pdf is still not replaced.
- Local evidence: crates/automation/tests/resume.rs::a_plan_made_with_resume_marks_the_finished_files_and_carries_the_flag (CI on 7abe352): only the finished target carries resumed, the approve call carries resume, a plan without resume carries neither, and a token from the resume plan runs the resume call.
- Local evidence: python3 docs/implementation/build_backlog.py --check, build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41993835011
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41993835006
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41993835032

### B045: The run pin can come from the environment: PDFCRAFT_SCHEMA_VERSION (REC-B02)

- Status: **complete**; parent(s): REC-B02.
- Acceptance: When pdfcraft-cli run is invoked without --schema-version, the default pin is read from the PDFCRAFT_SCHEMA_VERSION environment variable: a version there applies to every run in that environment and is answered by the same rule as the flag (same major: the call runs; different major: exit 3 unsupported before anything runs, with nothing printed on stdout; not a version: exit 2 usage). An explicit --schema-version always wins over the environment, in both directions, and an empty PDFCRAFT_SCHEMA_VERSION is treated as unset. The USAGE text for run names the variable, docs/api-stability.md documents it in the per-call section, and apps/pdfcraft-cli/tests/schema.rs covers: the env pin is accepted and the tool runs, an env mismatch exits 3 with nothing run, the flag beats the env both ways, an empty env is ignored, a non-version env exits 2, and --help names the variable.
- Audit: REC-B02's open note: the interface does not read the version back from a caller's configuration, so every call written in a config had to repeat --schema-version. The audit of what existed: the pin was only per call — run --schema-version, MCP params._meta.schemaVersion, and the per-step schema_version inside a --script (B040, B042) — and nothing provided a deployment-level default. Decisions. (1) The deployment-level default is the PDFCRAFT_SCHEMA_VERSION environment variable, read in run where the invocation is answered; an environment is the standard place a deployment configures all its processes, so no file format is invented. (2) Scope is run only: schema keeps its explicit flag (it is itself the version question), and the MCP server keeps the per-call _meta pin, because an MCP client's config cannot reliably inject an env var into the already-running server. (3) An explicit flag always wins over the environment, so a one-off call can override the deployment pin in either direction. (4) An empty variable is treated as unset, so an empty env entry in a config does not break every run. (5) The answer is the same rule as the flag — compatible by major runs, a different major exits 3 before anything runs, a non-version exits 2 — no new semantics. Not claimed: reading the pin from a literal config file, changing the MCP surface, or the schema command.
- Verification Limit: The workspace cannot be built in this checkout (rten 0.26 needs rustc 1.94, the local toolchain is 1.88, and no crate registry is reachable), so the Rust changes were not compiled here and are verified by CI, not locally. The Python gates ran locally and pass. Not claimed: a literal config file, the MCP surface, or the schema command.
- Ci: passed
- Notes: Bounded part of REC-B02 (versioned schemas, stable exit codes and structured errors), which stays open. This closes the note 'the interface does not read the version back from a caller's config file' in the environment sense: a deployment now pins once with PDFCRAFT_SCHEMA_VERSION and every run in that environment is answered against it, with the per-call flag still winning. Still open in REC-B02: a literal structured config file the interface parses itself.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_environment_can_pin_the_version_for_run (CI on 7abe352): env pin accepted and the tool runs; env mismatch exits 3 with empty stdout; the flag beats the env in both directions; empty env is ignored; a non-version env exits 2 with 'not a version'.
- Local evidence: apps/pdfcraft-cli/tests/schema.rs::the_help_names_the_run_pin (CI on 7abe352): --help names PDFCRAFT_SCHEMA_VERSION.
- Local evidence: python3 docs/implementation/build_backlog.py --check, build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41993835011
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41993835006
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/41993835032

### B046: A save survives a power loss: the folder holding the new name is flushed after the rename (REC-R01)

- Status: **complete**; parent(s): REC-R01.
- Acceptance: A save that returns success is the file that is still there after the machine loses power, not only after the writing process crashes. `pdfcraft_platform::staging::sync_dir` flushes the folder itself (on Unix, opening it and flushing the descriptor through the same `sync_staged` rule the files use, including the macOS FUSEFS plain-fsync fallback; on non-Unix it is a documented no-op that reports success). Every save path flushes the folder after a successful rename: `replace_file` (the command line and every other caller of it), the automation writer `write_atomic_using` and the desktop save `write_atomically_using`. A folder that cannot be flushed fails the save rather than reporting success, and on the automation path that is a normal tool failure. Tests: `sync_dir` succeeds on a real folder and reports a missing one; the process-kill boundary test in both the automation and the desktop suite gains a `synced` phase that pauses after the save has returned, so a kill at that boundary is shown to leave the complete new file, no staging file, and a retry that succeeds.
- Audit: REC-R01's open note: power-loss durability. The audit of what existed: B001-B007 built write → flush → close → rename, so the bytes are on the disk before the target name changes, and a reader or a killed process sees the old file whole or the new file whole. What none of them flushed is the directory entry: on Unix a rename is durable only once the folder that contains the name is itself flushed, so after a power cut the volume can come back with the old name pointing at the old file even though the new file's bytes were flushed — the save reported success and the work is gone. Decisions. (1) One new operation, `sync_dir`, rather than a flush call pasted into three crates: the folder open, the macOS fallback and the platform difference live in one place beside the flush rule they share. (2) It is called on the success path after the rename, never before: a folder flushed before the rename says nothing about the new name. (3) On non-Unix it reports success without doing anything, because the standard library has no folder flush there — Windows documents a rename as flushed with the file's own flush, and the handle a real folder flush needs is not one this crate opens; the doc comment says so rather than pretending. (4) It runs in production save paths only; the test seams in the two writers are unchanged, so a test can still inject write, flush and rename failures. (5) A flush that fails fails the save: a save that cannot be made durable is reported as not durable, and the tool's caller sees the error instead of a false claim of success. Not claimed: a physical power-cut test (no harness can do that here), meta-data durability of the staging file's own directory entry before the rename, the app's control-file write in apps/pdfcraft/src/main.rs (it is not a document save and is outside this component), or the rest of REC-R01.
- Ci: passed
- Notes: Closes REC-R01's power-loss durability note for document saves: after a save that returned success, the new file's name and bytes are both flushed to the volume, so a power loss cannot resurrect the old file. Still open in REC-R01: physical volume-full, whole-application restart and session recovery, and the full save-integrity release gate, which needs a signed build and machine-level testing. This is a durability step, not a re-do of the atomic-save guarantee B001-B007 established.
- Local evidence: crates/platform/src/staging.rs::a_folder_is_flushed_or_the_platform_has_no_such_operation (CI on c40a135, ubuntu and Windows): the folder flush succeeds on a real folder, and a missing folder follows the platform's contract — NotFound on Unix, Ok where there is no folder flush.
- Local evidence: crates/platform/src/staging.rs::a_folder_that_cannot_be_flushed_is_reported_as_an_error (CI on c40a135, ubuntu, Unix-only): a folder that is gone is an error from sync_dir, not a silent success.
- Local evidence: crates/automation/src/lib.rs and crates/ui-egui/src/editing.rs (CI on c40a135, ubuntu and Windows): the kill-boundary suites gained a synced phase — a child killed after the save returned leaves the complete new file and no staging file, and the retry over that folder succeeds.
- Local evidence: python3 docs/implementation/build_backlog.py --check (675 records), build_capabilities.py --check, check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42004673331
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42004673395
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42004673425

### B047: Regenerate field appearances: a value without an appearance becomes visible (REC-F01)

- Status: **complete**; parent(s): REC-F01.
- Acceptance: The tool `form_regenerate_appearances` (and the engine call under it, `pdfcraft_forms::regenerate`) redraws the normal appearance of every widget whose `/AP` is missing or no longer matches what the field would draw now, from the field's value, `/DA` font/size/colour, quadding, `/MK` background and border colours, and `/MK /R` rotation — the same drawing a fill makes, using the existing `field_appearance`. Only a widget that is missing an appearance or whose stored appearance differs from what would be drawn is redrawn, so a second run draws nothing and changes no bytes; an appearance that already matches is kept untouched. Push buttons (icons) and signature fields (marks) are reported as unsupported and left alone, because their appearance is not the field's value drawn from `/DA`. `fields` limits the work to the named fields (all when absent), and a name that is not a field is refused. The answer says what was found: `drawn` (missing + stale), `missing`, `stale` and `unsupported` lists. The change is one undo step (labelled Regenerate field appearances), adds no bytes when nothing is missing or stale, and is in the tool catalogue with a schema and a stated reason in examples.rs.
- Audit: REC-F01's open notes: form.appearance-regeneration (partial) and form.push-buttons (partial). The audit of what existed: `pdfcraft_forms::appearance` already draws text and choice fields correctly — single-line, multiline, comb, password, quadding, auto size, combo/list selection, `/MK` background and border, `/MK /R` rotation, and the approximate Helvetica metrics — and `redraw` applies it, but only as a side effect of `set_value`/`reset`/`recalculate`. Nothing could redraw a field that already had its value. So a form produced by another tool that writes `/V` without an `/AP` (permitted by the specification, which says a viewer may regenerate) showed nothing in the value area, and PdfCraft could not fix it either: the value was in `form_fields`, the page showed an empty box, and re-filling with the same value was the only workaround — which fails for a field the caller cannot re-derive. Decisions. (1) The unit of work is the appearance, not the value: the existing drawing is reused verbatim, so the tool cannot drift from what a fill draws. (2) Only missing or stale appearances are redrawn, compared as decoded content streams: a widget whose appearance already matches is left byte-for-byte alone, so running the tool over a correct form is a no-op that does not bloat an incremental save, and an appearance a producer made more carefully than this code can survive. (3) A stored stream that cannot be decoded counts as stale and is redrawn rather than trusted. (4) Buttons and signatures are reported `unsupported` rather than given an invented appearance — a push button's icon comes from `/MK /CA` or an image and a signature's mark from a real signature, neither of which this code draws from a value. (5) The reporting comes from a preview (`Session::preview_field_appearances`) run on a clone of the editor's live state before the edit, so the answer describes unsaved edits too, and the edit itself is the ordinary undoable one. (6) The tool is not destructive: it replaces appearances it has established do not match, and never removes content. Not claimed: form.push-buttons (running a button's actions on click) is still open, and this does not regenerate `/D` or `/R` appearances, appearance streams a producer made with a font this code cannot measure, or XFA-drawn fields.
- Ci: passed
- Notes: Closes REC-F01's appearance-regeneration note: a field whose value has no appearance, or whose appearance shows an older value, font or colour, can now be made to show what it holds, and the operation reports exactly which fields were in that state. Still open in REC-F01: push buttons running their actions, and the required-field validation and completion guide the recommendation also names. The combination is not a form-validation model.
- Local evidence: crates/forms/src/tests.rs::a_value_without_an_appearance_becomes_visible_and_then_stays_put (CI on 15cdda3): the fixture's name field has /V (Ada) and no /AP and is reported Missing and drawn — the saved appearance contains Ada and the /MK background colour — and a second run reports drawn 0 and writes identical bytes.
- Local evidence: crates/forms/src/tests.rs::a_stale_appearance_is_redrawn_and_a_current_one_is_left_alone (CI on 15cdda3): after a value moves under a drawn appearance, the next run reports exactly that field Stale, the saved appearance shows the new value, and a third run draws nothing.
- Local evidence: crates/forms/src/tests.rs::buttons_and_signatures_are_reported_as_unsupported_and_left_alone and ::regenerate_can_be_limited_to_named_fields_and_refuses_unknown_ones and ::a_document_without_a_form_is_refused (CI on 15cdda3): buttons are Unsupported and keep no /AP, a limit leaves the other fields untouched, an unknown name is NoSuchField, and a document without a form is NoForm.
- Local evidence: crates/automation/tests/form_appearances.rs (CI on 15cdda3): the tool reports drawn 0 on a form whose appearances are already right; after both /AP are stripped from the saved file it reports drawn 2, missing [alpha, beta], no stale and no unsupported, and a second call reports drawn 0; fields limits it; an unknown name is refused; a document without a form says so; the tool is in the catalogue, not destructive, and its description names the case.
- Local evidence: python3 docs/implementation/build_backlog.py --check (676 records), build_capabilities.py --check (128 automation tools), check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42035489088

### B048: Push buttons run their actions: a button's click can be asked for headlessly (REC-F01)

- Status: **complete**; parent(s): REC-F01.
- Acceptance: The tool `form_run_button` (and the engine calls under it, `Session::run_button` and `pdfcraft_forms::run_button`) runs the mouse-up action of a push button exactly as clicking it in the app does, and reports what that click was. What changes the document is applied, in one undo step labelled Press <name>: a ResetForm action returns the fields it names (their children with them; every field when it names none; every field but the named ones when its exclude flag is set) to their default values and recalculates; a Hide action shows or hides the fields it names, through the same `display` change a script makes. The answer names the fields whose value or visibility actually moved, so pressing the same button twice reports an empty list the second time and makes no undo step — it says what the press did, not what it asked for. What belongs to a viewer is returned for the caller to carry out and changes nothing: a named menu item, a page destination (reported 1-based, as the rest of the tool table counts pages), a URL (never opened), a submit (reported with `sent: false`, never sent), an alert, a script, a set-layer state, and an image request. A button with no action answers `nothing`; a button carrying an action of a kind this build does not model (`/Launch`, `/ImportData`, …) answers `unsupported` rather than being mistaken for a button that does nothing, which is why `Field` now records that an action dictionary exists even when it was not recognised. Only a push button can be pressed: another field is refused, and so is a name that is no field. The answer carries the usual document summary, so `undo` and `dirty` say whether the press made a step. The tool is in the catalogue with a schema and a stated reason in examples.rs, and it is not read-only (it can change the document) and not destructive.
- Audit: REC-F01's remaining open note, form.push-buttons (partial), and the backlog's own wording for B048: push buttons running their actions on click. The audit of what already existed found the click half complete and the headless half missing. Complete: the parse (`af::ButtonAction` has a variant for every action kind this build models, `/AA /U` included, and `crates/forms/src/lib.rs` puts it on `Field::button`), and the execution in the interface (`crates/ui-egui/src/canvas.rs::run_button` dispatches on all of them — reset through an undoable edit, show/hide through `ApplyScriptChanges`, set-layer through the Layers panel, and Print/SaveAs/paging, URL, alert, submit and script through the app's own paths). Missing: any way for the command line, MCP or an agent to ask for that click. `form_actions` could read a button's actions and `form_set_actions` could write them, but a script that filled a form could not press the form's own Reset or Show button, which is the whole point of those buttons. Decisions. (1) The split is between what the document owns and what a viewer owns, not between actions: reset and show/hide are applied because they are document state a server-side caller needs the result of, and everything else is reported because performing it would need a window, a network or a person — and the tool says so rather than pretending. (2) The report comes from running the action on a clone of the editor's live state, before the edit, so `changed_document()` decides whether an undo step is made at all: pressing a URL or a Print button leaves no step, and pressing Reset leaves exactly one — unless it moved nothing, in which case it also leaves none. That is why `changed_document()` asks whether the reported field list is empty rather than whether the action is a reset, and why the reset and show/hide paths compare before and after instead of reporting what the action named. This is also why `Session::run_button` returns the outcome rather than the edit's summary alone. (3) A button whose action this build does not model is `unsupported`, never `nothing`: `button_action` returns `None` both for a button with no `/A` and for a button whose `/A` is a kind it does not recognise, and reporting the second as `nothing` would tell a caller the button does nothing when in a viewer it may do something. So `Field::button_unhandled` records the difference, computed by `has_action` from the same place `button_action` reads. (4) Reset naming and exclusion are taken from the interface's own code rather than invented, including the rule that a listed name takes its children by prefix and that an empty list means every field. (5) A hide action naming a field the form does not have reports only the fields it found, as a viewer would simply find nothing to hide. (6) Set-layer state is reported, not applied: it changes what is shown, not the document, and the interface keeps it as view state in the Layers panel. (7) The tool needs the form-filling permission (`Edit::RunButton` is in that permission arm), because a reset writes field values. Not claimed: a button's mouse-down, enter, exit and focus actions are not run (only mouse-up, the one a click runs), a script action is reported as its source rather than executed, and menu items are reported by name rather than carried out. One finding was left alone on purpose: the interface has the same ambiguity in its own notice — clicking a button whose action this build does not model says "has no action" — and the honest wording was written and then reverted, because every `tl!` literal must be translated in 18 catalogue files and that is a separate change from the headless gap this component closes. The engine now knows the difference (`Field::button_unhandled`), so the interface wording is a one-line change whenever that catalogue work is done.
- Ci: passed
- Notes: Closes REC-F01's push-button note: a push button can now be pressed headlessly, and the answer says what the press did or asked for. Still open in REC-F01: the required-field validation and completion guide the recommendation also names. Not a form-validation model, and not a JavaScript engine — a script action is handed back to the caller.
- Local evidence: crates/forms/src/tests.rs::a_reset_button_clears_the_fields_it_names: a ResetForm action naming one field clears exactly that field and reports it, leaving a field it did not name at its value.
- Local evidence: crates/forms/src/tests.rs::a_reset_button_with_exclude_clears_the_rest: the exclude flag inverts the list — the named field keeps its value, another field is cleared, and a check box returns to its default.
- Local evidence: crates/forms/src/tests.rs::a_show_hide_button_hides_its_fields and ::a_hide_action_reports_only_the_fields_it_finds: a Hide action sets the hidden bit on the widget of the field it names and not on another; an action that also names a field the form does not have reports only the field it found.
- Local evidence: crates/forms/src/tests.rs::viewer_actions_are_reported_not_performed: a URI action is reported and the document is byte-for-byte unchanged, a GoTo action reports its 0-based page, and neither makes a change; a button with no action answers Nothing and a /Launch action answers Unsupported while `Field::button_unhandled` records why.
- Local evidence: crates/forms/src/tests.rs::only_push_buttons_run: a text field's name is refused as not a push button, and an unknown name is NoSuchField.
- Local evidence: crates/engine/src/tests.rs::pressing_a_button_is_one_undo_step_when_it_changes_the_document: Session::run_button applies the reset, the undo stack holds exactly one step labelled Press clear, one undo puts the value back, and a field that is not a push button is refused.
- Local evidence: crates/automation/tests/form_buttons.rs: form_run_button reports did=reset with every field named and undo=true on a button that resets the form; did=url with changed=false and undo=false on a URI button (no step was made); did=submit with sent=false; did=nothing on a button without an action; did=import_icon with no step on the image field the app itself creates; a text field and an unknown name are refused; and the whole workflow — a value that is not its default, the button pressed, the value back to its default, and the result surviving doc_save — is proved end to end.
- Local evidence: python3 docs/implementation/build_backlog.py --check (677 records), build_capabilities.py --check (129 automation tools), check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42346349482

### B049: Required-field completion guide: a form says what is still missing (REC-F01)

- Status: **complete**; parent(s): REC-F01.
- Acceptance: The tool `form_completion` (and the engine call under it, `Session::form_completion` over `pdfcraft_forms::completion`) answers which required fields are still empty, in the order a person should fill them in. A field is answered when it holds a value: text that is not blank (whitespace alone is not an answer), a check box or radio button that is on, a choice with a selection. A required push button or signature is never reported, because no value can answer it. The answer names every missing field with its name, its page (1-based, when it is drawn on one), its 0-based tab position and the author's tooltip, plus `complete`, `next` (the first thing to fill in, for a guided prompt), `remaining`, `fields` and `required`. Reading changes nothing — no undo step, no dirty flag, no bytes — and reads the editor's live state, so an unsaved entry counts immediately. A form with no fields is complete rather than an error. The tool is read-only in the catalogue and carries a schema.
- Audit: REC-F01's remaining open note: the required-field validation and completion guide the recommendation names, and the backlog's own wording for B049. The audit of what already existed found the flag fully plumbed and nothing reading it. Complete: `flags::REQUIRED` (bit 1) is parsed from `/Ff`; `Field::has(REQUIRED)` answers it; `form_fields` reports it as `required`; `form_set_props` sets it (and the bulk field editor has a Required row); and the canvas draws a required field's border in red (`crates/ui-egui/src/canvas.rs:2618`). Missing: anything that asks *which required fields are empty*. `af::validate` runs Acrobat's per-field AF rules on a value being written, which is a different question — it checks whether one value is acceptable, not whether the form is finished. So neither the app nor any headless caller could guide someone through a form or refuse to hand on an incomplete one, and the red border only said 'required', not 'still empty'. Decisions. (1) A read, not an edit: completeness is a question about the document, so it is a plain function (`completion`) reached by a `Session` method that never touches the undo stack — an edit would have made checking a form leave a step behind. (2) The order is the tab order the reader already computes, so the guide matches what Tab does; a field drawn on no page sorts last rather than pretending to be first. (3) A push button or signature carrying Required is left out rather than reported: it cannot be answered by filling, so listing it would make some forms permanently incomplete with no way to finish them. (4) Whitespace is not an answer, because a field holding only spaces looks filled and would defeat the check. (5) The answer carries `next` as well as the list, because the recommendation is about guiding a person one field at a time, not only about returning a verdict. (6) A form with no fields is complete: it asks for nothing. Not claimed: this does not write an incomplete form, block a save, or draw the guide in the interface — the app still shows only the red border, and the wiring of this check into a save prompt or a completion bar is interface work not done here. It also does not evaluate XFA validation rules, only the Acrobat Required flag.
- Ci: passed
- Notes: Closes REC-F01's required-field note headlessly: a form can now say exactly which required fields are still empty and in what order to fill them. The recommendation's three parts are now covered by B047 (appearances), B048 (push buttons) and this. What remains outside it is interface work: the app shows a red border for a required field but does not yet run this check in a save prompt or show a completion guide.
- Local evidence: crates/forms/src/tests.rs::a_required_field_without_an_answer_is_reported_in_tab_order: a form with six required fields reports exactly the four that hold no answer, in tab order, leaves out the answered one, the optional empty one and the required push button, and counts 7 fields (the radio group once) and 6 required.
- Local evidence: crates/forms/src/tests.rs::the_guide_says_where_each_field_is: each entry carries its page (0-based in the crate, as everywhere in the field model), its tab position and the author's tooltip when there is one, and the topmost field sorts before the one below it.
- Local evidence: crates/forms/src/tests.rs::a_filled_in_form_is_complete: setting every required field leaves an empty list, `is_complete()` true and no `first()`.
- Local evidence: crates/forms/src/tests.rs::checking_a_form_changes_nothing and ::a_field_holding_only_spaces_is_not_answered and ::a_document_without_a_form_is_complete: the check writes identical bytes, spaces are not an answer, and a document with no form asks for nothing.
- Local evidence: crates/engine/src/tests.rs::reading_form_completeness_tracks_unsaved_entries_and_changes_nothing: an unsaved entry counts at once; the check makes no undo step of its own (the last label is still Change field properties); page and tab are reported.
- Local evidence: crates/automation/tests/form_completion.rs: an empty form reports complete false, remaining 2, required 3, fields 4 and the order [surname, agree] with steps, pages and the tooltip; filling them makes it complete with a null `next`; an unsaved entry counts; a document with no form is complete; the tool is read-only, non-destructive and tied to the form.fields command.
- Local evidence: python3 docs/implementation/build_backlog.py --check (678 records), build_capabilities.py --check (130 automation tools), check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42357543005

### B050: Redaction fill colour and overlay text: a mark keeps and reports its appearance (GAP-protect.redaction-properties)

- Status: **complete**; parent(s): GAP-protect.redaction-properties.
- Acceptance: A redaction mark's appearance can be set headlessly and read back. `redact_mark` takes the box colour (`fill`, including `none` for no box at all, where the content disappears and nothing is drawn over it) and the overlay text's look exactly as Redaction Tool Properties sets it: `overlay_font` (helvetica, times, courier), `overlay_size` (points, 0 = auto-size, capped at 400), `overlay_color`, `overlay_align` (left, center, right) and `overlay_repeat`. Values outside those sets are refused, not guessed. `redact_list` reports every mark waiting to be applied with its 1-based page, its position in the page's annotations, its box colour (null for no box), its overlay text and that text's font, size (0 = auto-size), colour, alignment and repetition — read from the mark's own `/IC`, `/OverlayText`, `/DA`, `/Q` and `/Repeat`, so it says what was written and what `redact_apply` would draw. A mark carrying no `/IC` reports no fill and is drawn with no box. Both tools are in the catalogue with schemas; `redact_list` is read-only.
- Audit: GAP-protect.redaction-properties, and the backlog's own wording for it: fill colour or none, overlay text with font, size or auto-size, colour, alignment and repeat, or redaction codes. The audit found the document format half complete, the reading half absent and the tool half mostly closed. Complete: `Shape::Redact` wrote `/IC`, `/OverlayText`, `/DA` (colour, font resource and size), `/Q` and `/Repeat`; `redact_mark` took `fill` and `overlay`, and took `code_set` + `codes` for Acrobat's FOIA and Privacy Act code sets; the app's Redaction Tool Properties dialog (`crates/ui-egui/src/redact_ui.rs::RedactPrefs`) set every one of these properties through `OverlayLook`. Missing: (a) nothing read the appearance back — `annot::summarise` had a case for every shape except `Redact`, so `/IC`, `/OverlayText`, `/DA`, `/Q` and `/Repeat` were write-only, and no caller could ask what a mark would look like; (b) `redact_mark` exposed only `fill` and `overlay`, so the font, size, colour, alignment and repeat the app could set were unreachable from the CLI, MCP or an agent; (c) `fill` could not express Acrobat's no-colour mark, where the content disappears and no box is drawn. Decisions. (1) The appearance is read from the mark itself rather than defaulted, so `redact_list` reports what was written — including a mark made by another program — instead of what this build would have written. (2) `redact_list` is a new read tool rather than an argument on an existing one: it answers a different question from `redact_mark` and must be readable without making a mark. (3) `fill: "none"` is spelled as a sentinel string rather than a separate flag, so one argument covers both cases and the schema stays a plain string, which is how the agent-facing tools already describe colours. (4) No box now writes no `/IC` at all: writing black as a fallback would have drawn the box the caller asked not to be drawn, which is why that fallback was removed from the writer rather than papered over at the tool. (5) The look is parsed in one place — `overlay_look` in the tool layer reads the arguments, and the document layer reads the mark — rather than being re-derived in each. Not claimed: the app's Redaction Tool Properties dialog already had these properties and is unchanged, so this closes the headless half; style, opacity and border width for the mark itself are still the `Style::default_for` values; there is no test that reads a mark back after a save and reopen — the annot tests build the mark in the document directly, which is the same `/IC`/`/DA`/`/Q`/`/Repeat` round trip; and redaction codes were already covered and are unchanged.
- Ci: passed
- Notes: Closes GAP-protect.redaction-properties' headless half: a redaction mark's fill colour and overlay text can be set with the full Acrobat property set and read back before it is applied. One pre-existing defect was found and fixed on the way: build_capabilities.py matched only single-line tool entries, so 22 wrapped tools (redact_mark and redact_apply among them) were missing from the published manifest, and the count it reported — 130 — was short; it is 152 now.
- Local evidence: crates/annot/src/tests.rs::a_redaction_mark_reports_its_box_and_overlay: a mark carrying /IC [0.2 0.4 0.6], /OverlayText (SEALED), /DA (0.9 0.1 0.1 rg /TiRo 9 Tf), /Q 2 and /Repeat true reads back with exactly that box colour, text, Times font, 9 pt size, red colour, right alignment and repeat.
- Local evidence: crates/annot/src/tests.rs::a_redaction_mark_without_a_box_or_overlay_reports_that and ::another_annotation_has_no_redaction_look: a bare mark reports no fill and Acrobat's defaults, and a Square holding its own /IC reports no redaction look.
- Local evidence: crates/automation/tests/automation.rs::a_redaction_mark_says_how_it_will_look: every property set through redact_mark is read back through redact_list — fill null for no box, overlay SEALED, font TiRo, size 9, colour #102030, align right, repeat true, page 1-based.
- Local evidence: crates/automation/tests/automation.rs::a_redaction_mark_defaults_as_acrobat_does: with nothing asked for, a mark reports a #000000 box, no overlay text, Helv, size 0 (auto), #FF0000, centre, no repeat.
- Local evidence: crates/automation/tests/automation.rs::the_redaction_appearance_is_refused_rather_than_guessed: an unknown font, an unknown alignment, a negative size, a size past 400 and an unparseable colour are each refused with InvalidArgs.
- Local evidence: crates/automation/tests/automation.rs::the_mark_list_is_read_only_and_says_what_it_is_for: redact_list is in the catalogue, read-only, not destructive, tied to redact.properties and says it is read-only.
- Local evidence: python3 docs/implementation/build_capabilities.py --check (152 automation tools), build_backlog.py --check (679 records), check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42382606257

### B051: Crop an image: trim each side and only the kept region shows (GAP-edit.image-crop)

- Status: **complete**; parent(s): GAP-edit.image-crop.
- Acceptance: A placed image can be cropped headlessly. `image_edit` takes `action: "crop"` with `trim: [left, bottom, right, top]` in points, taken off each side. It is a crop and not a resize: the picture keeps its scale and its place on the page, and only the kept region shows — the content stream is wrapped in `q … Q` with an `re W n` clip over the kept box, so nothing is re-encoded, no pixel is resampled, and the parts outside the clip are simply not drawn. Cropping nothing writes no edit at all: the content stream is left byte for byte as it was rather than gaining a clip that clips nothing. A crop that would leave no area is refused, naming the picture's real size, rather than silently deleting the image; a negative amount is refused because it would add to the picture rather than take from it. The change is one undo step labelled `Crop image`. Under it: `pdfcraft_edit::Crop` with `keep`, `is_empty` and `is_valid`, `ImageChange::Crop`, and `ImageEdit::Crop([f64; 4])`.
- Audit: GAP-edit.image-crop, and the backlog's own wording for it: crop an image, for added images, trimming each side. The audit found the image model rich and the crop missing. Complete: `page_images` lists a page's raster images and grouped Form artwork with its box; `ImageChange` could transform (move, resize, rotate, flip), replace and delete an image; `image_edit` exposed move, rotate, flip_horizontal, flip_vertical, replace and delete to the tools; `change_image` already wraps its replacement in `q … Q`, so a clip would be scoped correctly. Missing: any way to crop — to hide part of a picture while keeping the rest at its own scale in its own place — from the command line, MCP or an agent, and no `Crop` type in the edit crate at all. Decisions. (1) A crop is a clip, not a re-encode: the pixels outside the kept region are not resampled or thrown away, they are simply not drawn, which is what Acrobat does for a placed image and keeps the operation cheap and lossless. (2) The clip is the kept box in page coordinates and no transform is applied at all — a first attempt also shifted the placement, which moved the picture; the kept region is already where it belongs, so the only thing a crop has to do is stop the rest from showing. (3) Scaling the placement onto the kept box was rejected as a definition: that is a resize, which `action: "move"` with a `rect` already does, and it would squeeze the picture rather than hide part of it. (4) Cropping nothing returns before writing, because an edit that edits nothing should not add a clip that clips nothing — the same rule the engine's other no-op paths follow. (5) A crop that would leave no area is refused with the picture's size rather than silently deleting it, and a negative amount is refused rather than growing the picture. (6) `trim` in the tool is required for `crop` and read the same way `move` reads its `rect`, so the two geometry arguments behave alike. Not claimed: the app's own image-editing UI is unchanged, so this closes the headless half; `page_images` still reports the image's placement, which a crop deliberately does not change, so after a crop the reported box is the picture's full extent rather than the visible region; and the crop trims from the picture's edges, not an arbitrary sub-rectangle of it.
- Ci: passed
- Notes: Closes GAP-edit.image-crop for the headless surface: a placed image can be cropped by trimming points off each side, keeping its scale and its place, with nothing re-encoded. The one place this deliberately differs from a naive reading of the gap: the reported box does not shrink, because the picture is hidden rather than scaled, and that is stated in the audit and the PR.
- Local evidence: crates/edit/src/tests.rs::cropping_an_image_keeps_the_kept_part_where_it_was: a 200 × 100 image at [100, 100, 300, 200] trimmed by left 10 and top 20 keeps [110, 100, 300, 180]; the content stream gains `110 100 190 80 re` inside a `q … Q`, the picture is still one 4 × 2 image, and it carries exactly one `cm` — the original placement, because the crop adds no transform.
- Local evidence: crates/edit/src/tests.rs::cropping_nothing_writes_no_edit: a crop of zero on every side leaves the page content byte for byte as it was.
- Local evidence: crates/edit/src/tests.rs::cropping_everything_away_is_refused: a crop that leaves no area is refused naming the size, and a negative side is refused.
- Local evidence: crates/automation/tests/automation.rs::an_image_can_be_cropped_by_trimming_each_side: through the tools, a crop is one undo step named `Crop image`, the picture is still on the page keeping its place at [100, 200, 180, 240] and its pixel size [40, 20].
- Local evidence: crates/automation/tests/automation.rs::cropping_is_refused_when_it_would_remove_the_picture: half from each side, a negative amount and a missing trim are each refused, and the picture is still whole afterwards.
- Local evidence: python3 docs/implementation/build_backlog.py --check (680 records), build_capabilities.py --check (152 automation tools, unchanged — `image_edit` gained an action rather than a new tool), check_disclosure.py --check and check_egress.py --check pass; the docs/implementation unittest suite passes (60 tests).
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42479095418

### B052: Every automation tool names the command it serves (GAP-misc.cli-completeness)

- Status: **complete**; parent(s): GAP-misc.cli-completeness.
- Acceptance: Every automation tool declares the catalogue item a person would click to do the same thing, and the
only tools without one are the session-level ones (which documents are open, what may be run). A
command a tool names is one the registry holds, so the manifest cannot publish a claim nothing
answers to.

- Audit: GAP-misc.cli-completeness, "CLI covers every shipped command". Reachability was never broken: `pdfcraft-cli
run` executes any tool and `tools`/`schema` publish the table. What was broken was the declaration —
`ToolDef.command` was set on 62 of 152 tools, so 80 of the 120 catalogue items appeared unreachable even
where a shipped tool performs them. The audit also checked the verb list (info render preview text edit
combine extract split check check-one tools schema run ui mcp) against the interface and found no
behaviour reachable only through the GUI.

- Ci: passed
- Notes: The 70 tools that named nothing while serving a menu item now name it; commands served rises 42 to 59.
The six that serve none are session-level — doc_list, policy_status, limits_status, command_list,
command_run, command_batch — and stay unset, because naming a command there would be the same error in
the opposite direction. js_enabled was first pointed at js.document, which is a catalogue item but is
Planned("M6") and unregistered; it now names app.preferences, which is where the interface switches
JavaScript on and off and which the registry holds. Two tests hold the line: a tool without a command
must be one of the six, and a named command must be registered.

- Local evidence: crates/automation/tests/roundtrip.rs::every_tool_names_a_command_a_person_can_click: walks the tool table; fails if a non-session tool names no command or names one the registry does not hold (146 of 152 name one).
- Local evidence: crates/automation/tests/roundtrip.rs::the_session_tools_are_the_only_ones_without_a_command: fails if one of the six gains a command, so the list cannot go stale.
- Local evidence: crates/automation/tests/automation.rs::tool_table_is_well_formed: the pre-existing guard that every named command is registered — unchanged and passing.
- Local evidence: docs/capabilities.toml: regenerated, 23 interface groups, 152 automation tools, 5 network places; catalogue commands with a serving tool 42 -> 59.
- Local evidence: docs/implementation/build_backlog.py: 681 records (basic 383 / advanced 210 / future 88) after this record.
- Local evidence: docs/implementation/test_*.py: 60 unittests pass; check_disclosure.py and check_egress.py pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/42813297896

### B053: Flattening keeps a comment it cannot draw (REC-C01)

- Status: **complete**; parent(s): REC-C01.
- Acceptance: Flattening bakes an annotation's appearance into the page. A comment whose appearance cannot be drawn
is left in the file instead of being deleted, because a comment's text, author, review state and
replies are stored nowhere else. A reply still goes with the comment it answers. Widgets are
unaffected: flattening fields is the explicit request to take them out of the form.

- Audit: REC-C01, the interoperable annotation appearance suite, approached from the side that fails quietly.
`flatten_which` ran two loops that never talked to each other: the first generated an appearance for a
comment that lacked one and deliberately ignored failure, because some subtypes have no `build` arm;
the second drew what it could and then removed every selected annotation regardless. The return value
counted only what was drawn, so a deletion left no trace in it either.

Reached by: a comment subtype no arm covers (`Sound`), a comment with no stored appearance whose
`/Rect` is not four numbers, or an appearance whose bounding box cannot be placed. The audit also
confirmed the positive claim of GAP-comment.appearance-generation: every type PdfCraft creates has an
appearance — highlight multiplies (`/BM /Multiply`), Caret, cloud borders, callouts with a leader line
and `/RD`, stamps, ink, polygons, ink signatures — so that gap's note is about rich text, which is
GAP-comment.text-box.

- Ci: passed
- Notes: Only a comment that was not drawn keeps its place. My first version held back every annotation that
drew nothing, and two existing tests caught it: `flattening_keeps_the_look_and_drops_the_objects` and
the sanitize test flatten a form whose check box has an `/Off` state with no bounding box to place,
and both assert the field tree ends up empty. They are right — a field's value is in the form object,
not in its appearance, so a widget that draws nothing loses nothing. The rule is now that difference,
written where it is applied and in the module header.

The same CI round surfaced audit drift unrelated to the change: RUSTSEC-2025-0007 (ring) and
RUSTSEC-2022-0048 (xml-rs) no longer match anything and failed the job, and RUSTSEC-2026-0486
(rustix, issued 11 November) appeared against a lockfile this branch does not touch. The two stale
ignores are recorded as notes with their facts kept, and rustix is accounted for with the limits of
what was checked written down. rustix is not bumped: no toolchain in this container, and a hand-edited
checksum breaks the build.

- Local evidence: crates/edit/src/tests.rs::flattening_keeps_a_comment_it_cannot_draw: a sound comment with no stored appearance survives flattening with its text and subtype, while the square beside it is baked in and removed.
- Local evidence: crates/edit/src/tests.rs::flattening_removes_a_reply_though_it_draws_nothing: the note's icon is drawn and the reply goes with it.
- Local evidence: crates/edit/src/tests.rs::flattening_draws_appearances_into_the_page_and_removes_the_comments: unchanged, still 2 drawn and no annotations left.
- Local evidence: crates/edit/src/tests.rs::flattening_keeps_a_note_whose_appearance_is_missing: unchanged, the generated icon is baked in.
- Local evidence: crates/engine/src/tests.rs::flattening_keeps_the_look_and_drops_the_objects: unchanged, fields still leave the form.
- Local evidence: crates/ui-egui/tests/redact.rs::removing_hidden_information_and_sanitizing: unchanged, the field tree is empty after sanitize.
- Local evidence: docs/implementation/build_backlog.py and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/43001282305

### B054: Export a JPEG that a filter wraps (GAP-core.image-filters)

- Status: **complete**; parent(s): GAP-core.image-filters.
- Acceptance: An image whose `/DCTDecode` codec is wrapped in general-purpose filters exports as the JPEG it is:
the wrapper is decoded off and the codestream written. Only data that begins with SOI is accepted, so
a chain that decodes to something else is reported instead of written under an extension that lies.
A plain JPEG is still written byte for byte.

- Audit: GAP-core.image-filters, reached from the upstream comparison: upstream fixed wrapped-JPEG export on
14 November (#7168) and our code still refused it, with the refusal written into the source as
"JPEG images inside other filters can't be exported yet".

A filter chain runs in order (§7.4), so `/FlateDecode /DCTDecode` means the Flate stream holds a
complete JPEG. The old check folded two questions into one flag — whether a JPEG decoder is needed,
and whether the stream's bytes are already the file — and answered "no" to both when a filter was in
front, which turned a decodable image into a skipped one.

The same check was in `gray_plane`, the soft-mask path, where it was worse: a mask returns `None`, so
a JPEG mask inside Flate silently cost an image its transparency without even an entry under
`skipped`. Both paths now share `peel_jpeg`.

- Ci: passed
- Notes: `coded` (a JPEG decoder is needed) and `as_is_ok` (the bytes are already the file) are now separate,
which is what the wrapper case needed: a wrapped JPEG with a mask must go through the decoder and must
not be written as-is. Decoding is strict rather than tolerant — a half-decoded wrapper would hand over
a truncated JPEG, and a file that opens partway is worse than a refusal.

`crates/create` gains `pdfcraft-filters`, already in the graph through `pdfcraft-cos`; `create` is L4
over an L0 dependency, so layering is satisfied. `pdfcraft-create`'s entry in `Cargo.lock` had to list
it too: a path dependency needs no new package, but it does change the dependency graph that
`--locked` checks.

This branch also had to fix what `main` was already failing on, since nothing could be tested
otherwise: two `needless_range_loop` errors in `pdfcraft-engine` and `pdfcraft-ui-egui` (from B036, the
first hiding the second), and two advisories filed after the base — RUSTSEC-2026-0592 (`url`, patched
in 2.5.9) and RUSTSEC-2026-0543 (`chrono`, unmaintained). Neither lockfile is edited by hand without a
toolchain to compute a checksum.

- Local evidence: crates/create/src/tests.rs::a_jpeg_inside_flate_exports_as_the_jpeg_it_is: a Flate-wrapped JPEG exports byte-identical with a jpg extension.
- Local evidence: crates/create/src/tests.rs::an_unwrapped_jpeg_is_still_written_byte_for_byte: the no-wrapper path is unchanged.
- Local evidence: crates/create/src/tests.rs::a_wrapper_that_does_not_hold_a_jpeg_is_reported: refused with a reason rather than written under a wrong extension.
- Local evidence: crates/create/src/tests.rs::images_export_as_jpeg_unchanged_and_others_as_png: unchanged, plain JPEG still byte-identical.
- Local evidence: crates/create/src/tests.rs::indexed_and_one_bit_images_decode: unchanged, the mask and sample paths still decode.
- Local evidence: crates/engine/src/tests.rs and crates/ui-egui/tests/redact.rs: the compare and redact paths these two loop rewrites touch pass unchanged.
- Local evidence: docs/implementation/build_backlog.py and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/45125320079
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/45125320056
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/45125320062

### B055: Halfwidth Korean keeps its word gaps (GAP-edit.rtl-cjk-editing)

- Status: **complete**; parent(s): GAP-edit.rtl-cjk-editing.
- Acceptance: Korean written in halfwidth Hangul jamo (U+FFA0-U+FFDC) keeps the word gaps its producer drew, so
copied, searched and selected text has its spaces. Full-width precomposed syllables (U+AC00-U+D7AF)
still take the no-space rule on a tight gap, and halfwidth jamo is still CJK for line breaking.
No other script changes.

- Audit: Reached from the upstream comparison at a3d4c3c3: upstream 9d54d7d3 fixed `is_hangul` missing
U+FFA0-U+FFDC, and our tree has no `is_hangul` -- the same defect lived in `is_cjk`, whose
`0xFF00..=0xFFEF` arm covers the whole halfwidth forms block, halfwidth jamo included.

The rule it feeds suppresses a word gap between two CJK glyphs closer than half a line, because
Chinese and Japanese are written without word spaces and a small gap there is letter spacing. Korean
does use word spaces. So Korean set in the halfwidth compatibility block lost every space and its
extracted text came out run together -- silently, and wrong for select, copy and search.

The fix excludes halfwidth jamo from that one rule and leaves the line-breaking use of `is_cjk`
alone. Ported as behaviour rather than as a patch: the upstream helper names do not exist here.

- Ci: passed
- Notes: The first version of the full-width counterpart test proved nothing. It used the `word()` helper,
which gives every glyph a hardcoded 6-unit box whatever advance it is passed, so the "tight" gap came
out at 30 units -- outside `gap < h * 0.5` entirely. It now builds 10-unit boxes 3 apart, inside the
rule, and asserts the space is still suppressed. That test is what keeps this component's fix from
being "stop treating Korean as CJK at all", which the halfwidth test alone would have accepted.

The insert displaced the `#[test]` attribute of `fake_bold_duplicates_are_removed` (it read as a
duplicate of the attribute now above the new test), leaving that function dead code; clippy's
`dead_code` gate caught it on both runners. Both attributes are back, one per test.

The audit job also failed on RUSTSEC-2026-0620 (`curve25519-dalek` 5.0.0, an AVX-512 backend bug,
patched in 5.1.0), filed after the base commit. That backend must be asked for explicitly --
`--cfg curve25519_dalek_backend="avx512"`, `-C target-cpu=native` on an AVX-512 target, or the
nightly `unstable_avx512` cfg -- and this tree sets none of them, so builds take the serial/fiat path
the advisory calls unaffected. Recorded in `deny.toml` with that reasoning rather than hand-bumped,
as with `url` and `rustix` before it: no checksum without network.

One Ubuntu round failed only `view_history_select_all_and_find_options` at
`crates/ui-egui/tests/viewer.rs:123`, the 180-second deadline on the background find worker (that
binary took 181.40 s). It searches Latin document text, which this change cannot reach, and the same
commit passed Windows and the audit job. Retriggered with an empty commit, as was done for 8d3256e.

FreeBSD and Windows ARM64 did not run: both workflows gate on manifest and lockfile paths, and this
component touches neither. That is the gate working, not a skip of a required job.

- Local evidence: crates/render/src/text.rs::halfwidth_hangul_jamo_keeps_its_word_gaps: two halfwidth jamo words 18 units apart keep the space.
- Local evidence: crates/render/src/text.rs::fullwidth_hangul_syllables_drop_a_tight_gap: precomposed syllables 3 units apart still take no space, so the fix is scoped to the compatibility block.
- Local evidence: crates/render/src/text.rs::fake_bold_duplicates_are_removed: runs again after the attribute the insert displaced was restored.
- Local evidence: docs/implementation/build_backlog.py --check and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/46589009081

### B056: Sanitize removes page thumbnails (REC-S01)

- Status: **implemented**; parent(s): REC-S01, REC-S08.
- Acceptance: A page's `/Thumb` -- a picture of the page as it was -- goes with the page's other private data
through both Remove Hidden Information and Sanitize, so a sanitized file no longer shows what had
been removed from a page. Only a page's own entry is swept: elsewhere `/Thumb` is a name a producer
chose and is left alone. Purified text: Sanitize's PrivateData category counts and removes it.

- Audit: Reached from the upstream comparison at 1c13cd68: upstream took page thumbnails out with the
private-data keys (2679cf18, #6749) and our sanitize left them.

Redaction already handled this, and that is why it went unnoticed: `apply` removes `/Thumb` from a
page it redacts (`crates/redact/src/lib.rs:390`). Sanitize is the other path -- the one where
nothing was redacted, so `apply` never runs -- and it removed only `/PieceInfo`. A file cleaned by
Sanitize alone kept a full picture of every page as it was before whatever had been removed.

What the port had to be careful about:
- `/Thumb` is a page entry. Elsewhere it is a name a producer chose (a collection item's field), so
  it is not swept like `/PieceInfo` is: the source of the list is the page tree, not every
  dictionary key of that name.
- The page walk stops at its own limits and does not visit a page outside the tree, which a full
  save still writes when a destination names it. `page_thumbnails` adds every object that says
  `/Type /Page`, and every leaf of a page-tree node that says neither `/Type /Page` nor
  `/Type /Pages`, so a leaf the walk gave up before reaching is still cleaned.
- Count and removal now agree: `scan` counts what `remove_hidden` unlinks. The count is read before
  anything is removed, so a category that reports 4 removes 4.

- Ci: partial
- Notes: The category label said "Private data of other applications" and now also removes thumbnails, so
the label says so and its 15 translations were updated with it. Left unchanged it would have been a
list that under-describes what the button does.

Two tests: the sanitize path (count 4, all thumbs gone, neither marker in a full save) and a
`/Thumb` that is a collection field rather than a picture, which must survive. The second also pins
the "nothing to remove" contract: `remove_hidden` returns `NothingToApply` rather than an empty Ok.

Verified by CI at https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724: the test job passes on Ubuntu with craft-fonts and on Windows, as do
Clippy, rustfmt and the wasm32 check, so the tests above ran and passed. The run as a whole is red
because `Audit dependencies` fails on RUSTSEC-2026-0649 and -0650 (serde_json 1.0.151, published
after main's last green run); this branch changes no dependency. Recorded as implemented, not
complete, until an audit-clean run exists.

- Local evidence: crates/redact/src/tests.rs::sanitize_removes_page_thumbnails: PrivateData counts 4, all thumbnails and /PieceInfo go, neither thumbnail marker survives a full save, a rescan counts 0.
- Local evidence: crates/redact/src/tests.rs::a_thumb_that_is_not_a_page_entry_is_left_alone: a collection schema's Thumb field is untouched and the call reports NothingToApply.
- Local evidence: docs/implementation/build_backlog.py --check and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724

### B057: A comment without text is saved without /Contents (REC-C01)

- Status: **implemented**; parent(s): REC-C01.
- Acceptance: A new comment with no text has no `/Contents` key, and clearing a comment's text removes the key
rather than writing an empty string, so macOS Preview does not mark a highlight as holding a note.
Reading is unchanged: a comment with no key reads back as no text.

- Audit: Reached from the upstream comparison: upstream stopped writing an empty `/Contents` (b026f59f,
#7434). Ours wrote one unconditionally in `base_dict`, which every new comment goes through, and
`set_contents` wrote an empty one when the text was cleared.

The failure is a cross-reader one and easy to miss from inside this app: everything here reads
`/Contents` through a helper that turns a missing key into an empty string, so the app looked
correct. macOS Preview treats the presence of the key -- even empty -- as "this markup has a note"
and draws a note bubble on every highlight. Acrobat omits the key for a highlight without a note.

- Ci: partial
- Notes: Reading needed no change: `Summary.contents` is already `None` when the key is absent, and the test
helper `text()` already returns "" for it, which is why nothing else had to move.

The new test covers both directions (created without text, and cleared after) and asserts the
summary agrees, so a reader that lists comments sees the same thing as the file.

Verified by CI at https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724: the test job passes on Ubuntu with craft-fonts and on Windows (the one red
job is the dependency audit, which B056's note explains).

- Local evidence: crates/annot/src/tests.rs::a_comment_without_text_is_saved_without_contents: a textless highlight has no /Contents, a noted one keeps it, clearing removes it, and summaries agree.
- Local evidence: docs/implementation/build_backlog.py --check and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724

### B058: Drop bookmarks left pointing nowhere by a page delete (REC-P05)

- Status: **implemented**; parent(s): REC-P05.
- Acceptance: Deleting pages takes the bookmarks that only led to them out of the outline, instead of leaving
headings that point nowhere. A bookmark with surviving children stays as the heading for them, and
the removal cascades: a heading whose last child goes with the delete goes too. A bookmark that
never had a destination is not swept by an unrelated delete, and `/Count` is recomputed.

- Audit: Reached from the upstream comparison: upstream dropped the bookmarks of deleted pages (d9926554,
#2902). Ours stripped the destination and left the item, so the outline of a document whose pages had
been deleted filled up with headings that go nowhere.

The port needed two things our outline module did not have -- `tree` (one walk, each item under one
parent) and `unlink_items` (relink around the removed items, fixing a parent whose `/First` or
`/Last` still leads into one it does not own) -- and the cascade in `delete_pages`. Only items that
lost a destination in this call start it, which is what keeps an unrelated delete from sweeping a
bookmark that never had one.

- Ci: partial
- Notes: `deleted_pages_are_not_kept_by_what_points_at_them` asserted the old behaviour in so many words --
it checked that the bookmark was still there with no `/Dest` -- so it now asserts the outline is
empty and the catalog's `/Outlines` went with it. That is the fix, not a test bent to fit.

The cascade is linear: each item counts its remaining children and a removal notifies its one
parent, so no walk is repeated per removal.

Verified by CI at https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724: the test job passes on Ubuntu with craft-fonts and on Windows. That run
also caught two defects here: the tests built their headings with `add_bookmark`, which always
writes a destination, and an emptied outline root was left in the catalog. Both are fixed.

- Local evidence: crates/organize/src/tests.rs::deleting_a_page_drops_bookmarks_that_no_longer_lead_anywhere: a heading keeps its surviving child and its /Count, a leaf that only went to the deleted page is gone.
- Local evidence: crates/organize/src/tests.rs::bookmarks_emptied_by_a_delete_cascade_up: three levels collapse when the only leaf went.
- Local evidence: crates/organize/src/tests.rs::a_bookmark_without_a_destination_survives_an_unrelated_delete: a heading that never had one is left alone.
- Local evidence: crates/organize/src/tests.rs::deleted_pages_are_not_kept_by_what_points_at_them: updated to the new behaviour -- the outline is empty and /Outlines is gone.
- Local evidence: docs/implementation/build_backlog.py --check and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724

### B059: Draw added Greek and Cyrillic text (REC-E03)

- Status: **implemented**; parent(s): REC-E03, GAP-edit.rtl-cjk-editing.
- Acceptance: Added text in Greek or Cyrillic is drawn with the faces bundled with the app instead of being
refused, and copies and searches back to the characters that were typed through `/ToUnicode`. A
mixed line keeps its Latin in the standard font. A character no bundled face covers is still
refused with its name, never saved as `?`.

- Audit: Reached from the upstream comparison: upstream let added text use the bundled Latin face (86db88e6,
#9016). Ours refused anything outside WinAnsiEncoding, so Greek and Cyrillic could not be added at
all -- while the faces shipped with the build draw them, and `text_edit` already uses their Cyrillic
and Greek coverage for existing text (`crates/edit/src/text.rs:791`). The two paths disagreed about
what the same faces can do.

Upstream's route is an embedded Type 0 font. This tree has no composite-font writer -- every `Type0`
here is read, never written -- so the port takes the writer it does have: the Type 3 fallback that
`text_edit` uses for Japanese. It fits: one font per item, glyphs as charprocs, `/ToUnicode` for
copy and search. It is not the same thing as loading a font from disk, which stays a gap
(`docs/added-text-fonts.md`).

- Ci: partial
- Notes: Three things in this port are mine rather than upstream's, and each is a place the port could have
been wrong:

1. `draw` copies the item's fonts into the resources *before* calling `type3_font`, which adds to
   the map it is given. Without handing the page the map again, the font would have been in the
   content stream and missing from `/Resources`: a page that draws nothing.
2. Alignment has to measure the run in the face it is drawn with. Measured with the standard font's
   advances, a centred or right-aligned Greek line sits off its mark -- visible, and not a rounding
   error.
3. Setting the whole line in a Gothic fallback face is wrong for a mixed line. Only the run that
   needs it is substituted, so "Hello Привет" keeps its Latin in the font that was asked for.

The UI said "only Western European characters can be added as text". That became false, so the
warning and its 15 translations now name the character and say it cannot be added *yet*, and the
"Standard fonts; text outside Windows-1252 isn't supported yet" footer says what the app does now.

`type3_font`'s limits are inherited deliberately: 240 unique characters per item and one font per
item. For a paragraph of Greek or Cyrillic that is not a real constraint; for a page of CJK it
eventually would be, and that is a font-subsystem question, not this component's.

Verified by CI at https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724 on Ubuntu with craft-fonts, which is the run that counts: without
`CRAFT_FONTS_DIR` these tests skip themselves, so a green Windows run does not exercise the drawing
path on its own. That run caught four defects here: a CR exempted from the undrawable check, a wrong
assertion about the Type 3 run, a font-map lookup on the wrong object, and a font name parsed from
the colour operator's line.

A second audit pass then found the worst of them, which no test had covered: the warning and the
drawing asked different questions ("does any face exist" versus "does a face cover this character"),
so a character in the wide range that no face covers passed the check and was then drawn as `?` --
the exact failure the check exists to prevent. One predicate (`drawn_by_fallback`) now answers both,
and it takes the item's style exactly as `type3_font` does. The regression test asks the faces which
characters they carry rather than assuming, because the comment above the range asserted full
coverage and that assertion was false.

- Local evidence: crates/edit/src/tests.rs::added_greek_and_cyrillic_are_drawn_and_read_back: Greek and Cyrillic are accepted and every character maps back through the Type 3 /ToUnicode CMap.
- Local evidence: crates/edit/src/tests.rs::a_mixed_line_keeps_its_latin_in_the_standard_font: the Latin run stays a WinAnsi string, only the Cyrillic run is substituted.
- Local evidence: crates/edit/src/tests.rs::added_text_no_face_draws_is_still_refused: a character no face covers is reported and refused, not saved as '?'.
- Local evidence: docs/implementation/build_backlog.py --check and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/47816685724

### B060: Added text in a font the page already embeds (REC-E03)

- Status: **implemented**; parent(s): REC-E03, GAP-edit.rtl-cjk-editing.
- Acceptance: An added text item can name a font resource the page already holds, and is then drawn in that
font's own encoding: hex codes, its real advances for the wrap and the alignment, and its
`/ToUnicode` for copy and search. The name is kept in `/PCAdded` as `/FontResource`, so an item
reopened after a save is still set in the same font. A name the page does not hold, and a
character the named font cannot encode, are both refused with what is missing named -- never drawn
as a `?` and never silently re-set in a standard face. Nothing is added to the page's resources:
the font was already there.

- Audit: This is the third precondition of `docs/added-text-fonts.md`: the named page font resource. It is
much smaller than building a font and has a real use -- an item added in a document's own font
should keep it, and added text can then use a script the page already carries without embedding
anything, since real documents with embedded Cyrillic or CJK text have such a font.

Upstream's `014f2c74` (#4978) is the same idea. Its second half -- a rebuilt Format-text panel with
a font picker, **Load font…** and the installed fonts -- is upstream UI on craft (#8160) and has no
counterpart here, so it is not ported.

The path was chosen by the scope document rather than assumed: path 1 (the bundled faces through
the existing Type 3 writer) is B059, path 2 (writing composite fonts from a user's file) is a font
subsystem this tree has nothing of, and is still unscoped.

- Ci: partial
- Notes: Three things this had to get right:

- The wrap and the alignment use the named font's advances, not Helvetica's. A document font is the
  only thing that knows how wide its glyphs are, and measuring with the wrong one puts a centred
  line off its mark -- the same mistake B059 made with the Type 3 face.
- The text is written as a hex string, not a literal: a composite font's code can be any byte,
  including `(`, `)` and `\`, and a literal would need escaping per byte.
- Validation asks the named font what it can encode, which is a different question from the
  standard-face rules. A space the font does not map is refused with U+0020 named.

The Format-text picker lists the page's own fonts above the standard three, and choosing one sets
the item's `/FontResource`; choosing a standard face clears it. The engine side of that is
`Document::page_fonts`, refreshed where `added` is refreshed -- at open and after every edit -- so
the list follows the document. An earlier revision of this note said a picker would need a cache
because the app holds document bytes; that was wrong: `Editor` keeps a live
`pdfcraft_cos::Document`, and `list_added` already reads it on every edit. No cache was needed.

Auditing the picker found a control that lied. `draw_in_document_font` uses the item's size, colour
and alignment, but bold and italic belong to a standard face: a document font resource is one face,
and there is no bold `/F1` to reach for. With a page font chosen, B and I were live and did
nothing -- worse than before the picker existed, because it was now one click away. They are
disabled while a page font is named, and the UI test asserts it both ways.

CI: ubuntu and windows tests pass, the wasm32 check passes, and rustfmt is clean. The dependency
audit is red on RUSTSEC-2026-0649 and RUSTSEC-2026-0650, both in `serde_json 1.0.151`, which the
workspace pins as `"1"`: they were published after main was last green, so they are not caused by
this change, and they cannot be cleared from here -- the registry hosts are unreachable in this
environment and there is no Rust toolchain to resolve a bump. They need a `cargo update` where
the network is available. The two test failures this job first reported were real and are fixed:
the fixture wrote its `/W` array with a leading `0`, which the parser read as the start of a
two-integer range and skipped, so the widths for the low codes were lost and the refusal named
the wrong character; and one assertion assumed the bundled faces were absent, which is only true
of a build without the `craft-fonts` feature.

- Local evidence: crates/edit/src/tests.rs::added_text_can_be_drawn_in_a_font_the_page_already_has: Greek text with no standard-face glyphs is drawn in the page's Type 0 font, as two-byte hex, the name survives /PCAdded, and the page gains no font resource.
- Local evidence: crates/edit/src/tests.rs::added_text_naming_a_font_the_page_lacks_is_refused: the missing name is in the error.
- Local evidence: crates/edit/src/tests.rs::a_document_font_that_cannot_encode_a_character_is_refused: U+4E2D and the font name are in the error, not drawn as '?'.
- Local evidence: crates/edit/src/tests.rs::added_text_can_be_drawn_in_a_font_the_page_already_has: a space the font does not map is refused with U+0020 and the font named, and the text is not drawn in the page's font unless it is named.
- Local evidence: crates/edit/src/tests.rs::page_font_names_lists_what_the_page_already_embeds: F1, then DocFont and F1.
- Local evidence: crates/ui-egui/tests/content.rs::the_format_panel_offers_the_fonts_the_page_already_has: the picker lists the page's /Helv, choosing it sets /FontResource, and choosing Times clears it.
- Local evidence: docs/implementation/build_backlog.py --check and build_capabilities.py --check: pass; 60 implementation unittests pass.
- CI run: https://github.com/b-lincko/linkco-pdf/actions/runs/48053315204
