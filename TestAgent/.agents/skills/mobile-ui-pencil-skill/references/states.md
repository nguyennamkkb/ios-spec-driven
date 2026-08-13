# UI States

A static happy-path screen is incomplete.

## Minimum state inventory

Consider:

```text
default
selected
pressed
disabled
loading
empty
error
long content
offline when relevant
keyboard visible when relevant
permission denied when relevant
```

## Loading

Do not shift major layout unnecessarily between loading and loaded states.

Reserve space when possible.

## Empty

Empty state should explain:

- what is empty
- why it matters
- what the user can do next

## Error

Error placement should preserve relationship to the failing control or section.

## Disabled

Disabled must remain readable while clearly non-interactive.

## Keyboard

For forms and bottom CTAs, verify that important actions and the active field remain reachable when the keyboard is visible.

## Selection

Selected states require more than color alone when accessibility or ambiguity would suffer.
