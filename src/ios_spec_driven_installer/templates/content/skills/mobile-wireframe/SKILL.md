---
name: mobile-wireframe
description: Step 4/7 of the mobile spec set (iOS or Android) — for every screen and surface, (4a) writes a SEMANTIC wireframe brief (spec/04-wireframes/WF-SCR-NN-<slug>.md, same number and slug as its screen file) describing regions, hierarchy, content slots, interactions, states and adaptivity through DD, TOK and CMP IDs, never ASCII drawings, coordinates or colour codes; (4b) draws the screen in the Figma file through the figma-agent MCP, one frame per state and appearance, keeping the user's drawn screens as the base; (4c) self-reviews the frames against tokens, copy and states (audit_design, stress_test, mobile-ui-master review); (4d) syncs node ids back into the spec and exports Figma art as assets. Plans every image as an asset (04-wireframes/_assets.md). Works splash → onboarding (with mobile-onboarding) → home → inner screens, then watch, widget (including `ongoing-activity` surfaces) and extension surfaces. Use whenever the user wants wireframes, a layout spec, to draw or update screens in Figma, to sync Figma back into the spec, or calls /mobile-wireframe.
---

# mobile-wireframe — Brief, draw, review, sync

Position in the chain: **step 4/7** · Reads `02-design-direction.md`, `02-components.md`, `03-screens/`, `00-figma-todo.md` and the Figma file · Writes `spec/04-wireframes/`, the `Figma:` / `## States` node ids of `03-screens/SCR-*.md`, rows of `00-figma-todo.md`, and the Figma file's screens · Next step: `mobile-flow`.

Each screen goes through four passes, one screen at a time:

| Pass | Output | Done when |
|---|---|---|
| **4a Brief** | `WF-SCR-NN-<slug>.md` — semantic wireframe | regions, slots, interactions, states, adaptivity written; no values |
| **4b Draw** | Figma section `SCR-NN · <Name>` with one frame per `## States` row | every row of the screen's `## States` has a frame |
| **4c Review** | fixes in Figma | `audit_design` and `stress_test` clean, review findings fixed, copy and states match the spec |
| **4d Sync** | node ids in the spec, `## Figma index`, exported assets | `trace.py scan --layer 04` has no `[figma]` error for the screen |

4d also runs on its own whenever Figma or the spec changed (conventions 13.2 rule 3).

## Why the brief is never drawn

The brief describes **what matters more than what, why, and which conditions it must survive**; the drawing happens in Figma, where values come from variables and components. An ASCII frame or a list of coordinates in the brief gets copied literally — so the script reports an error for colour codes, px/pt sizes, coordinates or box-drawing characters in a wireframe file.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` — shared rules (IDs, states in 3.2, fields in 4.1, headings in 5.5, order in 12, **Figma in 13**, direction in 14, imagery in 15). When it disagrees with this file, it wins.
3. Read `SKILL_DIR/references/wireframe-guide.md` (brief format, forbidden list, examples), `{{IDE_CONFIG_DIR}}skills/mobile-screens/references/ux-review.md` (heuristics, mobile checks, severity), `SKILL_DIR/references/figma-draw.md` (draw, review and sync), and `SKILL_DIR/references/onboarding-wireframes.md` (launch screen, splash, onboarding steps).
4. If `01-prd.md` `targets:` declares `wearable`, `widget` or `extension:*`, also read `SKILL_DIR/references/surface-wireframes.md`.
5. Gate: `python3 SKILL_DIR/scripts/trace.py gate 02-design-direction 02-components 03-screens`. Not `approved` → stop and name the blocking file.
6. Read the DD, TOK and CMP lists (names and roles only), plus `## 7. Platform targets` when it exists. Read `## Splash and onboarding`, `## Screen inventory`, `## Feedback surfaces`, `## Tips` and `## Other targets` in `03-screens/_inventory.md`, and the open rows of `00-figma-todo.md`.
7. **Figma:** invoke the `figma-agent-tools` skill (tool mechanics) and the `figma-ui-flow` skill (build loop and quality bar); `figma_status` to connect. No connection → write briefs (4a) only and say that 4b–4d wait for the file. These skills ship with the figma-agent-UI project, not with this toolkit; one of them missing → **stop**, name it, and ask the user to install it from figma-agent-UI. Then check the open file's key equals `figma:` in `02-design-direction.md`; a different file → **stop** and ask (conventions 13.4).
8. **UI/UX method:** invoke the `mobile-ui-master` skill for its screen-architecture, creative-composition and accessibility methods. Take its reasoning, not its values: tokens stay `TOK` IDs, layout stays semantic in the brief.
9. **Direction brief and vocabulary:** read `### Direction brief` in `02-design-direction.md` (with its interaction rules) and the surface levels, depth levels and anti-slop list in `{{IDE_CONFIG_DIR}}skills/mobile-design-direction/references/style-vocabulary.md`. Re-read the brief before every screen (conventions 14).
10. If a `WF-SCR-NN-<slug>.md` already exists, this is an **edit**: keep every ID, edit in place, bump `version` and add a `## Changelog` row.

