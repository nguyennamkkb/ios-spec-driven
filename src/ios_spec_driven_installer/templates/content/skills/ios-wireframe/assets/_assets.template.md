---
spec: 04-wireframes/_assets
version: 0.1
status: draft
built_from:
  - 02-design-direction@X.Y
updated: YYYY-MM-DD
---

# Image assets · <App name>

## How to use

1. Generate the anchor asset first (`Anchor image` below), lock it, then attach it as the style reference for every other asset.
2. For each asset, copy **only the text inside its boxes**:
   - ```` ```prompt ```` box → the generator's prompt field (light appearance).
   - ```` ```prompt-dark ```` box → a second run for the dark variant, when there is one.
   - ```` ```negative ```` box → the generator's negative field; if it has none, leave it out (the prompt is already affirmative).
3. Set the generator from the asset's lines, never from the prompt: aspect = `Aspect:`, output size = the generate size in `Size:`, reference = the anchor image, transparent output = <on, when the generator has the setting | off: remove the solid Ground afterwards>. The prompt paints a solid Ground hex; transparency is only ever this setting.
4. Check each result before saving it: the ground is the Ground hex or real transparency (no painted checkerboard), no shadow or reflection, light and dark share the same shapes.
5. Export PNG (HEIC/JPEG only for photographs — JPEG has no transparency) at @2x/@3x from `Size:`, name files `ast-NN-<name>@3x.png` / `@2x` (`-dark` for the dark variant) and move `Production:` to `generated`, then `placed`.

## Style anchor

<!-- Written once with the generating-oneshot-image-prompts skill (Series mode). Medium, style and character come from
     `02-design-direction.md` § 4 `### Imagery palette`; hex values only from that palette (user-confirmed).
     The style block is already inside every prompt below — never paste it separately. -->

- Medium: <2D flat vector | 3D render | photography> — one medium for the whole set
- Style block: <fixed sentence pasted into every prompt: line weight, shading, lighting direction, camera angle>
- Palette: Ground <#RRGGBB> · Dark ground <#RRGGBB> · Ink <#RRGGBB> · Accent <#RRGGBB>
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
Variants: light, dark
Production: planned
Status: active

**Prompt — copy into the generator (light):**

```prompt
<style block verbatim> <subject in pictorial nouns> <arrangement> <framing for the aspect>, on a solid uniform background #RRGGBB (Ground), <each colour as palette hex>
```

**Prompt — copy into the generator (dark variant):**

```prompt-dark
<same prompt; background #RRGGBB (Dark ground) and any colour that changes in dark>
```

**Negative — copy into the negative field:**

```negative
text, letters, numbers, logos, watermark, UI, buttons, device frame
```

## Self-check

- ⬜ The style anchor is filled once; its medium, style and character match the design direction
- ⬜ Every image slot in `04-wireframes/` cites an `AST` here; every `AST` is placed on a real screen
- ⬜ Every `AST` has role, placement, aspect, size in pt and @2x/@3x px, safe zone, alt or `decorative`, variants, production state
- ⬜ Every `AST` has a ```` ```prompt ```` and a ```` ```negative ```` box, plus ```` ```prompt-dark ```` when Variants lists dark; each box holds only copy-ready text
- ⬜ Every hex value comes from the confirmed Imagery palette; every prompt names the Ground hex, every dark prompt the Dark ground hex
- ⬜ No box asks for transparency in words; transparency is a generator setting in How to use
- ⬜ No text, letters or UI inside any image; meaning never depends on the image alone
- ⬜ Full-bleed assets keep the subject inside the safe zone and leave the text/CTA zone empty

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
