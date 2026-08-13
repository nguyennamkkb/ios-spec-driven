# Reference Analysis

The goal is to transform visual references into reusable rules.

Do not just color-pick and copy.

## Step 1 — Separate system signals from page-specific artifacts

Strong system signals:

- repeated primary color
- repeated neutral background
- repeated radius family
- repeated row height
- repeated border treatment
- repeated title/body relationship
- repeated selected state
- repeated spacing rhythm

Weak signals:

- one illustration
- one unusually large card
- screenshot crop artifacts
- device-frame outline
- temporary debug/selection outline
- content-specific chart color

## Step 2 — Describe visual DNA

Capture:

```text
Mood:
Density:
Contrast:
Surface model:
Primary accent behavior:
Semantic color behavior:
Typography:
Radius:
Border:
Shadow:
Iconography:
Control shape:
Data visualization:
```

## Step 3 — Infer ranges, not fake precision

A screenshot may be scaled.

Prefer:

```text
small radius family
medium control radius
large card radius
```

then normalize to a token scale.

Do not pretend a compressed screenshot proves that a radius is exactly 11.37 px.

## Step 4 — Identify what NOT to inherit

References may contain weaknesses.

Do not preserve:

- tiny text
- inaccessible touch targets
- inconsistent spacing
- accidental card soup
- poor localization behavior

The design system should capture the reference's identity while improving its structural quality.
