# Recipe: Screen with Tab Bar

## Structure

```text
ScreenRoot [vertical]
├── NavigationRegion [fit]
├── ActiveContent [fill]
└── TabBar [fit]
```

## Rules

- TabBar is for top-level peer destinations.
- TabBar owns bottom safe-area behavior.
- ActiveContent must not be hidden behind the bar.
- Selected state must be obvious.
- Each tab item should have a comfortable touch region.
- Avoid more tabs than the design can communicate clearly.

## Anti-patterns

- floating each tab icon manually by x-coordinate
- using tab items as one-off actions
- selected state based only on a tiny color difference
