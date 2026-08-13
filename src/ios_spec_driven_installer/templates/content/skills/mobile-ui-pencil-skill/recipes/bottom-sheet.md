# Recipe: Bottom Sheet

## Structure

```text
Sheet [vertical]
├── Grabber [fit]
├── Header [fit]
├── ContentRegion [fill or fit]
└── OptionalActionRegion [fit]
```

## Rules

- Sheet corners/surface define the container; do not wrap every internal section in another card.
- Content determines whether the sheet is intrinsic-height or scrollable.
- ActionRegion remains visible if product intent requires persistent confirmation.
- Ensure drag/close affordances are clear.
- Respect keyboard behavior for inputs.

## Review

Check:

```text
sheet height
content clipping
scroll ownership
bottom inset
keyboard collision
persistent action visibility
```
