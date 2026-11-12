# Page map — which page holds what

The one rule for the pages of a Figma file built with this skill, the `figma-agent-tools` skill and the iOS spec chain (spec conventions 13.3). Every other file points here; none lists pages of its own.

## 1. Pages

Three pages every file has, in this order, then the optional pages a file has only while it uses them.

| Page | Kind | Holds | Written by | Never holds |
|---|---|---|---|---|
| `🎨 Foundations` | core | The foundations sheet made by `render_foundations`: colour swatches per mode, type specimen, spacing ruler, radius, elevation — all bound to the real variables and styles | Stage 2 · `mobile-design-direction` step 2 | hand-drawn swatches, screens, components |
| `🧩 Components` | core | Component sets `CMP-NN <Name>` (a `Playground` section to stress them); art and icon components in sections `Assets · <Group>` (`Assets · Portraits`, `Assets · Glyphs`), each art component named after its `AST` | Stage 3 · `mobile-design-direction` step 2 · `mobile-wireframe` (new sets, new art) | screen frames, loose layers |
| `📱 Screens` | core | Top-left the flow board `00 · Flow · Overall map`; then `Direction proof` (step 2); then one section `SCR-NN · <Name>` per screen in the inventory's `Order`, optionally grouped in parent sections `Flow · <Name>`; FBK and TIP frames inside or beside their screen's section | Stage 5 · `mobile-design-direction` step 2 (proof) · `mobile-wireframe` 4b (sections and frames) · `mobile-flow` (flow board and prototype links) | temporary clones (largest text), `Stress / …` sections, explorations |
| `🧪 Explore` | optional | Moodboard and the 2–3 directions of Stage 4, one section per direction | Stage 4 | anything a later stage builds on — the chosen direction becomes variables, styles and components first |
| `🗄 Archive` | optional | Rejected directions and replaced versions, kept so the reasoning can be looked up | Stage 4, after the gate | anything still in use |
| `📚 Reference` | optional | The user's own references (screenshots, style sheets, inspiration). Read, never edited | the user | spec sources: nothing in the spec cites a node here |
| `📘 Cover` | optional | One 1920×960 frame: app icon, name, status, owner, date, "Start here → 00 · Flow · Overall map"; set as the file thumbnail | Stage 8 | anything else |

Optional pages sit after the core pages, in the order above. A page outside this table is the user's: leave it where it is and never write to it.

## 2. What does not get a page

| Thing | Where it lives instead |
|---|---|
| Brief and decisions (why a direction won or lost) | The project docs: in the iOS spec chain `spec/01-prd.md` and `spec/02-design-direction.md`; otherwise the brief file from `assets/brief.template.md` |
| Prototype | `set_interactions` on the screen frames in `📱 Screens`; the flow start is the first frame of the flow (in the iOS spec chain: one per `FL`, written by `mobile-flow`) |
| Approved / ready work | Stays in its section on `📱 Screens`, marked with `set_dev_status` READY_FOR_DEV per section |
| Flow map | The `00 · Flow · Overall map` board on `📱 Screens` (`file-standards.md` §5.1) |
| Large-text and stress checks | Temporary: a clone or `Stress / …` section, screenshotted, then deleted (spec conventions 3.2) |

## 3. Creating and checking pages

1. `get_document_info` first: list the pages that exist.
2. Create only the missing core pages with `manage_pages{create: [...], dryRun: true}`, then for real. Do not use `manage_pages{template}`: it makes a nine-page skeleton that is not this map.
3. Screens the user drew elsewhere move to `📱 Screens` (`move_nodes`); a user page that only held them is left empty for the user to delete — ask, never delete it yourself.
4. Create an optional page the moment its stage needs it, never ahead. Delete `🧪 Explore` content after the gate only by moving it to `🗄 Archive`.
5. Before every gate and handoff: each core page holds only what its row allows, `🎨 Foundations` is not empty and was redrawn after the last variable or style change, and no page has loose layers, empty frames or empty text.
