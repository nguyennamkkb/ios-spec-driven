# Recipe: Form Screen

## Structure

```text
ScreenRoot [vertical]
├── Navigation [fit]
├── FormViewport [fill]
│   └── FormStack [vertical]
│       ├── Intro
│       ├── FieldGroup
│       ├── FieldGroup
│       └── SupportingContent
└── OptionalPersistentCTA [fit]
```

## Field group

```text
FieldGroup
├── Label
├── Input
└── HelperOrError
```

## Rules

- Error text stays near its field.
- Inputs align to a consistent content edge.
- Keyboard visibility must not make active field or primary action unreachable.
- Long labels must wrap or resize safely.
- Do not use fixed-height containers that clip validation text.

## Review states

Test:

```text
empty
filled
focused
invalid
disabled
loading submission
keyboard visible
```
