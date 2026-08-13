# Components

Reuse before reinventing.

## Component-first review

Before creating a new pattern, inspect existing:

```text
buttons
cards
rows
inputs
navigation
tabs
chips
modals/sheets
badges
empty states
```

## Good reusable component boundaries

Create components for repeated semantic patterns:

```text
PrimaryButton
SecondaryButton
SettingsRow
MediaCard
TextField
Chip
TabItem
SectionHeader
PriceRow
```

## Do not over-componentize

Avoid making a reusable component for every single frame.

Create one when:

- pattern repeats
- state/variant behavior matters
- consistency matters
- future edits should propagate

## Variants

Model states through variants/properties when the environment supports them.

Examples:

```text
Button
- normal
- pressed
- disabled
- loading

Row
- default
- destructive
- selected
```

## Instance discipline

Prefer editing component definitions for shared behavior.

Do not detach instances without a reason.

## Internal layout

A component must remain robust under realistic content changes.

Example:

```text
SettingsRow [horizontal]
├── LeadingCluster [fit]
│   ├── Icon
│   └── LabelStack
├── FlexibleSpace [fill]
└── TrailingAccessory [fit]
```
