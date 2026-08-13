# Radius, Border & Elevation

The attached reference has soft rounded surfaces but relatively restrained depth.

## Radius family

Prefer a small scale:

```text
radius.none
radius.xs
radius.sm
radius.md
radius.lg
radius.xl
radius.full
```

Use `radius.full` only for true pill/circle patterns.

Do not make every control a pill.

## Border family

```text
border.none
border.subtle
border.default
border.strong
border.focus
border.danger
```

Keep thin, low-noise borders for light mobile surfaces.

## Elevation

Prefer restrained elevation.

Suggested semantic levels:

```text
elevation.none
elevation.raised
elevation.overlay
```

Use shadow primarily when hierarchy or overlay behavior requires depth.

Do not decorate every card with a shadow.

## Surface hierarchy

Prefer:

```text
spacing
→ typography
→ subtle background
→ border
→ shadow
```

in that order when creating hierarchy.
