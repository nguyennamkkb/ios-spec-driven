---
spec: 02-design-direction
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 00-market@X.Y
updated: YYYY-MM-DD
---

<!-- Drop the `00-market@X.Y` line when 01-prd says `market: skipped`; delete this comment. -->

# Design Direction · <App name>

## 1. Brand spirit

| Quality | Not | Serves |
|---|---|---|
| <calm> | <dull> | PER-01 |

## 2. Visual positioning

### Competitors

| Competitor | Visual language | Weakness we answer (from reviews) | Gap |
|---|---|---|---|
| | | <cite MKT, or `Assumption:` when market is skipped> | |

### Proposed directions

1. **<Direction A name>** — <description> · Fits: PER-.. · Risk: … · On other targets: …
2. **<Direction B name>** — …

**Chosen direction:** <name> — chosen by the user on YYYY-MM-DD. <note if blended>

## 3. Design principles

### DD-01 · <principle name>
Trace: PER-01
Status: active

**Arbitration:** When … competes with …, … wins.

- Do: <concrete example>
- Don't: <concrete example>

## 4. Design tokens

### Color

### TOK-01 · color.surface.primary
Trace: DD-01
Status: active

- Role:
- Not for:
- Value: drawing agent proposes per DD-01 (not confirmed)

### Typography

### Spacing and corner radius

### Material and elevation

### Icons

## 5. Motion and feedback

- When things move:
- When things stay still:
- Haptics per action: <reference haptic TOKs>
- With Reduce Motion on:

## 6. Accessibility

- Dynamic Type: supported up to <…>; at large sizes <…>
- Minimum contrast: <…>
- Dark mode: <…>
- VoiceOver: <labelling principle>

## 7. Platform targets

<!-- Fill only when 01-prd `targets:` declares optional targets: one subsection per target.
Delete this section's body and write `iPhone only.` when targets is just iphone — the heading itself stays. -->

### <Watch | Widget | Extension: type>

- DDs that apply: DD-01, …
- DDs overridden: DD-0x — <how and why on this target>

### TOK-NN · <watch.type.glance>
Trace: DD-0x
Status: active

- Role:
- Not for:
- Value: drawing agent proposes per DD-0x (not confirmed)

## Open questions

-

## Self-check

- ⬜ The user chose a direction (recorded in section 2)
- ⬜ Visual positioning cites MKT / competitor weaknesses, or is marked `Assumption:` when market is skipped
- ⬜ Every `DD` has `Trace:`, an arbitration sentence, Do and Don't
- ⬜ Every `TOK` has a `Trace:` to a DD and a semantic name
- ⬜ No concrete value the user has not confirmed
- ⬜ Dynamic Type, dark mode, Reduce Motion and contrast are covered
- ⬜ No specific screen is described
- ⬜ No vague words without evidence
- ⬜ (optional targets only) Each optional target has a subsection stating which DDs apply or are overridden
- ⬜ (optional targets only) Every target-specific `TOK` traces a DD; watch/widget tokens cover small-size legibility and tinted/accented rendering

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
