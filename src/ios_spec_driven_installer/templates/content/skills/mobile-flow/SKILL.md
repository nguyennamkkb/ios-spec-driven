---
name: mobile-flow
description: Step 5/7 of the mobile spec set (iOS or Android) — connects the screens into user flows (spec/05-flows.md) with entry points, the SwiftUI navigation structure per surface (phone `tab-navigation`/`stack-navigation`/sheet, watch `stack-navigation`/paging, host-presented extensions), flows FL and edges FL.E with From/To/Nav (including open-app hand-offs from widgets, extensions and the watch), Mermaid maps, graph checks (reachable, no dead ends), and the same flows in the Figma file: prototype links on the screen frames and the flow board 00 · Flow · Overall map. Use whenever the user wants a screen flow, user flow, navigation map, asks "how do the screens connect", or calls /mobile-flow.
---

# mobile-flow — Flows and navigation

Position in the chain: **step 5/7** · Reads `01-prd.md` (F, `targets:`), `03-wireframes/` (SCR, `Surface:`, `Order`, the `## Interactions` that trigger screen changes, `## Figma index`) and the Figma file · Writes `spec/05-flows.md`, the Figma prototype links and flow board, rows of `00-figma-todo.md` · Next step: `mobile-logic`.

Each `FL.E` edge is a real screen transition the code will have to perform: where it starts, what triggers it, under which condition, with which navigation style, carrying which data. The logic step writes `FR` for exactly these edges, so any vague edge forces the logic step to guess.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; it wins on conflict) and `SKILL_DIR/references/navigation-guide.md`.
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 03-wireframes 04-screens`. Not `approved` → stop and name the blocking file.
3. Read `00-registry.md` for the list of SCR and F. Read `targets:` in the `01-prd.md` frontmatter, the `Order` column of `03-wireframes/_inventory.md` and the `Surface:` of every SCR. In the wireframe documents you only need the **Interactions**, **States** and **Figma index** sections (where screen changes come from, and the node of each control).
4. **Figma:** invoke the `figma-agent-tools` skill and the `figma-ui-flow` skill (`references/file-standards.md` §5.1 for the flow board); `figma_status` to connect. No connection → write `05-flows.md`, keep `status: draft` and tell the user that Process step 8 (Into Figma) waits for the file. These skills ship with the figma-agent-UI project, not with this toolkit; one of them missing → **stop**, name it, and ask the user to install it from figma-agent-UI. Then check the open file's key equals `figma:` in `02-design-direction.md`; a different file → **stop** and ask (conventions 13.4).
5. If `spec/05-flows.md` already exists, this is an **edit**: keep every ID, add edges with `next-id`, bump `version` and add a `## Changelog` row. Never renumber existing edges.

## Process

1. **Entry points** (`## 1. Entry points`): list every way the user gets into the app that the PRD/NFR mentions — `first-launch`, `launch`, `notification`, `widget`, `deeplink`, `shortcut`, `ongoing-activity` — plus `wearable-launch` when `wearable` is a target and `extension` when an `extension:<kind>` target exists. Give the screen each entry leads to and the stack that gets built.
   - A widget or `ongoing-activity` tap that opens the phone app is either `From: ENTRY:widget` / `From: ENTRY:ongoing-activity`, or an edge `From: SCR-<widget screen>` with `Nav: open-app`. Use the second form when the widget has its own SCR (it usually does), so the widget screen is part of a flow.
2. **Navigation structure** (`## 2. Navigation structure`): settle the overall frame for **each declared surface** and justify it with DD/PER.
   - **phone**: `tab-navigation` or not, how many tabs, which root `stack-navigation` per tab, which screens are global sheets/`modal-full`. First launch follows the inventory's `Order`: splash (when there is one) → the onboarding screens in order → `replace` → home.
   - **watch** (when targeted): `stack-navigation` or vertical paging (`tab-navigation` with `.verticalPage`), which screen is the root; keep it shallow.
   - **widget** (when targeted): no in-widget navigation; list which tap targets open which app screen (`open-app`).
   - **extension** (each `extension:<kind>`): a single screen presented by the host app (`From: ENTRY:extension`); it either completes in place and returns to the host, or opens the app (`open-app`).
