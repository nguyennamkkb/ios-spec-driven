# Design Review

Run two independent reviews.

# 1. Geometry Review

This review is objective where possible.

## P0 — Broken

Examples:

```text
content outside visible screen
unreachable primary CTA
overlap that blocks meaning
critical clipped text
major layout collapse
```

P0 blocks completion.

## P1 — Structural / accessibility

Examples:

```text
touch target too small
unsafe-area collision
footer manually positioned rather than anchored
normal flow implemented with absolute coordinates
wrong fill/fit causing fragile layout
critical localization failure
```

P1 blocks completion.

## P2 — Quality

Examples:

```text
weak grouping
inconsistent spacing
misaligned edges
excess cards
weak hierarchy
```

## P3 — Polish

Examples:

```text
minor optical alignment
subtle rhythm tuning
small aesthetic refinement
```

## Geometry checklist

Check:

- frame bounds
- off-screen children
- overlaps
- clipping
- parent padding
- repeated gaps
- alignment edges
- fill behavior
- fit behavior
- fixed dimensions
- absolute nodes
- safe-area ownership
- scroll region ownership
- bottom anchoring
- long text
- touch regions

# 2. Visual Review

Use a screenshot when possible.

Ask:

```text
Where does the eye go first?
Is that correct?
Where does it go second?
Is the CTA obvious?
Do sections read as groups?
Is spacing rhythmic?
Are there too many surfaces?
Are key edges aligned?
Does the design feel native to mobile?
Does anything look mechanically generated?
```

## Repair loop

```text
inspect
→ classify issue
→ repair
→ re-read geometry
→ screenshot
→ re-score
```

Do not stop at critique.
