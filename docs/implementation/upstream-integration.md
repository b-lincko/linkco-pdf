# Upstream integration: starting inventory

This is an integration worklist, not a claim of feature parity. The comparison is pinned to
our `59310a5a220b77356200ab095e941e0722aac1b1` and upstream
[`f2e22ce763718fa69297d8e0c622a63b1c76ea1c`](https://github.com/storytold/pdfcraft/commit/f2e22ce763718fa69297d8e0c622a63b1c76ea1c).
The previous upstream survey ended at `86730ed1`; the upstream branch continues to move.

## Refresh after PR #12

The branch was fast-forwarded to merge commit `419bc244700700b18e72d7d3f21f6d1bb8a85056`.
Upstream `main` was refreshed at `f011075313f596862085764cbcdf9438df7f3ae2` (182 commits
beyond the prior pin). Its tree differs from the merged local tree in 2,113 paths; this is not a
count of missing features. Its Rust 1.95 workspace and craft-libs facade differ substantially from
our 1.90 workspace. The prior inventory below remains pinned to `f2e22ce`, not the refreshed head.
Blind replacement or an unreviewed wholesale merge would risk losing fork-specific functionality;
the requested complete integration remains in progress.

## Scale and constraints

A direct tree comparison reports 2,108 changed paths, with 627,117 inserted and 264,333
deleted text lines. These are **tree differences**, not a list of independently missing features:
renames, our own changes and code already reimplemented locally all count. The comparison includes
1,230 additions and 495 deletions relative to our tree; blindly replacing our tree would discard
local work.

Upstream has four crate directories absent here: `audit` (detects faux redactions), `prc-render`
(CPU rendering of PRC 3D models), `oracle` (external-test tooling) and `testkit` (test support).
These are directory-level findings, not proof that every associated feature is absent locally.
Upstream's workspace reports Rust 1.95 and uses a newer craft-libs revision and a facade, whereas
our workspace reports Rust 1.90 and pins a different craft-libs revision. Cross-crate API and
dependency changes must therefore be reviewed along with each port.

## First batch

- **Image export filter-chain limit — partial port.** Linux and Windows tests and wasm32 check
  passed in [CI run 49543962984](https://github.com/b-lincko/linkco-pdf/actions/runs/49543962984);
  the dependency audit failed. Upstream commit
  [`c84e1295`](https://github.com/storytold/pdfcraft/commit/c84e1295) rejects excessively long
  image filter chains before processing them. Our image export code has a different structure;
  its main-image path now rejects a direct `/Filter` array longer than the existing decoder limit
  before constructing the filter vector. A regression test covers a single JPEG filter and two
  oversized arrays. Referenced soft and stencil mask streams are now checked as well; an oversized
  mask is refused rather than silently discarded, which could reveal pixels intended to be hidden.
  Mask tests are awaiting CI. This does not port upstream's indirect-filter/parameter normalization
  or protect unrelated decoding paths; test and audit those separately.
- **Layer visibility automation — implemented.** Linux and Windows tests and wasm32 passed in
  [CI run 49562867500](https://github.com/b-lincko/linkco-pdf/actions/runs/49562867500). Adapted upstream's
  `layer_set` tool and rendering fixture from the pinned revision. It selects by name (including
  duplicates) or 1-based index, changes the session view without modifying the PDF, and rebuilds
  the automation renderer with the current layer overrides. Schema version is 1.5. The tool is
  non-destructive but not read-only because it changes session state. An end-to-end test covers
  render changes, invalid inputs and document cleanliness. CI run 49555846572 found that the
  existing command-registry test did not account for the Layers panel's unregistered eye toggle;
  the test exemption was corrected and passed on the rerun. Text extraction currently uses the working file
  rather than layer-aware display data; this port does not change that behavior.
- **Filter parameter allocation — implemented.** Linux and Windows tests and wasm32 passed in
  [CI run 49562867500](https://github.com/b-lincko/linkco-pdf/actions/runs/49562867500). `Stream::filters` now
  looks up only the `/DecodeParms` entry corresponding to each filter, instead of allocating a
  vector proportional to the entire parameters array. This follows the bounded-parameter goal
  behind upstream's image extraction hardening, while retaining this branch's existing direct-object
  behavior. Tests cover extra parameters, a skipped `/Crypt` entry, a single dictionary and no
  filters. The filter names array is still collected and indirect parameters remain unsupported;
  this is not a full port of upstream's stream normalization.
- **Bounded automation text cache — implemented.** Linux and Windows tests, wasm32 and the
  dependency audit passed in [CI run 49726006089](https://github.com/b-lincko/linkco-pdf/actions/runs/49726006089). Adapted upstream's
  session-wide least-recently-used cache: retained page text is limited by an estimated 64 MiB
  and 4,096 pages; oversized entries bypass the cache, and a weak document-version reference
  prevents the cache from retaining obsolete PDF bytes. Active requests keep their own page
  references so eviction cannot lose results. Upstream cache tests and an integration-level
  cache-bypass test are included. The budget covers retained cache estimates, not transient
  extraction allocations or text still held by an active call.
- **Paginated text search — partial port, awaiting Rust CI.** `text_find` processes pages in
  bounded batches and returns `complete` and a `next` cursor when matches exceed the requested
  limit. `start_page`, `skip`, and `stop_at_limit` support resumption, and the renderer no longer
  retains skipped or excess match ranges. The stop-early mode reads one page at a time. Existing
  extraction failures are reported as bounded per-page warnings and are not cached, leaving
  `complete` false. This does not bound the flattened text of an individual page. Match text is clipped to 64 KiB at
  a UTF-8 boundary and total returned match text to 8 MiB, with `text_truncated` and a continuation
  cursor respectively. These budgets do not cover match rectangles or transient allocations.
  Cursor validity assumes the document and query are unchanged between calls. Schema version is 1.7;
  warning behavior is awaiting Rust CI.
- **Separate conversion no-clobber publication — implemented, awaiting Rust tests.** Adapted the
  no-replace behavior from upstream commit [149ede00](https://github.com/storytold/pdfcraft/commit/149ede00).
  Converted bytes are staged and flushed, then linked atomically to the first free output name;
  existing files, dangling symlinks and names claimed concurrently are not replaced. Existing output
  limits and accounting still apply. Filesystems without hard-link support return an error rather than
  silently falling back to overwrite. Tests cover concurrent writers, dangling symlinks, the output
  budget and the end-to-end conversion tool. This does not address directory replacement races or
  change publication behavior for other batch tools.

## Remaining work

1. Inventory upstream changes by functional surface, distinguishing local implementations from
   actual gaps and tracking dependencies and behavior changes at the pinned revision.
2. Port compatible changes in reviewable batches, preserving the branch's existing features and
   carrying over relevant upstream regression tests and attribution.
3. For each batch, audit failure paths and run relevant Rust tests and platform CI. Resolve the
   dependency-audit failure separately; do not mark a batch fully verified while it fails. The
   [first integration run](https://github.com/b-lincko/linkco-pdf/actions/runs/49543962984)
   reports advisories for `serde_json` and P-521 signing dependencies, including private-key
   disclosure advisories. This branch's `crates/sign/src/keys.rs` supports P-521 verification but
   does not sign with P-521 keys; update affected dependencies and verify the complete build and
   tests regardless. Do not silence advisories to make CI green.
4. Recompare against the pinned upstream tree after the batches. Newer upstream commits require a
   separate refresh; the tree comparison alone cannot establish behavioral parity.

### Dependency-audit remediation in progress

The lockfile adopts the pinned upstream's `serde_json` 1.0.157, `p521` 0.14.1, `ecdsa` 0.17.1,
`elliptic-curve` 0.14.3, `crypto-bigint` 0.7.11, `ctutils` 0.4.8 and `async-executor` 1.14.1.
Their checksums and non-yanked status were checked against the crates.io index, and their locked
package dependency names match upstream. The lockfile was edited without local Cargo because no Rust
installation is available. [CI run 49561507728](https://github.com/b-lincko/linkco-pdf/actions/runs/49561507728)
validated the locked resolution and passed dependency audit and wasm32, but Clippy found a deprecated
`crypto-bigint` method in Brainpool verification. Its replacement passed Linux and Windows Clippy
and tests, wasm32 and the dependency audit in [CI run 49562867500](https://github.com/b-lincko/linkco-pdf/actions/runs/49562867500).

## Automation tool-name inventory

At the pinned revisions, the literal `t("name", ...)` definitions in `crates/automation/src/tools.rs` contain 152 local names and 233 upstream names: 89 upstream-only names and 8 local-only names. This is a name comparison, not an audit of behavior or schemas; an absent tool name does not establish that its underlying feature is absent, and a shared name does not establish parity.

- **accessibility**: `accessibility_autotag_apply`, `accessibility_autotag_form_fields`, `accessibility_autotag_preview`, `accessibility_find_untagged`, `accessibility_layout_table_to_blocks`, `accessibility_mark_tag_artifact`, `accessibility_mark_untagged_artifact`, `accessibility_move_tag`, `accessibility_review_html`, `accessibility_review_load`, `accessibility_review_record`, `accessibility_review_save`, `accessibility_set_tag_property`, `accessibility_tag_content`, `accessibility_tags`
- **attachment**: `attachment_add`, `attachment_delete`, `attachment_edit`
- **bookmark**: `bookmark_copy`, `bookmark_export`, `bookmark_from_text_styles`, `bookmark_import`, `bookmark_set_style`, `bookmark_suggest`
- **comment**: `comment_popup`
- **comments**: `comments_copy`, `comments_paste`
- **content**: `content_copy`
- **doc**: `doc_audit_redactions`, `doc_backdrops`, `doc_batch`, `doc_bates_multi`, `doc_convert_colours`, `doc_convert_spots`, `doc_fix_hairlines`, `doc_header_footers`, `doc_printer_marks`, `doc_rename`, `doc_rename_ink`
- **form**: `form_add_field_table`, `form_calculation_order`, `form_copy_field`, `form_focus`
- **image**: `image_hit`
- **js**: `js_advance`, `js_event`, `js_page`
- **layer**: `layer_set`
- **link**: `link_open`, `link_run_javascript`
- **measure**: `measure_angle`, `measure_diameter`, `measure_group_add`, `measure_group_assign`, `measure_group_delete`, `measure_group_rename`, `measure_groups`, `measure_radius`
- **model**: `model_add`, `model_render`
- **object**: `object_copy`, `object_paste`
- **ocr**: `ocr_dictionary`, `ocr_engines`, `ocr_models`, `ocr_review_apply`, `ocr_words`
- **page**: `page_enhance_camera`, `page_enhance_scan`, `page_template_set_hidden`, `page_template_spawn`, `page_templates`, `page_transition_set`
- **print**: `print_color_profiles`, `print_inks`, `print_readiness`
- **printer**: `printer_papers`
- **standards**: `standards_remove_id`
- **text**: `text_edit_layout`, `text_font_files`, `text_font_import`, `text_fonts`, `text_prepare`, `text_replace`, `text_script`, `text_styles`, `text_word_count`
- **view**: `view_reading_colors`
- **xfa**: `xfa_to_static`

Local-only names that a replacement must preserve or deliberately migrate: `batch_expand`, `batch_plan`, `form_completion`, `form_regenerate_appearances`, `form_run_button`, `limits_status`, `policy_status`, `redact_list`.
