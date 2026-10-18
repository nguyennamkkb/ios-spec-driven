# Composition

How a picture sits with text and controls, and how to compose for a frame the generator cannot produce.

## 1. Zones

Every slot with text has three zones, written into the wireframe slot and, as geometry, into the prompt:

- **Text zone** — where title, body, price and buttons sit. Plain ground or a calm, even field; low detail; the contrast target is ≥ 4.5:1 for body text and ≥ 3:1 for large titles (WCAG 1.4.3), measured on the worst pixel, with room for the text to grow at large Dynamic Type sizes.
- **Subject zone** — where the concept lives; never under a control.
- **Bleed or crop edges** — the edges the art touches or crosses, so the slot reads as a window rather than a sticker.

Typical splits: banner left 55–60 % text / right 40–45 % art; hero top 55 % art / bottom 45 % text; header art fading into the lower 30 % where the greeting sits.

## 2. Final-frame composition

Generators offer a few ratios (Gemini image: 1:1, 3:4, 4:3, 9:16, 16:9). When the slot is wider than 16:9 or taller than 9:16, generate the nearest ratio and crop — and compose for the crop from the start:

- **Wider slot** (e.g. a 5:2 banner from 16:9): only `(16/9) ÷ (slot ratio)` of the height survives — 71 % for 5:2, 59 % for 3:1. Write it into the prompt: "every element sits inside the middle 70 percent of the height; the top and bottom 15 percent are plain field". Abstract fields (aurora, gradients) survive any crop.
- **Taller slot** (e.g. 9:19.5 from 9:16): only `(slot ratio) ÷ (9/16)` of the width survives — 82 %. Keep the subject inside the middle 80 % of the width.
- Record the generation ratio and the crop in the asset's prompt notes so the set can be regenerated.

Tested 2026-10-19: a 16:9 scene cropped to 5:2 lost the top of a garland and pushed a book into the text column; an abstract aurora cropped cleanly.

## 3. Fades and grounds

- A hero or header that ends in text fades into the page `Ground` over its last 20–30 %: paint the bottom of the art as plain `Ground` in the prompt, or apply a native gradient mask (more precise, works with Dynamic Type growth).
- Dark premium fields (charcoal, deep tonal) read on both light and dark appearances; a white-ground illustration on a dark screen needs its ground removed (PNG with alpha) or a native card behind it.

## 4. Layers

- **Generated**: the pictorial layer(s) only — one asset per independently placed picture (each portrait of a collage, each tile object, each badge).
- **Native**: text, prices, numbers, buttons, chips, bubbles, badges, flags, masks (circles, capsules, corner radius), blurs, gradient fades, confetti, sparkles that move, parallax.
- A slot that mixes them lists both in the wireframe; `_assets.md` holds only the generated layers.

## 5. Motion over stills

Stills become alive with native motion: a slow parallax between the field and the subject, sparkles drifting, a lantern lighting on success, the header crossfading at the hour. Every motion has a Reduce Motion fallback (a crossfade or nothing). Animated images (GIF, video) are rarely worth their weight on these surfaces.

## 6. Checking

Run `scripts/measure_coverage.py` on every generated file — the raw image, before any text is placed on it (drawn text would be measured as art):
- `--ground` and `--target` for ground colour and coverage, `--fit` to repair under-filled art on a solid ground, `--bleed` for full-bleed or edge-cut art;
- `--text-zone x,y,w,h --text-color '#hex'` (fractions of the frame) for the worst-case contrast under the text.

Measure the raw image; judge the look on a composite mock (the image cropped to the slot with the real title and button placed by code at the slot's size) — that is what the user will see.
