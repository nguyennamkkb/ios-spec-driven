# Layout Evals

Run these against the target screen.

## Eval 1 — No ordinary absolute flow

Pass when normal UI is expressed through parent layout relationships.

Fail example:

```text
Title y=84
Card y=167
CTA y=748
```

for a normal vertically structured screen.

## Eval 2 — Bottom anchor

If a CTA must stay at the bottom:

Pass:

```text
Root
├── Content [fill]
└── CTA [fit]
```

Fail:

```text
CTA.y = screenHeight - 88
```

## Eval 3 — Trailing accessory

Pass:

```text
Row
├── Label [fill]
└── Chevron [fit]
```

Fail when chevron position is manually calculated.

## Eval 4 — Long content

Replace important labels with 30–50% longer strings.

Pass if:

- no critical clipping
- CTA remains usable
- rows grow or wrap intentionally

## Eval 5 — Touch target

Fail P1 for essential controls smaller than 44 × 44 interactive region.

## Eval 6 — Spacing consistency

Compare equivalent relationships.

Flag unexplained differences greater than a small optical tolerance.

## Eval 7 — Safe area

Fail P1 when essential controls collide with top/bottom system regions.

## Eval 8 — Card restraint

Flag if most semantic groups are represented as separate elevated/outlined cards without need.

## Eval 9 — Resize robustness

Check at least:

```text
375
390
430
```

where tooling allows.

Pass when hierarchy remains intact.
