# Mobile Patterns

Use these as conceptual patterns, not rigid templates.

## Settings row

```text
Row [horizontal]
├── LeadingCluster [fit]
│   ├── Icon
│   └── Label
├── FlexibleSpace [fill]
└── Accessory [fit]
```

## List item

```text
ListItem [horizontal]
├── Thumbnail [fixed]
├── Content [fill]
│   ├── Title
│   └── Subtitle
└── Accessory [fit]
```

## Card

```text
Card [vertical]
├── Header
├── Content
└── OptionalAction
```

A card must earn its surface.

## Form group

```text
FieldGroup [vertical]
├── Label
├── Field
└── Helper/Error
```

## Sticky CTA

```text
ScreenRoot [vertical]
├── Content [fill]
└── CTARegion [fit]
```

## Bottom sheet

```text
Sheet [vertical]
├── Grabber
├── Header [fit]
├── Content [fill or fit]
└── ActionRegion [fit]
```

## Empty state

```text
EmptyState [vertical, centered]
├── Illustration/Icon
├── Title
├── Description
└── Action
```
