# Recipe: Onboarding Screen

## Structure

```text
ScreenRoot [vertical]
├── Progress / Skip [fit]
├── IllustrationRegion [fill or controlled fixed]
├── CopyRegion [fit]
│   ├── Title
│   └── Description
└── ActionRegion [fit]
```

## Rules

- One primary concept per page.
- Illustration must not crowd essential text.
- CTA remains reachable on compact screens.
- Text supports localization expansion.
- Skip/close affordance must be clear if product allows it.
- Avoid decorative dots, gradients, and cards unless they serve hierarchy.

## Review

Test compact height and long localized copy.
