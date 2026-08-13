# Bad Design Cases

These examples should trigger repair.

## Case 1 — Coordinate-driven CTA

```text
Screen
├── Title x=16 y=80
├── Content x=16 y=160
└── CTA x=16 y=742
```

Problem:
- fragile height dependency
- weak semantic structure

Repair:
- vertical root
- content fill
- CTA region fit

## Case 2 — Flat settings screen

```text
Screen
├── Avatar
├── Name
├── Email
├── Upgrade
├── Notification
├── Language
├── Privacy
└── Logout
```

Problem:
- no semantic sections

Repair:
- profile
- subscription
- settings
- destructive action grouping

## Case 3 — Card soup

```text
Card
├── Card
│   └── SettingsRow
└── Card
    └── SettingsRow
```

Problem:
- unnecessary surfaces
- noisy hierarchy

Repair:
- one section or list surface
- rows separated by spacing/dividers

## Case 4 — Tiny icon button

```text
IconButton visual = 20×20
interactive = 20×20
```

Problem:
- poor touch accessibility

Repair:
- 44×44 or larger interactive container
- keep visual glyph smaller

## Case 5 — Fake right alignment

```text
EditButton.x = 338
```

Repair:

```text
NavigationRow
├── Title [fill]
└── EditButton [fit]
```

## Case 6 — Localization collapse

Button fits:

```text
Next
```

but clips:

```text
Continue with selected style
```

Repair:
- fill width
- flexible height/wrapping strategy
- validate localized expansion
