# Spacing & Sizing

Use a small repeatable scale.

## Spacing seed

```text
space.1   4
space.2   8
space.3  12
space.4  16
space.5  20
space.6  24
space.8  32
space.10 40
space.12 48
```

Semantic aliases:

```text
screen.horizontal
section.gap
group.gap
control.gap
row.gap
card.padding
input.paddingX
sheet.padding
```

## Control sizing seed

Create a coherent family:

```text
control.xs
control.sm
control.md
control.lg
control.xl
```

Example intent:

```text
xs → compact accessory
sm → small control
md → default mobile control
lg → primary form/action
xl → prominent action
```

Do not let every component invent its own height.

## Icon sizing

Typical family:

```text
icon.xs
icon.sm
icon.md
icon.lg
icon.xl
```

Visible icon size and interactive target size are separate concepts.

## Layout rule

Equivalent semantic relationships should reuse equivalent spacing tokens.
