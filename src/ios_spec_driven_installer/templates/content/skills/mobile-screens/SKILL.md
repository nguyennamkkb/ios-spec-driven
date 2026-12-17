---
name: mobile-screens
description: Step 4/7 of the mobile spec set (iOS or Android) — draws every approved wireframe document (spec/03-wireframes/WF-SCR-NN-<slug>.md) into the Figma file through the figma-agent MCP: one frame per WF.S state and declared appearance inside the screen's own SCR-NN section on 05 · Screens & Flows, keeping the user's drawn screens and step-2 proof screens as the base; self-reviews the frames (audit_design, stress_test, largest-text clone, mobile-ui-master highfi review); then syncs the mapping back — section and frame node ids into the wireframe document (`Figma:`, WF.S `Node:` fields, ## Figma index) and exported art as AST entries in spec/04-screens/_assets.md — and can verify the mapping with trace.py scan --figma <snapshot.json>. Works splash → onboarding (with mobile-onboarding) → home → inner screens, then watch, widget (including ongoing-activity) and extension surfaces. Use whenever the user wants to draw or update screens in Figma, sync Figma back into the spec, or calls /mobile-screens.
---

# mobile-screens — Draw, review, sync

Position in the chain: **step 4/7** · Reads `02-design-direction.md`, `02-components.md`, `03-wireframes/`, `00-figma-todo.md` and the Figma file · Writes the Figma file's screens, the `Figma:` / `Node:` fields and `## Figma index` of `03-wireframes/WF-SCR-*.md`, `spec/04-screens/_assets.md`, rows of `00-figma-todo.md` · Next step: `mobile-flow`.

This step invents nothing semantic: every region, slot, interaction and state is already decided in the wireframe document. Your job is to make the drawing match it exactly — one frame per `WF.S`, copy verbatim, tokens bound — and to make the mapping back to the document exact: the frame **name** is the stable key, the node id is a snapshot re-found by name at every sync.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` — shared rules (states in 3.2, **Figma in 13**, direction in 14, imagery in 15). When it disagrees with this file, it wins.
3. Read `SKILL_DIR/references/figma-draw.md` (draw, review and sync).
4. If `01-prd.md` `targets:` declares `wearable`, `widget` or `extension:*`, also read the wireframe skill's `references/surface-wireframes.md` (`{{IDE_CONFIG_DIR}}skills/mobile-wireframe/references/surface-wireframes.md`).
5. Gate: `python3 SKILL_DIR/scripts/trace.py gate 02-design-direction 02-components 03-wireframes`. Not `approved` → stop and name the blocking file.
6. Read the DD, TOK and CMP lists (names and roles only), plus `## 7. Platform targets` when it exists. Read `## Splash and onboarding`, `## Screen inventory`, `## Feedback surfaces`, `## Tips` and `## Other targets` in `03-wireframes/_inventory.md`, and the open rows of `00-figma-todo.md`.
7. **Figma:** invoke the `figma-agent-tools` skill (tool mechanics) and the `figma-ui-flow` skill (build loop and quality bar); `figma_status` to connect. No connection → stop and say this step waits for the file; do not edit node ids from memory. These skills ship with the figma-agent-UI project, not with this toolkit; one of them missing → **stop**, name it, and ask the user to install it from figma-agent-UI. Then check the open file's key equals `figma:` in `02-design-direction.md`; a different file → **stop** and ask (conventions 13.4).
8. **Direction brief:** read `### Direction brief` in `02-design-direction.md` (with its interaction rules). Re-read it before every screen (conventions 14).

## Order of work

1. **phone splash + onboarding first**, in the inventory's `Order`. Invoke the `mobile-onboarding` skill (its wireframe step) and apply `onboarding-wireframes.md`. When all splash + onboarding screens are drawn and reviewed, **show them to the user before continuing** — this is where style drifts most easily.
2. **Home** (`Kind: home`), then the **inner phone screens**, in `Order`.
3. **Feedback surfaces and tips** (`FBK`, `TIP`) once their screens are drawn — inside the owning screen's section, never loose on the page.
4. **Other surfaces** (`Surface: wearable`, `widget`, `extension:<kind>`), in `Order`, applying `surface-wireframes.md`.

## Draw

Follow `figma-draw.md` sections 1–2 and the `figma-ui-flow` build loop (layout → fill → lock), one screen at a time:

- Work on `05 · Screens & Flows` inside the section `SCR-NN · <Name>` — the screen's own section, named exactly that. One frame per `WF.S` and declared appearance, named `SCR-NN · <Name> · <State>[ · <Dark|Light>]` (conventions 13.3), states as columns.
- A screen the user already drew is **kept** as its `Default` frame: rename it to the standard name, bind its raw values, and build the other states from it (`clone_node`). Never redraw it; a conflict with the document is a `CR`.
- A step 2 proof screen (`Proof · <Name> · …` in the `Direction proof` section on `06 · Explore (WIP)`) is treated the same way: move it to `05 · Screens & Flows`, into its `SCR-NN · <Name>` section, rename each frame to the `SCR-NN` name, and record its placed art in `_assets.md` with `Source: figma <node id>` (conventions 13.6).
- Build from `CMP` instances and bound variables only; text comes verbatim from the document's `## Copy`; images from the `AST` sources (generate via the `asset-generator` skill Part A in Series mode where the slot says `generated`).
- Draw `FBK` and `TIP` frames inside their screen's section (`FBK-NN · <Screen name> · <Event>`, `TIP-NN · <Screen name> · <Target>`). One FBK is one frame: a second copy variant is its own FBK or a second named state of the same frame — never two frames fighting for one id.
- Work down the open rows of `00-figma-todo.md` that belong to the screen.
- A state the drawing seems to need but the document does not declare is **not** drawn: it becomes a `CR` for step 3 (conventions 10.2) and a row in `00-figma-todo.md`. Frame names on the production page never carry `(old)` — superseded frames go to `Archive · …` on `06 · Explore (WIP)`, and ad/explore frames never reuse the `SCR-NN` prefix (use `ADS-NN`).

## Review

Follow `figma-draw.md` section 3. A screen is finished only when all of these are clean:

1. `get_node` on the frames — sizes, gaps and radii match the `TOK` values; fixed sizes kept, children fit.
2. `audit_design` — no raw colour, text style or spacing; every repeated block is a `CMP` instance.
3. `stress_test` — the longest copy from `## Copy` and the smallest screen.
4. **Largest-text check (temporary).** Clone `Default`, set it to the `largest-text` size (AX5), run `stress_test` and one `screenshot`; fix every clipped, overlapping or pushed-off element in the component or the `Default` frame; write one line `Largest text (AX5): <pass / what was fixed>` in the document's Figma review line; then **delete the clone** and the `Stress / …` section `stress_test` left. No frame, node id or `WF.S` is kept (conventions 3.2).
5. `screenshot` each frame → the `mobile-ui-master` skill `mode=review target=highfi` with the Direction brief; fix every BLOCKER and HIGH finding in Figma. A fix that belongs to the system (token, component, document) is made there, not patched into one frame.
6. Compare every frame with its `WF.S` and every string with `## Copy`: a missing state, a changed word or an extra element is fixed in Figma, or — if the drawing is right and the document is wrong — becomes a `CR` for step 3.

## Sync

Follow `figma-draw.md` section 4:

1. `find_nodes` by name for the section and every frame (names are the key; node ids may have changed). Never copy an id from memory or from the previous sync.
2. Write the node ids into the wireframe document: `Figma:` (section id), each `WF.S` `Node:` field, and `## Figma index` (region → CMP → instance node id, plus each state frame's node id). Append the review results to the document's existing `## Direction check` (the `Figma review:` line) — never a second check. Node-id bookkeeping changes neither the document's `version` nor its approval; a design change does (conventions 8, 13.2 rule 3).
3. `export_assets` (1x/2x/3x) for art that lives in Figma → `04-screens/_assets.md` with `Source: figma <node id>`; generated art gets its spec line and `prompt`/`negative` blocks there.
4. Mark done rows in `00-figma-todo.md`; add rows for anything still missing; a disagreement between Figma and the document is a `CR`.
5. When a snapshot tool is available, export a read-only node snapshot (`[{id, name, type, section}]`) and run `trace.py scan --figma <snapshot.json>` — it fails on claimed ids that no longer exist, frames no document claims, and nodes claimed by two screens.

**Subagents.** If screens are drawn by subagents, each brief carries the full Direction brief, the screen's wireframe document, its section name and this process; every returned Figma screen goes through Review above, checked against the Direction brief before acceptance; a drifting frame is redone (conventions 14). Parallel agents pass `page` to every figma-agent call.

## Self-check

- Every `WF.S` has a frame with the standard name in the screen's own `SCR-NN · <Name>` section, in every declared appearance; the user's drawn screen and proof screens are kept as `Default`, never redrawn.
- `audit_design` and `stress_test` clean; largest-text clone checked and deleted; highfi review findings fixed.
- Every string matches `## Copy` verbatim; no placeholder copy, no extra element without a block.
- Sync: `Figma:`, every `WF.S` `Node:` and `## Figma index` filled from a fresh `find_nodes` by name; `00-figma-todo.md` current; `_assets.md` holds every image slot's AST with its source.
- No frame named with `(old)`, no loose FBK/TIP frames, no `SCR-NN` names outside their section, no raw values left unbound without a documented exception.

## End of step (gate)

1. The wireframe documents stay `approved` (node sync is bookkeeping); a document whose drawing forced a semantic change returns to `review` with a version bump (conventions 8).
2. Run `python3 SKILL_DIR/scripts/trace.py scan --layer 04`. Fix every `[figma]`, `[figma-map]` and `[asset]` error.
3. Present: a table (SCR, name, surface, regions, states drawn / required, governing DD), screenshots of the drawn screens (`select_nodes` to show them in Figma), the hierarchy decisions worth discussing, the open rows of `00-figma-todo.md`, CRs raised, scan result.
4. Stop. Ask the user to approve the drawn set. Next step: `mobile-flow` (prototype links are wired there, from these frames).

## Common traps

- **Redrawing the user's screen** → keep it as `Default`, bind it, build the other states from it.
- **Raw values in Figma** → every colour, text style and gap is bound to a variable or style; `audit_design` must be clean before the screen counts as done.
- **Placeholder copy** → text comes verbatim from `## Copy`; "Lorem ipsum" or invented labels fail review.
- **Frames without the standard name / in the wrong section** → sync cannot find them and the mapping breaks. One screen, one section; flows are links, not containers.
- **Stale node ids** → ids move when a frame is redrawn; sync always re-finds by name.
- **Invented states** → a frame the document does not declare is a CR, not a contribution. The document changed first, or the frame is not drawn.
- **Fixing the frame instead of the system** → a fix made only in one frame is lost on the next twenty screens; change the component, token or document.
- **Permission step as a dead end**: declining always has a way forward.
- **Launch screen turned into a splash**: the launch screen only keeps the unchanging parts of the first screen.
- **Widget as a shrunken phone screen**: one glanceable answer per family; `S-placeholder` is mandatory.
- **Watch screen that needs reading**: one glance region wins; the rest scrolls.
- **Extension redrawing the host**: do not draw a navigation bar or Cancel button the host provides.
- **Card soup**: start from L0 (spacing and type), climb only with a reason from the style vocabulary.
- **Direction drift across screens**: re-read the Direction brief before every screen.
