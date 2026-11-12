# Reading the Figma file

How step 2 turns a Figma file that holds a few drawn screens — the product's own, or a read-only reference whose style it inherits — into foundations, components and principles. Tool parameters and pitfalls: the `figma-agent-tools` skill. How the file is built — pages, layer names, Auto Layout, variable tiers, scopes, modes, text styles, component construction: the `figma-ui-flow` skill (`references/file-standards.md`, `references/design-system.md`, `references/run-with-figma-agent.md` §3). This file adds only what step 2 decides on top of it. Spec-facing names follow conventions 13.3.

## 1. Connect

1. `figma_status`. No file → stop: ask the user to open the file and connect the figma-agent-UI plugin. Several files → ask which one, then pass `file` to every call.
2. `get_document_info` → pages and top-level frames. Decide the source (conventions 13.1): the **product's file** when it holds drawn screens of this product; otherwise a **reference file** — another product worth inheriting the style from — read-only, and the product's own file may still be empty. Neither → stop.
3. Record `figma: <file key> · <file name>` (no key from `figma_status` → ask for the file link; never a placeholder, conventions 13.4) for the product's file and, when a reference is the source, `reference: <file key> · <file name> · <node ids of the screens read>` for the frontmatter.

## 2. Read

| What | Tool | Keep |
|---|---|---|
| What already exists | `get_design_system` | variables (name, id, modes), styles, components with their usage |
| What each screen looks like | `screenshot{id}` per screen frame | one look per screen; note the frame's node id |
| Raw values | `get_node{ids, depth}` per screen | fills, strokes, fonts (family, size, weight, line height), gaps, paddings, radii, effects — each with the node id it came from |
| Repeated blocks | `find_nodes{types, name}`, `search_design_system{query}` | blocks that appear ≥ 2× (rows, chips, buttons, cards) and existing components |

Read everything before proposing anything. **A reference is read for appearance only**: colour, type, spacing, radius, effects, component shapes and imagery treatment. Skip its copy and content, its screen set and its flow, and never rename, bind, move or create a node in it (13.2 rule 5). Its node ids are recorded as `Evidence:` until a proof screen draws the same principle.

## 3. Cluster

- **Colours**: group hex values within a small distance; one role per group (ground, card, text, secondary text, accent, border, status). Count uses.
- **Type**: group by size + weight; map each group to the nearest text role.
- **Spacing and radius**: list every gap, padding and radius with its count; merge 15/16, 23/24; order the survivors.
- **Components**: a block repeated ≥ 2× with the same structure is a candidate `CMP`, with the states the screens show (rest, selected, disabled…).

## 4. Write the draft

Right after clustering, without a stop, each bulk tool first with `dryRun: true`:

1. Pages: the `figma-ui-flow` standard page order (`file-standards.md` §1.2). An empty product file → `manage_pages{template: true}`; a file with pages → create only the missing standard pages, move the user's existing screens to `05 · Screens & Flows`, and leave their other pages as they are.
2. `create_variables` — the `figma-ui-flow` three tiers (`design-system.md` §1): **Primitives** hold the clustered raw values as ramps (`color-guide.md` section 2), one mode, no scope; **Semantic** aliases them by role, one mode per value of `appearances:`, each with its scope; spacing and radius likewise. Semantic paths mirror token names (`color/surface/primary` ↔ `color.surface.primary`). Values: the clustered values plus a proposed value for each gap the screens do not show — the second appearance, error and status colours, one colour per PRD §8 scale value shown in colour, pressed / disabled / focus.
3. `create_styles` — text styles named after `type.*` tokens; effect styles for elevation.

That is the whole draft, written into the product's file. The drawn screens and the reference stay unbound, no component set is created and no foundations sheet is rendered before the user confirms (section 5). The proof screens are drawn with these variables and styles.

## 5. Present with the proof and stop

After the proof screens pass their review (`proof-screens.md`), show the user, in one message:

1. The three proof screens side by side in Light and Dark, their scorecard and what the proof changed in the draft.
2. Observations with node ids (direction-method section 2).
3. The four foundation tables, each row with its use count and the merges made ("#F4F2EF ← #F5F2EE, #F3F1EE").
4. The gap values, each with the proof node where it shows, and the `largest-text` size checked.
5. Candidate components with the node ids of their copies on the drawn and the proof screens, including blocks the proof added.

Wait for the user to confirm, change or drop each item. Nothing is bound and no component set is created before that.

## 6. Lock the system

In this order, each bulk tool first with `dryRun: true`:

1. Apply the user's changes to the draft variables and styles; delete the ones the user dropped.
2. `bind_variables` — bind the drawn screens' raw values to the variables; check the proof screens have no raw value left.
3. `create_component_set` — one set per confirmed candidate, built per `figma-ui-flow` `design-system.md` §5–6 and named `CMP-NN <Name>`; variant properties only `State`, `Size` (appearance is a variable mode), everything else a text, boolean or instance-swap property; replace the copies on the drawn and the proof screens with instances.
4. `rename_by_rule` — sections and frames per conventions 13.3 for the screens the user has named.
5. `render_foundations{page: "01 · Foundations"}` — the swatch, type and spacing sheet the user can check.
6. `audit_design` on every screen — no unbound colour or text style left; fix what it reports.

Keep every id a write returns: variable ids go into the Color palette and colour `TOK`s, set ids into `02-components.md`, section ids into the screen names list.

## 7. Gaps that stay open

Anything the user wants but that is not drawn yet (a dark appearance of a screen, an error state, a component state) is one row in `spec/00-figma-todo.md`. Step 4 draws it.
