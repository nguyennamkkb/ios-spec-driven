# Recipe: List Screen

## Structure

```text
ScreenRoot
├── Navigation [fit]
├── OptionalFilters [fit]
└── ListViewport [fill]
    └── ListContent
        ├── SectionHeader
        ├── ListItem
        ├── ListItem
        └── ...
```

## List item

```text
ListItem [horizontal]
├── Leading [fit]
├── Content [fill]
└── Trailing [fit]
```

## Rules

- Repeated rows share one component where practical.
- Title/subtitle area usually fills remaining width.
- Trailing accessory stays aligned.
- Avoid unique padding per row.
- Empty/loading/error states must be designed.

## Review

Test long titles and localized text.
