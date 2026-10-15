# Asset Registry — `wireframes/_asset-registry.md`

> App-wide image briefs. One block per image asset the project must produce. Stage 5 (Wireframes) is the **only** stage that mints `AST-XXX`; the assets are produced outside the pipeline (by a person or an image tool) and placed back into the screens at UI Design.
>
> The registry is a **text doc-artifact**, never a binary render. It carries no design tokens: the style contract lives in `Design_Direction.md` §5 imagery and every block cites it.
>
> Scope of this pass: heroes for `FS-001`–`FS-006` (all `source: produced`); `FS-007` composes live data (`source: in-app`, no brief).

## Rules

1. **`AST-XXX` is minted here only** (`AST-001`, sequential). Stable — never renumbered, never recycled.
2. **Aspect ∈ the DD set.** `aspect` MUST be one of the five values declared in `Design_Direction.md` §5 imagery: `3:4 · 4:3 · 16:9 · 9:16 · 1:1`.
3. **The prompt mirrors the style contract.** `prompt` is produce-ready and mirrors `Design_Direction.md` §5 imagery. **Negatives live in the `negative` field, never inline in `prompt`.**
4. **Accessibility is mandatory.** Every block carries concrete `alt` text or the literal `decorative`.
5. **Role comes from Stage 4.** `role` (`evidence` / `illustration`) matches the owning screen's `imagery` sub-line in its `FS-XXX` §3.
6. **Placement is decided here.** Every block carries `placement:` (cover-crop math or aspect-lock with file dimensions) and `blend:` (edge-to-edge or tone-match) — no `full-bleed`/`full-width` without the math.

## Registry

One `##` block per asset, fields top-down in this order (prompt and image-adjacent, copy-friendly):

## AST-001 — Launch face-mark

placed-on: WF-001 §C hero
screen: FS-001
role: illustration
aspect: 1:1
placement: aspect-lock 96×96, file 1200×1200 (1:1)
blend: tone-match #FFF7EF (light) / #171209 (dark)

prompt:
  Minimalist 2D flat vector spot illustration on a solid uniform warm paper
  background #FFF7EF, a single large round friendly face disc in deep pine
  green #235C3E with two cream dot eyes #FFF7EF and one small calm smile arc,
  perfectly centered and upright with crisp geometric precision, centered 2D
  composition with symmetrical geometric balance and generous uniform negative
  space around the perimeter, uniform flat unshaded solid fills throughout
  with crisp vector edges

negative:
  text, letters, numbers, typography, watermark, signature, photorealism,
  3D shading, gradients, shadows, multiple faces, phone bezels, status bars,
  buttons

style source: Design_Direction.md §5 imagery
alt: The product face-mark at first paint, the first hello of the playful direction
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready

## AST-002 — Value-intro floating faces

placed-on: WF-002 §C hero
screen: FS-002
role: evidence
aspect: 4:3
placement: cover-crop 1600×1200 → 350×263, scale 0.22, exact fit, no side crop
blend: tone-match #FFF7EF (light) / #171209 (dark)

prompt:
  Minimalist 2D flat vector spot illustration on a solid uniform warm paper
  background #FFF7EF, five oversized expressive faces in honey amber #F5A623
  and moss green #3F7D5D and dusty blue #4A7FB5 and ember red #B6492B and
  neutral slate #6E7488 with charcoal ink #221A10 facial features, scattered
  playfully across the upper two thirds with generous margins, horizontal 4:3
  layout with balanced side-by-side 2D graphic arrangement and wide even
  left-and-right margins on a strictly flat orthographic 2D plane, uniform
  flat unshaded solid fills throughout with crisp vector edges

negative:
  text, letters, numbers, typography, watermark, photorealism, 3D shading,
  gradients, screen glow, phone bezels, status bars, app background

style source: Design_Direction.md §5 imagery
alt: Faces you will tap to record energy and emotion, shown before any input is requested
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready

## AST-003 — Profile identity figure

placed-on: WF-003 §C hero
screen: FS-003
role: illustration
aspect: 3:4
placement: aspect-lock 180×240, file 1200×1600 (3:4)
blend: tone-match #FFF7EF (light) / #171209 (dark)

