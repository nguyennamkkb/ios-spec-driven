# Navigation

Navigation is structural, not decorative.

## Top navigation

Typical anatomy:

```text
NavigationBar [horizontal]
├── LeadingAction [fit]
├── TitleRegion [fill]
└── TrailingAction [fit]
```

The exact visual centering strategy depends on the platform pattern and asymmetry of actions.

## Tab bar

Use for peer top-level destinations.

Do not use a tab bar for actions that should be buttons.

Typical:

```text
TabBar [horizontal, fit]
├── TabItem
├── TabItem
└── TabItem
```

Keep the main active content in the fill region above it.

## Back affordance

Do not obscure the difference between:

- back
- close
- cancel
- dismiss

They imply different navigation semantics.

## Persistent navigation

Persistent navigation should own its safe-area inset and reserve content space when it overlays or sits below scrollable content.

## Scroll interaction

If a bottom bar is persistent:

```text
ScrollViewport [fill]
PersistentBar [fit]
```

Ensure final scroll content is not hidden behind the bar.
