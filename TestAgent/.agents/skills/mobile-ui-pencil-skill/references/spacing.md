# Spacing Rhythm

Spacing is a hierarchy signal.

## Default fallback scale

Use project tokens first.

If none exist, begin with:

```text
4   micro
8   compact
12  related
16  standard
20  relaxed
24  group
32  section
40  major
48  large section
```

Do not mechanically use every value.

## Relationship rule

```text
inside-component spacing
<
between related components
<
between semantic groups
<
between major screen sections
```

## Root padding

Prefer one consistent horizontal root inset for a screen unless a section intentionally goes edge-to-edge.

Example:

```text
root horizontal padding: 16 or project token
```

A card inside that root owns its own internal padding.

Do not accidentally stack root padding + wrapper padding + card padding.

## Vertical rhythm

Check repeated structures:

```text
section title → section body
row → row
card → card
label → input
input → helper/error
```

Equivalent relationships should generally use equivalent gaps.

## Intentional exceptions

Spacing may differ to support:

- visual emphasis
- larger touch separation
- special media block
- destructive action isolation
- sheet grabber/header anatomy

Document unusual exceptions when they affect maintainability.
