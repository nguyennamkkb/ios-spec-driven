---
spec: 04-wireframes/WF-SCR-00-splash
version: 0.2
status: review
built_from:
  - 02-design-direction@1.0
  - 03-screens/SCR-00-splash@0.1
updated: 2026-10-23
---

# WF-SCR-00 · Wireframe Splash
Trace: SCR-00, DD-01, DD-02, DD-04
Status: active

## References

- Screen: SCR-00 — show the brand while the app starts
- Surface: iphone
- Governing principles: DD-01 (nothing filled but the poster) · DD-02 (one message) · DD-04 (only the starting ring moves)
- Informed-by: #GROUPING`

## Layout regions

1. **poster** — the whole frame, edge to edge, behind everything.
2. **wordmark block** — centred horizontally, upper third: wordmark, then the promise one line below.
3. **starting ring** — centred horizontally, above the home indicator, its own layer.
4. **system decor** — status bar at the top, home indicator at the bottom; both are decoration and carry no product content.

## Content slots

- `wordmark` · text · source: the product name · "DUOMOOD" · type `TOK-28` · colour `TOK-04` · never truncates.
- `promise` · text · source: the product promise · "Know why today felt heavy." · type `TOK-29` · colour `TOK-04` · wraps to at most two lines.
- `poster art` · image · AST-224 · surface: launch-mark · fills the poster region, cropped by all four edges; the type sits on its calm area.
- `starting ring` · control state · source: start-up pending · drawn only after the first 300 ms · ink `TOK-09` half-arc over an 18 % ink ring · never a percentage.

## Interactions

- No tap target on the frame; a tap does nothing.
- The frame leaves by itself when start-up finishes: to `SCR-01` on a first run, to `SCR-09` on a returning launch.
- Reduce Motion: the ring is static.

## States

- The default state — poster, wordmark, promise, ring — is the only state this frame has; there is no empty, loading or error variant of a splash.
- The dark and light themes share this layout; only the poster's own colours change, and the art is the same asset.

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | `SCR-00 · Splash (Retro Dark)` | default, dark | — |
| 2 | `SCR-00 · Splash (Retro Light)` | light theme | the same regions and slots on the light palette |

## Adaptivity

- Largest text: the promise wraps to two lines; the wordmark and the ring keep their position and their distance from each other.
- The poster crops, never letterboxes: it stays full-bleed on every iPhone size.
- Landscape is not supported on this frame; the app launches in portrait.

## Direction check

- Governing principles: DD-01, DD-02, DD-04.
- Tokens used: `TOK-01`, `TOK-04`, `TOK-28`, `TOK-29`, `TOK-70`.
- Vocabulary: PRD §8 words only — the promise uses "heavy" and names no level.
- Informed-by: #GROUPING`.

## Self-check

- ✅ Every region and slot traces to SCR-00 or a DD
- ✅ The image slot names AST-224 and the surface code
- ✅ No colour value, size or coordinate appears in this file
- ✅ Both themes are covered by one layout
- ✅ The frame has no interactive element and no dead end: it always hands over

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | CR-13: wireframe written from the two splash frames in the Figma build | WF-SCR-00, SCR-00 |
