---
spec: 04-wireframes/_assets
version: 0.1
status: draft
built_from:
  - 02-design-direction@X.Y
updated: YYYY-MM-DD
---

# Image assets · <App name>

## Style anchor

<!-- Written once with the generating-oneshot-image-prompts skill (Series mode) and pasted verbatim into every prompt below.
     Hex values only from `02-design-direction.md` § 4 `### Imagery palette` (user-confirmed). -->

- Medium: <2D flat vector | 3D render | photography> — one medium for the whole set
- Style block: <fixed sentence pasted into every prompt: line weight, shading, lighting direction, camera angle>
- Palette: <#RRGGBB ground> · <#RRGGBB ink> · <#RRGGBB accent>
- Character sheet: <recurring figure or object, if any — same descriptors in every prompt>
- Anchor image: <the first generated asset every later one references, e.g. AST-01>
- Generator: <tool and the reference feature used to keep the set consistent>

## Assets

### AST-01 · <asset name>
Trace: SCR-NN, TOK-NN
Placed-on: SCR-NN (WF-SCR-NN-<slug> slot <slot name>)
Role: hero
Placement: full-bleed
Aspect: 9:19.5
Size: 402 × 874 pt reference · @2x 804 × 1748 px · @3x 1206 × 2622 px · generate at ≥ @3x, export @2x/@3x
Safe-zone: <where the subject sits; which area stays empty for text/CTA; Dynamic Island and home indicator clear>
Alt: <what the image shows, for VoiceOver — or `decorative`>
Prompt: <one self-contained prompt: style block + subject + arrangement + framing for the aspect + palette hex>
Negative: <text, letters, numbers, logos, watermark, UI, device frame, …>
Variants: light, dark
Production: planned
Status: active

## Self-check

- ⬜ The style anchor is filled once and every prompt pastes its style block verbatim
- ⬜ Every image slot in `04-wireframes/` cites an `AST` here; every `AST` is placed on a real screen
- ⬜ Every `AST` has role, placement, aspect, size in pt and @2x/@3x px, safe zone, alt or `decorative`, prompt, negative, variants, production state
- ⬜ Every hex value comes from the confirmed Imagery palette
- ⬜ No text, letters or UI inside any image; meaning never depends on the image alone
- ⬜ Full-bleed assets keep the subject inside the safe zone and leave the text/CTA zone empty

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
