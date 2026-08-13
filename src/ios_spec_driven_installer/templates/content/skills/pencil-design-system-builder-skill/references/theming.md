# Theming

Build semantic tokens so a future dark theme does not require rebuilding components.

## Light theme first

The attached reference is light-theme dominant.

Complete the light system first.

## Dark-ready architecture

Even if dark mode is not requested, use semantic names such as:

```text
background.canvas
text.primary
border.subtle
```

rather than:

```text
white
black
gray200
```

inside components.

## Optional dark theme

When requested:

- remap semantic tokens
- do not recolor components individually
- preserve hierarchy and state contrast
- reduce glaring bright surfaces
- re-evaluate chart series on dark backgrounds
