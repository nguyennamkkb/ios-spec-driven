# Layout Grammar

This is the core translation layer from human UI intent to a robust layout tree.

## Fundamental container types

### Vertical flow

Use when siblings form a top-to-bottom sequence.

```text
Frame
layout: vertical
```

### Horizontal flow

Use for rows, toolbars, nav bars, chips, icon-label structures.

```text
Frame
layout: horizontal
```

### Overlay

Use only when elements intentionally overlap.

Examples:

- badge over avatar
- floating close button
- annotation over media
- decorative artwork

## Dimension grammar

Every important width and height must be classified.

### FIXED

Use when visual size is intentionally constant.

Examples:

- icon visual size
- avatar diameter
- compact toolbar height
- thumbnail ratio-derived height

### FIT

Use when the container should hug content.

Examples:

- chips
- badges
- labels
- lightweight buttons where project style allows

### FILL

Use when the element should consume remaining available space.

Examples:

- main content region
- text label between leading icon and trailing chevron
- full-width primary button
- scroll viewport

## Common translations

### "Put this on the right"

Prefer:

```text
Row [horizontal]
├── FlexibleContent [fill]
└── TrailingAction [fit]
```

or an explicit end alignment/distribution in the parent.

Do not calculate a right-edge x-coordinate.

### "Put this at the bottom"

Prefer:

```text
Root [vertical]
├── Content [fill]
└── Footer [fit]
```

### "Space these at both ends"

Prefer parent distribution:

```text
justify: space_between
```

### "Center this"

Center through parent relationship:

```text
justify: center
align: center
```

### "Make it full width"

Use:

```text
width: fill
```

with parent horizontal padding.

### "Keep icon and title together"

Use a nested horizontal frame:

```text
LeadingCluster [horizontal, fit]
├── Icon
└── Title
```

Do not distribute them as independent top-level row children if they are semantically one unit.

## Absolute positioning policy

Ordinary interface flow must not use `x/y` positioning.

Permitted:

```text
badge
notification dot
floating action
media overlay
decorative artwork
intentional layered composition
```

If more than a small minority of normal UI nodes are absolute, review architecture.

## Parent ownership

When a parent uses auto-layout, the parent owns child placement.

Do not fight auto-layout with child coordinates.

## Layout decision template

Before creating a container answer:

```text
Semantic purpose:
Direction:
Width: fixed | fit | fill
Height: fixed | fit | fill
Padding:
Gap:
Main-axis distribution:
Cross-axis alignment:
Scrollable:
Overlay children:
```
