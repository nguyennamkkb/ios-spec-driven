# Component Architecture

Organize the library by function.

Recommended categories:

```text
Actions
Typography
Inputs
Selection
Navigation
Lists
Content
Feedback
Progress
Overlays
Date & Time
Data Visualization
Media
Utility
Patterns
```

## Atomicity rule

A reusable component should represent a stable interaction or presentation contract.

Good:

```text
Button/Primary
Input/TextField
List/SettingsRow
Chart/Line
Sheet/Action
```

Weak:

```text
BlueRoundedRectangle
FrameWithText
HomeTopCard
```

## Variants are not unique components

These count as one component family:

```text
Button/Primary
  size=sm|md|lg
  state=default|pressed|disabled|loading
```

Do not claim 12 components by multiplying 3 sizes × 4 states.

## Composition

Complex components should reuse smaller system components where practical.

Example:

```text
SearchField
└── InputBase
    ├── Icon
    ├── Text
    └── ClearButton
```
