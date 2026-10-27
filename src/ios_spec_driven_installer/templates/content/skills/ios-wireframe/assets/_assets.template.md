---
spec: 04-wireframes/_assets
version: 0.1
status: draft
built_from:
  - 02-design-direction@X.Y
updated: YYYY-MM-DD
---

# Image assets · <App name>

<!-- One section per image, in order. Under each heading: `Source:` then the spec line `<aspect> · <size> · SCR-NN`.
     Source: figma <node id> — art that exists in Figma, exported with export_assets; aspect is its own W:H; no prompt.
     Source: generated — art made from the prompt; copy only the text inside the boxes. The first generated asset is
     the style reference for the rest. Hex values only from 02-design-direction.md `### Imagery palette`; the
     background is always the solid Ground hex. Once placed in Figma, its node is the asset's home. -->

## AST-01 · <asset exported from Figma>
Source: figma <node id>
<W:H> · <W × H pt (@3x W × H px)> · SCR-NN

## AST-02 · <asset to generate>
Source: generated
<aspect> · <W × H pt (@3x W × H px)> · SCR-NN

```prompt
<style block> <subject in pictorial nouns> <arrangement> <framing for the aspect>, on a solid uniform background #RRGGBB, <each colour as palette hex>
```

```negative
text, letters, numbers, logos, watermark, UI, buttons, device frame, shadow, reflection, checkerboard pattern
```

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
