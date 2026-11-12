---
spec: 02-components
version: 0.1
status: draft
built_from:
  - 02-design-direction@X.Y
updated: YYYY-MM-DD
---

# Components · <App name>

<!-- One CMP per component set on the 02 · Components page of the Figma file. The name matches the set's name
     (`CMP-NN <Name>`); the node id is the set's id. Screens and wireframes cite CMP IDs instead of re-describing a block. -->

## Components

### CMP-01 · <Name>
Trace: DD-01, TOK-01
Status: active
Figma: <node id of the component set>

- Purpose: <what it is for, in one line>
- Variants: State = rest | pressed | disabled · Size = <…>
- Tokens: <TOK names it binds: colour, type, spacing, radius>
- Accessibility: <`screen-reader` label pattern, traits, minimum target 44 px, behaviour at the `largest-text` size>
- Not for: <where another component must be used instead>
- Used at: <node ids of instances on the drawn screens>

## Self-check

- ⬜ Every component set in Figma has one `CMP`, and every `CMP` names its set's node id
- ⬜ Variant properties are only `State`, `Size`; appearance comes from the variable mode
- ⬜ Every `CMP` traces a `DD` or the `TOK`s it binds, and binds tokens only (no raw value in Figma)
- ⬜ Accessibility stated: label, traits, 44 px target, largest `text-scaling` behaviour

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
