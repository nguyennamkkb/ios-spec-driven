# Consistency Eval

Score 0–100.

```text
Token usage             20
Typography consistency  15
Spacing consistency     15
Sizing consistency      10
Shape consistency       10
State consistency       10
Family coherence        10
Naming/documentation    10
                       ---
                       100
```

## Pass threshold

```text
>= 90
```

## Checks

### Token usage

Flag raw local values that repeat outside token definitions.

### Typography

Equivalent roles must use the same style.

### Spacing

Equivalent relationships should use the same spacing token.

### Sizing

Related controls should share a coherent size family.

### Shape

Radius must come from the system scale.

### State

Pressed/selected/error/disabled behavior should be predictable across families.

### Family coherence

Buttons should feel related to buttons.
Inputs should feel related to inputs.
Lists should feel related to lists.

### Naming

Names should sort, scan, and communicate purpose.
