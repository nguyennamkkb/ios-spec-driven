# Semantic Grouping

Grouping is an information architecture problem before it is a visual styling problem.

## Group by meaning

Good:

```text
ProfileSection
├── Avatar
└── IdentityStack

SubscriptionSection
├── Plan
└── Renewal

SettingsSection
├── NotificationRow
├── LanguageRow
└── PrivacyRow
```

Weak:

```text
Screen
├── Avatar
├── Name
├── Email
├── Plan
├── Renewal
├── Notification
├── Language
└── Privacy
```

## Frame vs Group

Use a **Frame** when children have a layout relationship.

Use a **Group** for artwork or a collection that does not need auto-layout behavior.

Typical frame candidates:

```text
row
card
section
toolbar
button
form field
list item
chip
navigation bar
```

Typical group candidates:

```text
logo artwork
complex vector illustration
decorative composite
```

## Proximity rule

Spacing should communicate semantic distance:

```text
element gap < group gap < section gap
```

If two elements are more closely related, they should generally be closer than unrelated sections.

## Container restraint

Do not convert every semantic group into a card.

Prefer structural separation through:

- whitespace
- typography
- divider
- background region
- section header

Use a surface/card only when the surface itself communicates a useful boundary, affordance, or hierarchy.

## Anti-pattern: card soup

Avoid:

```text
Card
└── Card
    └── Card
```

unless each level has a real semantic purpose.

## Naming

Use semantic names:

```text
AccountHeader
UpgradeCard
NotificationRow
PrimaryCTA
```

Avoid:

```text
Frame 47
Group 12
Rectangle 85
```
