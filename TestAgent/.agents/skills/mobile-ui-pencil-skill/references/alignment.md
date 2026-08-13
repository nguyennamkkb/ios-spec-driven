# Alignment

Alignment should be encoded as a relationship, not guessed by eye.

## Establish strong edges

Most mobile screens benefit from a small number of clear alignment lines:

```text
root leading edge
root trailing edge
section title leading edge
content/card inner leading edge
trailing action edge
```

Avoid many slightly different left margins.

## Trailing alignment

For a row with content and a trailing action:

```text
Row [horizontal]
├── LeadingContent [fill]
└── TrailingAction [fit]
```

For title and value:

```text
Row
├── Label [fill]
└── Value [fit]
```

## Center alignment

Use true parent centering for content that must be visually centered.

Do not fake center by inserting arbitrary spacer widths.

## Optical alignment

Geometry is necessary but not always sufficient.

After geometric alignment passes, visually inspect:

- icons with uneven intrinsic shapes
- circular symbols
- text next to chevrons
- asymmetric illustrations

Allow small optical corrections only after the structural layout is correct.

## Baseline thinking

When text styles differ in one horizontal row, prefer alignment that preserves perceived baseline consistency where supported.

## Misalignment smells

Review when you see:

- 16, 17, 15, 18 px left edges in adjacent sections
- trailing icons with different right edges
- titles centered relative to screen while leading/trailing actions make the bar visually unbalanced
- nested containers adding accidental extra padding
