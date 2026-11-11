---
name: figma-screen-reader
description: Read one Figma screen through the figma-agent MCP, read-only, and write a platform-neutral screen map — regions, layout, tokens, components, copy, assets, states — that a coder on any platform (iOS, Android, web) implements from without reopening Figma. Use before coding a screen or state from Figma, when a task names a Figma node id or link, or when a worker must understand a screen's whole structure. Vietnamese - "đọc màn hình Figma", "cấu trúc màn hình để code", "screen map".
---

# Figma Screen Reader

Read one screen in Figma and hand back a **screen map**: enough structure to build the screen on any platform without opening Figma again. Reading only — never edit the Figma file or the app code, and never write platform code in the map.

## Rules

- Allowed tools: `figma_status`, `get_document_info`, `get_selection`, `get_node`, `find_nodes`, `get_design_system`, `search_design_system`, `screenshot`, and `export_assets` only when the task lists assets. Any write tool is out of scope. Call parameters: `figma-agent-tools`.
- Appearance (colour, type, layout, drawn states) comes from Figma; behaviour (navigation, edge cases, errors) comes from the project's spec or the task. Where they disagree, list it under Conflicts and do not decide.
- Describe layout in Figma terms (axis, gap, padding, alignment, sizing). The coder maps it to the platform's own layout system.
- Every value carries its node id. Unreadable or missing → `undetermined`, never a guess.
- A bound value is written as its token or variable name. A value with no binding is marked `RAW`.
- Text is quoted verbatim; when the project keeps copy keys, add the key beside it.

## Procedure

1. `figma_status`. Resolve the screen: link `node-id=12-34` → `12:34`, or the node id the task gives, or `get_selection`.
2. Skeleton: `get_node` on the screen, `depth` 2 — name, size, direction, regions. Then one region per call at `depth` 3+, raising `maxNodes` whenever the result says `truncated`.
3. Tokens: `get_design_system` with `usedIn: <screen id>` — the variables and styles actually bound; map each to the project's token names.
4. Components: for each instance, the main component, its variant properties and overrides. A block that repeats three or more times is one reusable item fed by data.
5. Assets: each image fill or vector gets the name the project's asset list gives. A hidden instance exports blank — name its main component instead.
6. States: sibling frames or variants of the screen (empty, loading, error, dark, long text) are read as differences from the default.
7. `screenshot` the screen once. Compare it with the map and fix every mismatch before reporting.

## Output — the screen map

```
# <Screen> — node <id> — W×H
## Regions (top to bottom)
- <region> <id> — axis V|H, gap, padding, alignment, sizing FILL|HUG|FIXED, W×H
  - <element> <id> — type; "text"; font token; colour token; radius token; component Name{variant}; asset name
## Repeated blocks
## States (difference from default)
## Tokens used (name → value)
## Assets (node → asset name)
## Unknowns and Conflicts
```
