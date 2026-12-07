# Custom and Unicode fonts for added text

Added text is drawn in one of the standard 14 faces: Helvetica, Times or Courier
(`Family` in `crates/edit/src/added.rs`). Anything outside Windows-1252 is refused, so
Greek, Cyrillic, Hebrew and CJK cannot be typed into an added text item at all.

Upstream closed this in `014f2c74`, "allow custom and Unicode fonts for added text
(#4978)". This document is the scope for doing the same here. It is deliberately a scope
and not a plan of record: no component is opened against it yet.

## What upstream did

An added text item can name a font resource the page already holds
(`AddedText::font_resource: Option<String>`). `draw` resolves that name in the page's
`/Font` resources, takes the font's own `Metrics`, wraps the text with the real advances
and writes the text as hex strings in that font. The name is kept in `/PCAdded` as
`/FontResource` so the item stays editable across saves, and validation skips the
"can a standard face show this" checks when a resource is named. Bold and italic are
disabled for such an item — the document font decides its own weight.

The commit also rebuilt the Format-text panel to offer the page's fonts, **Load font…**
and the installed fonts. That half is upstream's UI, ported onto its craft framework
(#8160), and there is nothing corresponding to it here.

## The part that is a one-component change

The storage-and-drawing half is well within reach in this tree:

- `AddedText` already lives in one module with `params`/`parse` beside it, and
  `Edit::AddText` carries the whole struct, so a new field does not ripple through the
  engine's edit enum.
- `pdfcraft_fonts::pdf::Metrics` is public and already does the two things needed:
  `from_dict` reads a page font (Type 0/Identity-H included), `encode` maps text to that
  font's codes or returns `None` when the font cannot show a character, and
  `width`/`codes` give the advances for wrapping.
- Both failure modes are already expressible: a name that is not on the page, and a
  character the named font cannot show, are both `EditError::Invalid` with the
  character named.

So: field, `/PCAdded` round-trip, a metrics-driven wrap, a draw path that emits the
item's ink plus hex-encoded text in the named font, and validation that skips the
standard-font checks when a resource is named. Tests can build a page font with a
`ToUnicode` CMap by hand — the pattern already exists in `crates/fonts/src/pdf.rs`
(`composite_fonts_use_to_unicode`) — and assert the extracted text of the saved page.

## The part that is not, and why

**Building a font is a different subsystem.** Loading a `.ttf`/`.otf` the user picked,
subsetting it and writing it into the file requires a Type 0 font with
`/CIDFontType2`, a `/FontDescriptor` with `/FontFile2`, subsets, `/CIDToGIDMap` and a
`/ToUnicode` CMap. Nothing in this tree writes a composite font. Every `Type0` in the
codebase is *read*: `Metrics::from_dict` parses them, and the fixture tests in
`crates/render/src/text.rs` and `crates/redact/src/tests.rs` construct them by hand as
input.

`crates/edit/src/text.rs` does write an embedded font, but it is a Type 3
(`type3_font`): glyphs as charprocs, one-byte codes, capped at `MAX_TYPE3_GLYPHS` (240)
unique characters. That is the right shape for a Japanese *fallback* — a bounded set of
characters for one replacement — and the wrong shape for a font the user chooses, which
would then be capped at 240 distinct characters and duplicated per item.

Two paths out, and they are not equal:

1. **Embedded fonts for added text, using the Type 3 machinery that exists.** No new
   font-writing subsystem. Reuses `type3_font`'s structure (charprocs, `Differences`,
   `/ToUnicode`), reads outlines from the craft-fonts faces already embedded in the
   binary (`ui_cjk_fonts`, `document_arabic_font`, …). Honest limit: only the faces
   built into the app, one Type 3 font per item, and the 240-glyph cap. It answers
   "CJK/Cyrillic/Greek/Hebrew in added text" — the actual complaint in the upstream
   issue — without answering "any font from my disk".
2. **True composite-font writing.** Type 0 + CIDFontType2 + FontFile2 + subsetting.
   This is a font subsystem, not a component, and it needs a real TrueType parser and
   subsetter. It should be scoped on its own if it is wanted.

The gap that matters for the user is the first. The second is a different project.

**Decided (B059, B060).** Path 1 is what B059 does: Greek and Cyrillic added text is drawn from
the bundled faces through the existing Type 3 writer, so it needs no new font subsystem. The named
page font resource is B060 and is now implemented: an item can name a font the page already
embeds, is drawn in that font's own encoding, keeps the name across saves, and is refused rather
than silently re-set in a standard face. Path 2 (writing composite fonts from a file the user
picks) remains unscoped, and is still why "load a font from my disk" is not supported.

## What this means for the node

`GAP-edit.rtl-cjk-editing` stays open either way: this is about *adding* text in other
scripts, not about editing text that is already in the document, which is B055's
neighbourhood and still mostly unbuilt.

## Preconditions for opening a component

- ~~Decide between path 1 and path 2 above.~~ Path 1 was chosen and shipped in B059; path 2
  needs its own design note before anyone starts it.
- ~~Decide whether a named page font resource (`font_resource`) is in scope on its own.~~
  In scope, shipped in B060. Without font *creation* it only becomes reachable once a page
  already holds a suitable embedded font — which is common in real documents (any PDF with
  embedded Cyrillic or CJK text has one) — so it answers "keep this document's font" and
  "add text in a script this page already uses", not "use my own font file".
- Nothing here should be attempted before the panel question is settled: the current
  font picker in `crates/ui-egui/src/content_ui.rs` lists the three families and says
  "Standard fonts; text outside Windows-1252 isn't supported yet". A component that adds
  the field and the drawing path without a way to pick a font would be untestable by a
  user.
