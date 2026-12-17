# Drawing, reviewing and syncing in Figma

How one screen is drawn, reviewed and synced back into its wireframe document. Tool parameters and pitfalls: the `figma-agent-tools` skill. Build loop and quality bar: the `figma-ui-flow` skill (`references/build-loop.md`). Names: conventions 13.3. Node ids: conventions 13.4.

## 1. Before drawing a screen

1. `find_nodes{name: "SCR-NN"}` and `find_nodes{name: "Proof · <Name>"}` on `05 · Screens & Flows` and `06 · Explore (WIP)` — what already exists for this screen (a section, a drawn frame, a step 2 proof frame, earlier states).
2. `screenshot` what exists; read the wireframe document's blocks, information grid, `WF.S` states and `## Copy`.
3. `search_design_system` and `02-components.md` — the `CMP`s that build its regions. A block repeated on ≥ 3 screens with no `CMP` is a new component set: propose it, and after the user agrees add it to Figma and to `02-components.md` (a change to an approved step-2 file → bump its version).

## 2. Draw

- **Section** `SCR-NN · <Name>` on `05 · Screens & Flows` — the screen's own section, holding one frame per `WF.S` and declared appearance, named `SCR-NN · <Name> · <State>[ · <Dark|Light>]` (conventions 13.3); columns by state, rows by appearance. Never a flow section, never a frame left loose at page level.
- **Default first.** A frame the user drew, or the step 2 proof frame, becomes `Default` (`rename_by_rule` or `update_nodes`), its raw values bound with `bind_variables` — proof frames move out of `Direction proof` into this section and take the standard name. A new screen follows the three passes of the build loop: layout (`render_tree`: frame, named regions R1…, sized placeholders) → fill (`CMP` instances, copy, images) → lock (review below).
- **Other states** are clones of `Default` (`clone_node`) changed only where the document's `WF.S` says (regions that change, replacement content). The other appearance switches the variable mode, never repaints colours.
- **Copy** verbatim from `## Copy`; the longest realistic value goes into at least one frame.
- **Images**: `Source: figma` art is used as is; `Source: generated` art is placed once generated (`gemini-image-mcp` or the user's file) and its node becomes the asset's home.
- **FBK / TIP** frames inside the screen's section, named `FBK-NN · <Screen name> · <Event>` and `TIP-NN · <Screen name> · <Target>`. One FBK, one frame; a second copy variant is its own FBK.
- A state the document does not declare is **not** drawn — it becomes a `CR` for step 3 and a `00-figma-todo.md` row. No `(old)` frames on this page (superseded frames go to `Archive · …` on `06 · Explore (WIP)`); ad and explore frames never reuse the `SCR-NN` prefix (use `ADS-NN`).
- No prototype links and no flow board here: step 5 (`mobile-flow`) wires every `FL.E` and draws `00 · Flow · Overall map` once the flows exist.

## 3. Review

Run on the whole section; fix in Figma, then run again:

| Check | Tool | Pass when |
|---|---|---|
| Numbers | `get_node{ids, depth}` | gaps, paddings, radii and sizes equal `TOK` values; nothing clipped |
| System | `audit_design{rootId}` | no unbound colour, text style or spacing; repeated blocks are instances |
| Stress | `stress_test{id, cases}` | longest copy and smallest screen hold without truncating what the grid protects |
| Largest text (temporary) | `clone_node` Default → largest `text-scaling` → `stress_test` + `screenshot` → fix in the component / Default → `delete_nodes` the clone and the `Stress / …` section | what the adaptivity says reflows does reflow; the result line is in the document's Figma review line; no clone or stress section is left on the page |
| Look | `screenshot` → `mobile-ui-master` `mode=review target=highfi` | no BLOCKER or HIGH finding; on direction against the Direction brief |
| Spec | compare with the `WF.S` entries and `## Copy` | every state drawn, every string identical, no element outside a block |

A finding that the spec is wrong (the drawing is better, or a state is impossible) becomes a `CR`; the frame is not bent to a wrong spec, and the spec is not edited silently.

## 4. Sync

1. `find_nodes` by the standard names — section, every state frame, FBK and TIP frames, the instances in each region.
2. Wireframe document: `Figma: <section id>`; each `WF.S` gets its exact `Frame:` name and `Node:` id (one per declared appearance, `|`-separated). A state with no frame keeps `Node:` empty and gets a `00-figma-todo.md` row. Append the review results as the `Figma review:` line inside the document's existing `## Direction check` — never a second check, and node-id bookkeeping alone never bumps the version or approval.
3. `## Figma index` in the same document: one row per region (region → `CMP` → instance node id) and one per state frame.
4. Assets: `export_assets` (PNG 1x/2x/3x) for art that lives in Figma; `04-screens/_assets.md` gets `Source: figma <node id>` and its spec line with the frame's own `W:H`.
5. `00-figma-todo.md`: mark drawn rows `done`; add what is still missing.
6. `trace.py scan --layer 04` — no `[figma]` error for the screen. With a snapshot export available, `trace.py scan --figma <snapshot.json>` also proves no claimed id died and no frame is unclaimed.

Run sync again after every Figma change and every spec change that touches a screen: names find the frames even when ids moved.
