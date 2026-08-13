# State Model

Use semantic state behavior across component families.

## Interaction states

```text
default
hover       // only if relevant to target platforms
pressed
focused
selected
disabled
loading
```

## Validation states

```text
neutral
success
warning
error
```

## State consistency

The same state should feel related across components.

Example:

- focus uses one consistent border/accent semantic token
- disabled reduces emphasis consistently
- error uses one semantic danger family
- selected uses one coherent selected background/accent pattern

Do not let each component invent a unique state language.