prompt:
  Minimalist 2D flat vector spot illustration on a solid uniform warm paper
  background #FFF7EF, one standing figure holding one blank rounded profile
  badge, deep pine green #235C3E figure with charcoal ink #221A10 linework
  and one honey amber #F5A623 accent on the badge, vertical 3:4 layout with
  upper-third figure alignment and generous top and bottom margins, clean flat
  2D hierarchy, uniform flat unshaded solid fills throughout with crisp vector
  edges

negative:
  text, letters, numbers, typography, watermark, faces with realistic features,
  photorealism, 3D shading, gradients, phone bezels, login forms, password fields

style source: Design_Direction.md §5 imagery
alt: A single friendly figure signalling that this profile belongs to one person and no account exists
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready

## AST-004 — Reminder day arc

placed-on: WF-004 §C hero
screen: FS-004
role: illustration
aspect: 16:9
placement: cover-crop 1920×1080 → 350×197, scale 0.18, exact fit, no side crop
blend: tone-match #FFF7EF (light) / #171209 (dark)

prompt:
  Minimalist 2D flat vector spot illustration on a solid uniform warm paper
  background #FFF7EF, one horizontal day arc running from a small sunrise disc
  to a small night crescent with one highlighted moment marker in honey amber
  #F5A623 near the evening third, deep pine green #235C3E arc line with
  charcoal ink #221A10 marker ring, widescreen 16:9 horizontal composition with
  asymmetric rule-of-thirds 2D layout and clean horizontal flow with expansive
  negative space, uniform flat unshaded solid fills throughout with crisp
  vector edges

negative:
  text, letters, numbers, typography, clocks with hands, photorealism,
  3D shading, gradients, alarm bells, calendars

style source: Design_Direction.md §5 imagery
alt: A day arc from morning to night with one highlighted moment, showing that the reminder is a moment not a demand
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready

## AST-005 — Arriving nudge

placed-on: WF-005 §C hero
screen: FS-005
role: evidence
aspect: 1:1
placement: aspect-lock 200×200, file 1200×1200 (1:1)
blend: tone-match #FFF7EF (light) / #171209 (dark)

prompt:
  Minimalist 2D flat vector spot illustration on a solid uniform warm paper
  background #FFF7EF, one small rounded notification bell in honey amber
  #F5A623 with two tiny smiling faces in moss green #3F7D5D and dusty blue
  #4A7FB5 floating beside it and one single thin curved sound-wave arc above
  the bell, centered 2D composition with symmetrical geometric balance and
  generous uniform negative space around the perimeter, uniform flat unshaded
  solid fills throughout with crisp vector edges

negative:
  text, letters, numbers, typography, watermark, photorealism, 3D shading,
  gradients, screen glow, phone bezels, status bars, red alert badges

style source: Design_Direction.md §5 imagery
alt: A notification carrying a friendly face at the chosen hour, proving the nudge before the system asks
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready

## AST-006 — Shield counter

placed-on: WF-006 §C hero
screen: FS-006
role: illustration
aspect: 1:1
placement: aspect-lock 200×200, file 1200×1200 (1:1)
blend: tone-match #FFF7EF (light) / #171209 (dark)

prompt:
  Minimalist 2D flat vector spot illustration on a solid uniform warm paper
  background #FFF7EF, one rounded shield outline in deep pine green #235C3E
  holding three anonymous vertical tally marks in charcoal ink #221A10,
  centered 2D composition with symmetrical geometric balance and generous
  uniform negative space around the perimeter, uniform flat unshaded solid
  fills throughout with crisp vector edges

negative:
  text, letters, numbers, typography, eyes, locks, keys, photorealism,
  3D shading, gradients, charts, graphs, percentages

style source: Design_Direction.md §5 imagery
alt: A shield around an anonymous counter, showing that counting happens without watching
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready

**Status values**: `planned` → `prompt-ready` → `generated` → `placed`.

**File Version**: 2.1 (block format + placement/blend)
**Maintainer**: Designer (cross-stage assets)
