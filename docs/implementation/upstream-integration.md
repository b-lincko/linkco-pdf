# Upstream integration: starting inventory

This is an integration worklist, not a claim of feature parity. The comparison is pinned to
our `59310a5a220b77356200ab095e941e0722aac1b1` and upstream
[`f2e22ce763718fa69297d8e0c622a63b1c76ea1c`](https://github.com/storytold/pdfcraft/commit/f2e22ce763718fa69297d8e0c622a63b1c76ea1c).
The previous upstream survey ended at `86730ed1`; the upstream branch continues to move.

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

- **Image export filter-chain limit — partial port, awaiting Rust tests.** Upstream commit
  [`c84e1295`](https://github.com/storytold/pdfcraft/commit/c84e1295) rejects excessively long
  image filter chains before processing them. Our image export code has a different structure;
  its main-image path now rejects a direct `/Filter` array longer than the existing decoder limit
  before constructing the filter vector. A regression test covers a single JPEG filter and two
  oversized arrays. This does not port upstream's indirect-filter/parameter normalization, nor
  does it claim to protect mask streams or other decoding paths. Test and audit those separately.

## Remaining work

1. Inventory upstream changes by functional surface, distinguishing local implementations from
   actual gaps and tracking dependencies and behavior changes at the pinned revision.
2. Port compatible changes in reviewable batches, preserving the branch's existing features and
   carrying over relevant upstream regression tests and attribution.
3. For each batch, audit failure paths and run relevant Rust tests and platform CI. Resolve the
   existing dependency-audit failure separately; do not mark a batch fully verified while it fails.
4. Recompare against the pinned upstream tree after the batches. Newer upstream commits require a
   separate refresh; the tree comparison alone cannot establish behavioral parity.
