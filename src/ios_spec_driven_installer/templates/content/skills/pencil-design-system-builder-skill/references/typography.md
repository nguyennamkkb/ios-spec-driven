# Typography System

Typography must be semantic and reusable.

## Font family

For an iOS-first mobile system:

1. use the project's existing system font if defined
2. otherwise prefer an iOS-native system-like sans-serif
3. if the exact platform font is unavailable inside Pencil, use a visually compatible working proxy and document it

The attached reference suggests a clean neutral system-sans personality.

## Suggested semantic scale

Normalize after visual review.

```text
Text/Display
Text/LargeTitle
Text/Title1
Text/Title2
Text/Title3
Text/Headline
Text/Body
Text/Callout
Text/Subheadline
Text/Footnote
Text/Caption
Text/Micro
Text/Button
Text/Label
Text/Metric
```

Suggested mobile starting point:

```text
LargeTitle   28 / 34  Semibold
Title1       24 / 30  Semibold
Title2       20 / 26  Semibold
Title3       18 / 24  Semibold
Headline     17 / 22  Semibold
Body         16 / 22  Regular
Callout      15 / 20  Regular
Subheadline  14 / 19  Regular
Footnote     13 / 18  Regular
Caption      12 / 16  Regular
Micro        11 / 14  Medium
Button       16 / 20  Semibold
Label        14 / 18  Medium
Metric       24 / 28  Semibold
```

These are seed values, not mandatory immutable numbers.

## Typography rules

- semantic role first
- avoid arbitrary size creation
- use weight sparingly
- do not bold everything
- account for multiline content
- test 30–50% text expansion
- keep line height appropriate for mobile reading
