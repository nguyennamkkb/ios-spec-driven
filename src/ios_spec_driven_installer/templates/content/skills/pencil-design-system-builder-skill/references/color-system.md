# Color System

Use two layers:

```text
Primitive palette
→ Semantic palette
```

# Primitive families

At minimum:

```text
neutral
brand
success
warning
danger
info
optional accent families
```

Each family does not need 10 steps if the product does not need them.

Prefer a useful compact scale.

Example:

```text
brand.50
brand.100
brand.300
brand.500
brand.600
brand.700
```

# Semantic colors

## Background

```text
background.canvas
background.surface
background.subtle
background.elevated
background.selected
```

## Text

```text
text.primary
text.secondary
text.tertiary
text.inverse
text.disabled
text.link
text.danger
```

## Border

```text
border.subtle
border.default
border.strong
border.focus
border.danger
```

## Actions

```text
action.primary.background
action.primary.foreground
action.primary.pressed
action.secondary.background
action.secondary.foreground
action.destructive.background
```

## States

```text
state.success
state.warning
state.danger
state.info
state.selected
state.disabled
```

## Chart

Do not let charts invent a separate unrelated palette.

Create:

```text
chart.series.1
chart.series.2
chart.series.3
chart.series.4
chart.series.5

chart.positive
chart.negative
chart.neutral
chart.grid
chart.axis
```

# Reference-derived rule

Use the attached screenshot as inspiration for:

- clean off-white/very-light-neutral canvas
- crisp blue primary accent
- pale blue selected surfaces
- soft green positive semantics
- restrained orange warning/accent
- subtle neutral borders
- dark near-black primary text
- quiet gray secondary text

Do not treat these as exact sampled production values unless the task explicitly requests exact sampling.
