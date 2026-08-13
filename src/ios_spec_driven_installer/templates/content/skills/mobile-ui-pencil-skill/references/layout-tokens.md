# Layout Tokens

Prefer project variables/tokens.

If the project has none, use a small temporary system rather than random values.

## Suggested fallback

```text
space.1 = 4
space.2 = 8
space.3 = 12
space.4 = 16
space.5 = 20
space.6 = 24
space.8 = 32
space.10 = 40
space.12 = 48
```

Suggested semantic aliases:

```text
screen.horizontal = 16
section.gap = 32
group.gap = 24
control.gap = 12
row.vertical = 12
card.padding = 16
```

## Radius

Do not use many unrelated corner radii.

Example fallback family:

```text
radius.small
radius.medium
radius.large
radius.pill
```

## Token rule

A value repeated three or more times is a candidate for a token.

Do not create a token for a one-off optical correction unless the project has a reason to reuse it.