## Order of work

1. **phone splash + onboarding first**, in the inventory's `Order`. Invoke the `mobile-onboarding` skill (its wireframe step) and apply `onboarding-wireframes.md`. The screen the launch screen must resemble gets an extra region `R0 · Launch screen` (the only region allowed to hold no `SCR.B` block). When all splash + onboarding screens are drawn and reviewed, **show them to the user before continuing** — this is where style drifts most easily.
2. **Home** (`Kind: home`), then the **inner phone screens**, in `Order`.
3. **Feedback surfaces and tips** (`FBK`, `TIP`) once their screens are drawn.
4. **Other surfaces** (`Surface: wearable`, `widget`, `extension:<kind>`), in `Order`, applying `surface-wireframes.md`.

## 4a — Brief

For each approved `SCR-NN`. **Before each screen, re-read the "Forbidden list" section of `wireframe-guide.md`, then answer the brief questions in `ux-review.md` §0 for yourself.**

1. Run `trace.py context SCR-NN` and read that screen's file (goal, blocks, chosen option, `## States`, `## Copy`, `Surface:`). If the screen is already drawn in Figma, `screenshot` it — the brief describes that drawing's structure and what it still lacks.
2. Copy `SKILL_DIR/assets/WF.template.md` to `spec/04-wireframes/WF-SCR-NN-<slug>.md`, with the **same number and slug** as `03-screens/SCR-NN-<slug>.md`. Trace to `SCR-NN` and the governing `DD`s.
3. **Layout regions**: named regions (R1, R2…), each with role, the `SCR-NN.Bxx` blocks it holds, priority (`primary` / `secondary` / `tertiary`), surface level (L0–L4) with its reason, governing DD, the `CMP` it is built from (or "new" with a reason), and its relation to other regions. Every block sits in exactly one region; add no element that belongs to no block.
   - Widget: regions **per supported family**; `ongoing-activity`: per presentation.
   - Watch: one glance region is `primary`; the rest scrolls or uses the Digital Crown.
   - Extension: name the host-provided chrome, keep the app's own regions minimal, name the hand-off.
4. **Content slots**: kind, data source, realistic length/value range, the copy key from the screen's `## Copy`, type and colour token by ID, overflow behaviour. Widgets and watch: size slots to real data at the smallest family/case.
   - **Image slots** (from the screen's Image need): `· image · AST-NN · <role> · <placement> · <aspect>` plus `surface: <code>` (the `mobile-app-imagery` skill's `surfaces.md`), concept, layout pattern (onboarding: `mobile-onboarding` `visual-patterns.md` §2), coverage, the zone kept free for text and controls, the native layers laid over it, and alt text or `decorative`. Mint the `AST-NN` (`trace.py next-id AST`) in `spec/04-wireframes/_assets.md` (from `SKILL_DIR/assets/_assets.template.md`): art already in Figma → `Source: figma <node id>`; art to generate → `Source: generated` and the `asset-generator` skill Part A in Series mode writes its spec line, `` ``prompt `` and `` ``negative `` blocks with only the Imagery palette hex values. Sizes and hex never appear in the wireframe file itself.
