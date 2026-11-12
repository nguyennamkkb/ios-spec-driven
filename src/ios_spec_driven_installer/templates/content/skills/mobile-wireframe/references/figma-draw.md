# Drawing, reviewing and syncing in Figma

How passes 4b–4d work for one screen. Tool parameters and pitfalls: the `figma-agent-tools` skill. Build loop and quality bar: the `figma-ui-flow` skill (`references/build-loop.md`). Names: conventions 13.3. Node ids: conventions 13.4.

## 1. Before drawing a screen

1. `find_nodes{name: "SCR-NN"}` and `find_nodes{name: "Proof · <Name>"}` on `05 · Screens & Flows` and `06 · Explore (WIP)` — what already exists for this screen (a section, a drawn frame, a step 2 proof frame, earlier states).
2. `screenshot` what exists; read the screen file's `## States`, `## Copy` and blocks, and the wireframe brief.
3. `search_design_system` and `02-components.md` — the `CMP`s that build its regions. A block repeated on ≥ 3 screens with no `CMP` is a new component set: propose it, and after the user agrees add it to Figma and to `02-components.md` (a change to an approved step-2 file → bump its version).

## 2. Draw (4b)

- **Section** `SCR-NN · <Name>` on `05 · Screens & Flows`, holding one frame per row of `## States`, named `SCR-NN · <Name> · <State>[ · <Dark|Light>]` (conventions 13.3); columns by state, rows by appearance.
- **Default first.** A frame the user drew, or the step 2 proof frame, becomes `Default` (`rename_by_rule` or `update_nodes`), its raw values bound with `bind_variables`. A new screen follows the three passes of the build loop: layout (`render_tree`: frame, named regions R1…, sized placeholders) → fill (`CMP` instances, copy, images) → lock (4c).
- **Other states** are clones of `Default` (`clone_node`) changed only where the brief's `WF.S` says. The other appearance switches the variable mode, never repaints colours.
- **Copy** verbatim from `## Copy`; the longest realistic value goes into at least one frame.
- **Images**: `Source: figma` art is used as is; `Source: generated` art is placed once generated (`gemini-image-mcp` or the user's file) and its node becomes the asset's home.
- **FBK / TIP** frames next to the screen's section, named `FBK-NN · <Screen name> · <Event>` and `TIP-NN · <Screen name> · <Target>`.
- No prototype links and no flow board here: step 5 (`mobile-flow`) wires every `FL.E` and draws `00 · Flow · Overall map` once the flows exist.

## 3. Review (4c)

Run on the whole section; fix in Figma, then run again:

| Check | Tool | Pass when |
|---|---|---|
| Numbers | `get_node{ids, depth}` | gaps, paddings, radii and sizes equal `TOK` values; nothing clipped |
| System | `audit_design{rootId}` | no unbound colour, text style or spacing; repeated blocks are instances |
| Stress | `stress_test{id, cases}` | longest copy and smallest screen hold without truncating what the brief protects |
| Largest text (temporary) | `clone_node` Default → largest `text-scaling` → `stress_test` + `screenshot` → fix in the component / Default → `delete_nodes` the clone and the `Stress / …` section | what the brief's adaptivity says reflows does reflow; the result line is in the wireframe's 4c review; no clone or stress section is left on the page |
| Look | `screenshot` → `mobile-ui-master` `mode=review target=highfi` | no BLOCKER or HIGH finding; on direction against the Direction brief |
| Spec | compare with `## States`, `## Copy`, the brief | every state drawn, every string identical, no element outside a block |

A finding that the spec is wrong (the drawing is better, or a state is impossible) becomes a `CR`; the frame is not bent to a wrong spec, and the spec is not edited silently.

## 4. Sync (4d)

1. `find_nodes` by the standard names — section, every state frame, FBK and TIP frames, the instances in each region.
2. Screen file: `Figma: <section id>`; `## States` → `Frame` (the exact name) and `Node` (its id) for every row. A row with no frame stays empty and gets a `00-figma-todo.md` row.
3. Wireframe file `## Figma index`: one row per region (region → `CMP` → instance node id) and one per state frame.
4. Assets: `export_assets` (PNG 1x/2x/3x) for art that lives in Figma; `_assets.md` gets `Source: figma <node id>` and its spec line with the frame's own `W:H`.
5. `00-figma-todo.md`: mark drawn rows `done`; add what is still missing.
6. `trace.py scan --layer 04` — no `[figma]` error for the screen.

Run 4d again after every Figma change and every spec change that touches a screen: names find the frames even when ids moved.