3. **Edge work list**: go through every wireframe's `## Interactions` and list each row whose Result is `→ SCR-NN` (plus system gestures that leave the screen: swipe back, swipe to dismiss). Each becomes an edge; the script fails a `→ SCR-NN` with no edge from that screen to `SCR-NN`. Every Must/Should F sits in at least one flow.
4. **Flows** `FL-NN` (IDs from `trace.py next-id FL`): each flow serves one F or one journey (onboarding, daily check-in…), with `Trace:` to F. Inside a flow, each transition is an edge `FL-NN.ENN` (ID from `next-id FL-NN.E`) with:
   - `From:` `SCR-xx` or `ENTRY:<name>` · `To:` `SCR-yy` · `Nav:` one of `push`, `modal`, `modal-full`, `tab`, `replace`, `pop`, `dismiss`, `open-app`.
   - Body: trigger (which wireframe control/slot), condition, data passed along, and the **way back**.
   - Cancel and error paths are edges too — do not draw only the happy path.
   - **Cross-surface edges** (widget, extension or watch → phone app) use `Nav: open-app` and state the deep-link URL or handoff payload (`handoff-payload` type, `shared-storage` key) plus the stack the app builds on arrival.
   - **A state the screen does not have**: when an edge lands on or starts from a state missing from the screen's `WF.S` states (permission denied, offline, locked), keep the edge, add a `CR` for step 3 (conventions 10.2) and a row in `00-figma-todo.md` (13.5). Never add the state to the wireframe document yourself.
5. **Roots and reachability**: widget and extension screens are roots — the system enters them, so they need no incoming edge from another SCR, but each must appear in at least one edge and state how it ends (`open-app` edge, or completion back to the host written on its `ENTRY:extension` edge). Watch screens must be reachable from an `ENTRY:wearable-launch` edge.
6. **Overall map** (`## 4. Overall map`): one Mermaid diagram for the whole app, and a small one for each complex flow. Name nodes without hyphens (`SCR02["SCR-02 Check-in"]`) so Mermaid does not misread them. Group surfaces with `subgraph` when there is more than one.
7. Run `trace.py scan`: the script checks that every SCR appears in some edge, is reachable from an ENTRY (or is a widget/extension root), that screens entered by `modal-full`/`replace` or by a `modal` have a way out, and that every interaction opening a screen has its edge.
8. **Into Figma** (`navigation-guide.md` section "Figma"): wire every `FL.E` with `set_interactions` on the `Default` frames of the first declared appearance, set one flow start per `FL` from its `ENTRY:` edge, and draw or update the flow board `00 · Flow · Overall map` top-left on `05 · Screens & Flows` so it shows the same edges as the Mermaid map. `screenshot` the board, then write its node id and the wiring count under `## 4. Overall map`. On an edit, rewire only the edges that changed.

## Self-check

- Every entry point the PRD/NFR mentions has an `ENTRY:` edge (incl. `wearable-launch` / `extension` when those targets exist).
- The navigation structure is settled for every declared surface, with reasons.
- Every flow traces to F; every Must/Should F is in a flow; every edge has From, To, Nav, trigger and data.
- Every `## Interactions` row with `→ SCR-NN` has its edge.
- Every cross-surface edge uses `Nav: open-app` and names its deep link or handoff payload and the stack built in the app.
- Every widget/extension screen appears in an edge and states how it ends (`open-app` or completion back to the host); every watch screen is reachable from `ENTRY:wearable-launch`.
- Every sheet/`modal-full` has a `dismiss` edge or another way out.
- Cancel/error flows exist for tasks that can fail.
- The Mermaid diagrams match the defined edges.
- First launch follows the inventory's `Order` (splash → onboarding → home).
- Every edge is wired in Figma; the flow board matches the Mermaid map and its node id is in `## 4. Overall map`.
- Every missing state an edge needs has a `CR` and a `00-figma-todo.md` row.
- The scan reports no unreachable screen and no dead end.

## Output

Copy `SKILL_DIR/assets/05-flows.template.md` to `spec/05-flows.md` and fill it. Keep the template's `##` headings exactly — the script checks them.

## End of step (gate)

1. Once Process step 8 is done, set `status: review` (never set `approved` yourself), run `trace.py scan`, fix every `[flow]` error.
2. Present: navigation structure per surface, list of flows (ID, F, edge count), cross-surface edges, overall map with a screenshot of the Figma flow board (`select_nodes` to show it), CRs and `00-figma-todo.md` rows raised, open questions.
3. Stop and wait for approval. Next step: `mobile-logic`.

## Common traps

- **Happy path only**: forgetting cancel, errors, lost permissions, signing in again.
- **Sheet overuse**: multi-step tasks as sheets stacked on sheets. See `navigation-guide.md`.
- **Orphan screens**: listed in the inventory but no edge leads there — usually settings or permission screens.
- **Silent hand-off**: a widget or extension edge with no deep link or payload, so the app cannot know which screen and record to open.
- **Navigation inside a widget or extension**: widgets have no stacks and extensions show one host-presented screen; deeper work belongs in the app via `open-app`.
- **Adding new screens or states** so a flow "closes" → file a CR for step 3; do not create SCR or `## States` rows yourself.
- **Spec without Figma**: edges written in `05-flows.md` but not wired in the file, or a flow board that no longer matches the edges — the two sides follow each other the same day (conventions 13.2).
