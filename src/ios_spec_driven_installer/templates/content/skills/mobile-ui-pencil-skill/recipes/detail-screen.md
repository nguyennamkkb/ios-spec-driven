# Recipe: Detail Screen

## Structure

```text
ScreenRoot [vertical]
├── Navigation [fit]
├── DetailViewport [fill]
│   └── DetailContent [vertical]
│       ├── Hero
│       ├── PrimaryInfo
│       ├── SupportingSections
│       └── Metadata
└── OptionalActionRegion [fit]
```

## Rules

- Hero may be edge-to-edge while readable content uses consistent inset.
- Primary information must dominate metadata.
- Supporting sections should not all become separate cards by default.
- Persistent actions should be structurally anchored.

## Review

Ask whether the user can identify:

```text
what this item is
why it matters
what action is available
```

within a few seconds.
