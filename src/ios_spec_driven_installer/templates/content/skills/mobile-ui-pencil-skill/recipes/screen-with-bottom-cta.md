# Recipe: Screen with Persistent Bottom CTA

Use when the CTA should stay at the bottom of the visible screen.

## Structure

```text
ScreenRoot [vertical]
├── Navigation [fit]
├── MainRegion [fill]
│   └── ScrollContent / Content
└── BottomActionRegion [fit]
    └── PrimaryButton [fill]
```

## Rules

- BottomActionRegion owns bottom safe-area padding.
- MainRegion consumes remaining height.
- CTA is not positioned with `y = screenHeight - constant`.
- If content scrolls, final content must remain visible above the persistent region.
- Use consistent horizontal screen padding.
- CTA touch region must be at least 44 high.

## Review

Fail if:

- CTA overlaps content
- CTA collides with system bottom area
- CTA moves unpredictably with content height
- CTA is inside scroll content when product intent requires persistence
