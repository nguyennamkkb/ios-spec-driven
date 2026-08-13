# Accessibility

Accessibility rules are design constraints, not post-processing.

## Touch targets

Default lint:

```text
interactive width  >= 44
interactive height >= 44
```

The visible icon may be smaller, but the interactive container should remain comfortably tappable.

## Contrast

Use the project's accessible color system.

Do not rely on low-contrast placeholder-like text for primary information.

## Color independence

Do not communicate critical state through color alone.

Combine with:

- text
- icon
- shape
- position
- selection marker

## Text growth

Layout must survive larger text.

Watch:

- fixed-height rows
- segmented controls
- compact navigation
- multi-line buttons
- legal copy

## Motion and effects

Do not make comprehension depend on animation.

## Accessibility review

Fail P1 when:

- essential control is too small
- critical text is unreadable
- selected/error state relies only on subtle color
- text enlargement causes clipped essential content
