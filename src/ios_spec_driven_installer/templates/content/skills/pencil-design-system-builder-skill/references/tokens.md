# Token Architecture

Use three conceptual levels when useful.

```text
Primitive
→ Semantic
→ Component
```

Example:

```text
brand.500
→ action.primary.background
→ button.primary.background
```

## Primitive examples

```text
color.*
space.*
size.*
radius.*
font.*
lineHeight.*
weight.*
borderWidth.*
```

## Semantic examples

```text
background.*
text.*
border.*
action.*
state.*
chart.*
navigation.*
```

## Component tokens

Only add component-level tokens when a component needs a stable semantic abstraction.

Example:

```text
button.height.md
input.height.md
tab.icon.size
```

Avoid creating hundreds of aliases with no purpose.

## Token audit

Flag:

- repeated raw values outside tokens
- duplicate tokens with same meaning
- semantic tokens named after a specific screen
- components bound directly to primitive colors when theme semantics are required
