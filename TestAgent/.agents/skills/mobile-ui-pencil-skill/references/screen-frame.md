# Screen Frame

A mobile design starts with screen behavior, not pixel decoration.

## Canonical review widths

Use project/device requirements when supplied.

Otherwise use these widths as robustness tests:

```text
Compact phone    375
Reference phone  390
Large phone      430
Tablet           768
```

A reference frame is a review canvas, not a universal device specification.

## Screen layers

Think in three layers:

```text
DeviceFrame
    ↓
SafeContentRegion
    ↓
ScreenStructure
```

Background artwork may extend edge-to-edge.

Interactive controls and important readable content must respect safe-area behavior unless a platform pattern intentionally handles the inset.

## Root anatomy

Default:

```text
ScreenRoot [vertical]
├── NavigationRegion [fit]
├── MainContent [fill]
└── PersistentBottomRegion [fit]
```

Variations:

### Scroll screen

```text
ScreenRoot
├── Navigation [fit]
└── Body [fill]
    ├── ScrollContent [fill]
    └── PersistentCTA [fit]   // only if CTA is sticky
```

### Full-screen media

```text
ScreenRoot
├── BackgroundMedia [fill]
└── OverlayChrome [absolute/overlay]
```

### Tab application

```text
ScreenRoot
├── Navigation [fit]
├── ActiveContent [fill]
└── TabBar [fit]
```

## Safe-area checklist

Verify:

- top navigation is not under status/system chrome unless intentionally transparent
- bottom CTA does not collide with home indicator area
- tab bar owns its bottom inset
- scroll content has enough final inset to remain visible above persistent controls
- edge-to-edge images do not force text into unsafe regions

## Structural rule

Never implement "bottom aligned" as a guessed y-coordinate.

Use:

```text
vertical root
+ middle fill region
+ bottom fit region
```

This is the default bottom-anchoring grammar.