5. **Interactions**: one row for every action of every block in the screen file, plus system gestures (swipe back, swipe to dismiss): gesture, result, feedback (haptic/motion TOK), intent, and the interaction rule it follows (tappable text, dismissal, lock). The Result copies the action's result from the screen file: a control that opens another screen writes `→ SCR-NN` (step 5 must draw that edge — the script checks it), one that shows a feedback surface `→ FBK-NN`, one that changes data `→ data: …`, one that changes the screen's state `→ S-<state>`. Widget: every tap target names the deep-link intent. Watch: Digital Crown and scroll. Extension: what is handed back to the host or to the app.
6. **States**: one `WF-SCR-NN.S-<state>` for every state in the screen's `## States` table (shared states from conventions 3.2, or a state the table declares) — the script checks none is missing. Each: what puts the screen in it (the edge case from the screen file), which regions change, what content replaces them (copy keys), and the way out (the control and its `→` result) — step 6 writes the FR from this. Widget surfaces **must** have `S-placeholder`.
7. **Adaptivity**: phone — largest `text-scaling`, smallest supported screen, both appearances, `screen-reader` reading order, `reduced-motion`. Widget / watch — tinted and accented rendering, always-on, smallest family or case, largest `text-scaling`, `screen-reader`. Extension — host size limits, appearances, `text-scaling`, `screen-reader`.
8. **Review the brief before drawing**: check it against `ux-review.md` §2, §3 and §6 (the layout now shows what the screen file could not: thumb zone, primary action placement, hit-target spacing, destructive actions next to confirm) and run the `mobile-ui-master` skill `mode=review target=lowfi` with the Direction brief. Fix every BLOCKER and HIGH finding in the brief before 4b; record the result in the Direction check's `Review:` line.

## 4b — Draw in Figma

Follow `figma-draw.md` sections 1–2 and the `figma-ui-flow` build loop (layout → fill → lock), one screen at a time:

- Work on `05 · Screens & Flows` inside the section `SCR-NN · <Name>`; one frame per row of `## States`, named `SCR-NN · <Name> · <State>[ · <Dark|Light>]` (conventions 13.3), states as columns.
- A screen the user already drew is **kept** as its `Default` frame: rename it to the standard name, bind its raw values, and build the other states from it (`clone_node`). Never redraw it; a conflict with the spec is a `CR`.
- A step 2 proof screen (`Proof · <Name> · …` in the `Direction proof` section on `06 · Explore (WIP)`) is treated the same way: move it to `05 · Screens & Flows`, into its `SCR-NN · <Name>` section, rename each frame to the `SCR-NN` name, and record its placed art in `_assets.md` with `Source: figma <node id>` (conventions 13.6).
- Build from `CMP` instances and bound variables only; text comes verbatim from `## Copy`; images from the `AST` sources.
- Draw `FBK` and `TIP` frames next to their screen (`FBK-NN · <Screen name> · <Event>`, `TIP-NN · <Screen name> · <Target>`).
- Work down the open rows of `00-figma-todo.md` that belong to the screen.

## 4c — Self-review

Follow `figma-draw.md` section 3. A screen is finished only when all of these are clean:

1. `get_node` on the frames — sizes, gaps and radii match the `TOK` values; fixed sizes kept, children fit.
2. `audit_design` — no raw colour, text style or spacing; every repeated block is a `CMP` instance.
3. `stress_test` — the longest copy from `## Copy` and the smallest screen.
4. **Largest-text check (temporary).** Clone `Default`, set it to the `largest-text` size (AX5), run `stress_test` and one `screenshot`; fix every clipped, overlapping or pushed-off element in the component or the `Default` frame; write one line `Largest text (AX5): <pass / what was fixed>` in the wireframe's 4c review; then **delete the clone** and the `Stress / …` section `stress_test` left. No frame, node id or `## States` row is kept (conventions 3.2).
5. `screenshot` each frame → the `mobile-ui-master` skill `mode=review target=highfi` with the Direction brief; fix every BLOCKER and HIGH finding in Figma, and carry each fix into question 6 of the next screen's pre-flight.
6. Compare every frame with `## States` and every string with `## Copy`: a missing state, a changed word or an extra element is fixed in Figma, or — if the drawing is right and the spec is wrong — becomes a `CR`.

## 4d — Sync

Follow `figma-draw.md` section 4:

1. `find_nodes` by name for the section and every frame (names are the key; node ids may have changed).
2. Write the node ids into the screen file: `Figma:` (section id) and the `Node` column of every `## States` row. Node ids are bookkeeping: writing them changes neither the `version` nor the approval of the screen file.
3. Fill `## Figma index` in the wireframe: region → `CMP` → node id of the instance, plus each state frame's node id.
4. `export_assets` (1x/2x/3x) for art that lives in Figma → `_assets.md` with `Source: figma <node id>`.
5. Mark done rows in `00-figma-todo.md`; add rows for anything still missing; a disagreement between Figma and the spec is a `CR`.

## Direction check (in each wireframe, before Self-check)

