# Pencil Runtime Abstraction

Pencil/pen.dev tooling may expose different MCP or CLI command names across versions.

The design skill must depend on capabilities, not exact tool names.

## Required abstract capabilities

### READ_DOCUMENT

Read the current `.pen` document or editor state.

Need:

- node tree
- ids
- types
- dimensions
- current selection when useful

### READ_COMPONENTS

Read reusable components/symbols.

Need:

- component names
- variants
- instances
- editable properties

### READ_VARIABLES

Read design variables/tokens if the project uses them.

Examples:

```text
color/background
color/text-primary
space/16
radius/card
type/title
```

### MUTATE_DESIGN

Create/update/delete/reparent nodes.

Prefer batch mutation when supported.

### READ_LAYOUT

Read computed layout or snapshot geometry.

Need:

```text
x
y
width
height
overflow/clipping
parent-child relationships
```

### TAKE_SCREENSHOT

Capture a visual representation of the target screen.

Visual review must use this when available.

## Runtime rules

1. Inspect before mutation.
2. Reuse existing components and variables.
3. Prefer stable ids/names when editing.
4. Batch related changes when supported.
5. Re-read layout after major structural edits.
6. Capture screenshot after geometry is valid.
7. Never assume a tool name from an old Pencil version.
8. If a capability is unavailable, degrade explicitly rather than inventing a result.

## Tool mapping template

Fill this mentally at runtime:

```text
READ_DOCUMENT   -> <available tool>
READ_COMPONENTS -> <available tool>
READ_VARIABLES  -> <available tool>
MUTATE_DESIGN   -> <available tool>
READ_LAYOUT     -> <available tool>
TAKE_SCREENSHOT -> <available tool>
```
