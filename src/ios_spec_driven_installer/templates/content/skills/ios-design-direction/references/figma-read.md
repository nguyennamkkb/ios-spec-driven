# Reading the Figma file

How step 2 turns a Figma file that holds a few drawn screens into foundations, components and principles. Tool parameters and pitfalls: the `figma-agent-tools` skill. File standards (pages, naming, variables): the `figma-ui-flow` skill, `references/file-standards.md` and `references/design-system.md`. Names follow conventions 13.3.

## 1. Connect

1. `figma_status`. No file → stop: ask the user to open the file and connect the figma-agent-UI plugin. Several files → ask which one, then pass `file` to every call.
2. `get_document_info` → pages and top-level frames. Fewer than one drawn screen → stop (conventions 13.1).
3. Record `figma: <file key> · <file name>` for the frontmatter.

## 2. Read

| What | Tool | Keep |
|---|---|---|
| What already exists | `get_design_system` | variables (name, id, modes), styles, components with their usage |
| What each screen looks like | `screenshot{id}` per screen frame | one look per screen; note the frame's node id |
| Raw values | `get_node{ids, depth}` per screen | fills, strokes, fonts (family, size, weight, line height), gaps, paddings, radii, effects — each with the node id it came from |
| Repeated blocks | `find_nodes{types, name}`, `search_design_system{query}` | blocks that appear ≥ 2× (rows, chips, buttons, cards) and existing components |

Read everything before proposing anything.

## 3. Cluster

- **Colours**: group hex values within a small distance; one role per group (ground, card, text, secondary text, accent, border, status). Count uses.
- **Type**: group by size + weight; map each group to the nearest Dynamic Type style.
- **Spacing and radius**: list every gap, padding and radius with its count; merge 15/16, 23/24; order the survivors.
- **Components**: a block repeated ≥ 2× with the same structure is a candidate `CMP`, with the states the screens show (rest, selected, disabled…).

## 4. Present and stop

Show the user, in one message:

1. Observations with node ids (direction-method section 2).
2. The proposed four foundation tables, each row with its use count and the merges made ("#F4F2EF ← #F5F2EE, #F3F1EE").
3. Candidate components with the node ids of their instances.
4. Gaps the screens do not show, each with a proposed value: the second appearance, error and status colours, one colour per PRD §8 scale value shown in colour, pressed / disabled / focus, the largest Dynamic Type size.

Wait for the user to confirm, change or drop each item. Nothing is written to Figma before that.

## 5. Write into Figma

In this order, each bulk tool first with `dryRun: true`:

1. Pages per the `figma-ui-flow` skill's `references/page-map.md`: `manage_pages{create}` for the missing core pages (`🎨 Foundations`, `🧩 Components`, `📱 Screens`), never `template`; existing screens move to `📱 Screens`; the user's other pages are left as they are.
2. `create_variables` — one collection for colours with `Light` and `Dark` modes, one for spacing and radius; variable paths mirror token names (`color/surface/primary`).
3. `create_styles` — text styles named after `type.*` tokens; effect styles for elevation.
4. `bind_variables` — bind the drawn screens' raw values to the new variables.
5. `create_component_set` — one set per confirmed candidate, named `CMP-NN <Name>`, variant properties only `State`, `Theme`, `Size`; replace the drawn copies with instances.
6. `rename_by_rule` — sections `SCR-NN · <Name>`, frames `SCR-NN · <Name> · <State> · <Dark|Light>` for the screens the user has named.
7. `render_foundations` on `🎨 Foundations` — the swatch, type and spacing sheet the user can check.
8. `audit_design` on every screen — no unbound colour or text style left; fix what it reports.

Keep every id a write returns: variable ids go into the Color palette and colour `TOK`s, set ids into `02-components.md`, section ids into the screen names list.

## 6. Gaps that stay open

Anything the user wants but that is not drawn yet (a dark appearance of a screen, an error state, a component state) is one row in `spec/00-figma-todo.md`. Step 4 draws it.