The governing DDs and how each region / slot / interaction honours them, every anti-goal measured here, the interaction rules used, which region carries which signature motif, an anti-slop scan against the style vocabulary, a `Vocabulary: PRD §8` line, the 4c review result, and a verdict. `built_from` lists `02-design-direction@<version>`.

**Subagents.** If screens are briefed or drawn by subagents, each brief carries the full Direction brief, the screen's SCR file, its section name and this process; the subagent answers the `ux-review.md` §0 questions before it starts. Every returned brief goes through `mobile-ui-master` `mode=review target=lowfi`, every returned Figma screen through 4c, both checked against the Direction brief before acceptance; a drifting file or frame is redone (conventions 14). Parallel agents pass `page` to every figma-agent call.

## Self-check (already in the template — turn ⬜ into ✅/❌)

- File named `WF-SCR-NN-<slug>.md` like its screen; order follows the inventory `Order`.
- Traces to the right `SCR-NN` and at least one DD; every region names its `CMP` or "new" with a reason.
- Every `SCR-NN.Bxx` block sits in exactly one region; no element outside a block.
- Every region has a visual priority, a surface level (L0–L4) with a reason, and a governing DD.
- One `WF.S` per row of the screen's `## States`, each with its cause and way out; slots cite copy keys from `## Copy`.
- Every action of the screen's blocks is an `## Interactions` row; every result names `→ SCR-NN`, `→ FBK-NN`, `→ data` or `→ S-<state>`.
- Every image slot cites an `AST`; each `AST` has its `Source:` and spec line, and a generated one a prompt using only the Imagery palette.
- Figma: every `## States` row has a frame with the standard name; the user's drawn screen is kept as `Default`; `audit_design` and `stress_test` are clean; review findings fixed.
- Sync: the screen file's `Figma:` and `Node` column are filled; `## Figma index` lists region → CMP → node; `00-figma-todo.md` is up to date.
- Colour, type, spacing, motion and haptics are referenced only by `TOK` ID; no ASCII, coordinates, px/pt, colour codes or "like app X" in the file.
- Adaptivity complete for the surface; surface-specific checks (widget placeholder and families, watch glance region, extension host chrome) hold.

## End of step (gate)

1. Set every wireframe file to `status: review` (never `approved` yourself).
2. Run `python3 SKILL_DIR/scripts/trace.py scan --layer 04`. Fix every `[wireframe-forbidden]`, `[figma]` and `[asset]` error. Review the `[coverage]` warnings: an unused token may be superfluous, or a screen may be missing a principle.
3. Present: a table (WF, name, surface, regions, states drawn / required, governing DD), screenshots of the drawn screens (`select_nodes` to show them in Figma), the hierarchy decisions worth discussing, the open rows of `00-figma-todo.md`, CRs raised, scan result.
4. Stop. Ask the user to approve. Only when they agree set `status: approved` and name the next step: `mobile-flow`.

## Common traps

- **Redrawing the user's screen** → keep it as `Default`, bind it, build the other states from it.
- **Raw values in Figma** → every colour, text style and gap is bound to a variable or style; `audit_design` must be clean before the screen counts as done.
- **Placeholder copy** → text comes verbatim from `## Copy`; "Lorem ipsum" or invented labels fail 4c.
- **Frames without the standard name** → 4d cannot find them and the spec loses its node ids.
- **Stale node ids** → ids move when a frame is redrawn; 4d always re-finds by name.
- **Image as an afterthought**: every image is an `AST` with a source, placement, aspect and size.
- **Sizes in the wireframe file**: pixel or point sizes belong in `_assets.md` and Figma, not in the brief.
- **Sneaky drawing**: `|`, frames of `+` and dashes, or `[ Button ]` inside a code block "to illustrate". Describe instead.
- **Too vague**: "the main content area displays information". Slots need real data and real limits.
- **Adding elements**: a button, banner or promo card that belongs to no block → raise a CR if it is needed.
- **Forgotten states**: a screen with a list almost always needs `empty` and `loading`; they come from `## States`.
- **Permission step as a dead end**: declining always has a way forward.
- **Launch screen turned into a splash**: the launch screen only keeps the unchanging parts of the first screen.
- **Widget as a shrunken phone screen**: one glanceable answer per family; `S-placeholder` is mandatory.
- **Watch screen that needs reading**: one glance region wins; the rest scrolls.
- **Extension redrawing the host**: do not draw a navigation bar or Cancel button the host provides.
- **Card soup**: start from L0 (spacing and type), climb only with a reason from the style vocabulary.
- **Direction drift across screens**: re-read the Direction brief before every screen.
