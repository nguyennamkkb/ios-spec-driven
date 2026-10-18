---
name: ios-flow
description: Step 5/7 of the iOS SwiftUI spec set — connects the screens into user flows (spec/05-flows.md) with entry points, the SwiftUI navigation structure per surface (iPhone TabView/NavigationStack/sheet, watch NavigationStack/paging, host-presented extensions), flows FL and edges FL.E with From/To/Nav (including open-app hand-offs from widgets, extensions and the watch), Mermaid maps, and graph checks (reachable, no dead ends). Use whenever the user wants a screen flow, user flow, navigation map, asks "how do the screens connect", or calls /ios-flow.
---

# ios-flow — Flows and navigation

Position in the chain: **step 5/7** · Reads `01-prd.md` (F, `targets:`), `03-screens/` (SCR, `Surface:`), `04-wireframes/` (controls that trigger screen changes) · Writes `spec/05-flows.md` · Next step: `ios-logic`.

Each `FL.E` edge is a real screen transition the code will have to perform: where it starts, what triggers it, under which condition, with which navigation style, carrying which data. The logic step writes `FR` for exactly these edges, so any vague edge forces the logic step to guess.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; it wins on conflict) and `SKILL_DIR/references/navigation-guide.md`.
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 03-screens 04-wireframes`. Not `approved` → stop and name the blocking file.
3. Read `00-registry.md` for the list of SCR and F. Read `targets:` in the `01-prd.md` frontmatter and the `Surface:` of every SCR. In the wireframes you only need the **Interactions** and **States** sections (where screen changes come from).
4. If `spec/05-flows.md` already exists, this is an **edit**: keep every ID, add edges with `next-id`, bump `version` and add a `## Changelog` row. Never renumber existing edges.

## Process

1. **Entry points** (`## 1. Entry points`): list every way the user gets into the app that the PRD/NFR mentions — `first-launch`, `launch`, `notification`, `widget`, `deeplink`, `shortcut`, `live-activity` — plus `watch-launch` when `watch` is a target and `extension` when an `extension:<type>` target exists. Give the screen each entry leads to and the stack that gets built.
   - A widget or Live Activity tap that opens the iPhone app is either `From: ENTRY:widget` / `From: ENTRY:live-activity`, or an edge `From: SCR-<widget screen>` with `Nav: open-app`. Use the second form when the widget has its own SCR (it usually does), so the widget screen is part of a flow.
2. **Navigation structure** (`## 2. Navigation structure`): settle the overall frame for **each declared surface** and justify it with DD/PER. Follow the project architecture if the project uses its own architecture skill.
   - **iPhone**: TabView or not, how many tabs, which root NavigationStack per tab, which screens are global sheets/fullScreenCovers.
   - **watch** (when targeted): NavigationStack or vertical paging (TabView with `.verticalPage`), which screen is the root; keep it shallow.
   - **widget** (when targeted): no in-widget navigation; list which tap targets open which app screen (`open-app`).
   - **extension** (each `extension:<type>`): a single screen presented by the host app (`From: ENTRY:extension`); it either completes in place and returns to the host, or opens the app (`open-app`).
3. **Flows** `FL-NN` (IDs from `trace.py next-id FL`): each flow serves one F or one journey (onboarding, daily check-in…), with `Trace:` to F. Inside a flow, each transition is an edge `FL-NN.ENN` (ID from `next-id FL-NN.E`) with:
   - `From:` `SCR-xx` or `ENTRY:<name>` · `To:` `SCR-yy` · `Nav:` one of `push`, `sheet`, `fullScreenCover`, `tab`, `replace`, `pop`, `dismiss`, `open-app`.
   - Body: trigger (which wireframe control/slot), condition, data passed along, and the **way back**.
   - Cancel and error paths are edges too — do not draw only the happy path.
   - **Cross-surface edges** (widget, extension or watch → iPhone app) use `Nav: open-app` and state the deep-link URL or handoff payload (`NSUserActivity` type, App Group key) plus the stack the app builds on arrival.
4. **Roots and reachability**: widget and extension screens are roots — the system enters them, so they need no incoming edge from another SCR, but each must appear in at least one edge and state how it ends (`open-app` edge, or completion back to the host written on its `ENTRY:extension` edge). Watch screens must be reachable from an `ENTRY:watch-launch` edge.
5. **Overall map** (`## 4. Overall map`): one Mermaid diagram for the whole app, and a small one for each complex flow. Name nodes without hyphens (`SCR02["SCR-02 Check-in"]`) so Mermaid does not misread them. Group surfaces with `subgraph` when there is more than one.
6. Run `trace.py scan`: the script checks that every SCR appears in some edge, is reachable from an ENTRY (or is a widget/extension root), and that screens entered by `fullScreenCover`/`replace` have a way out.

## Self-check

- Every entry point the PRD/NFR mentions has an `ENTRY:` edge (incl. `watch-launch` / `extension` when those targets exist).
- The navigation structure is settled for every declared surface, with reasons.
- Every flow traces to F; every edge has From, To, Nav, trigger and data.
- Every cross-surface edge uses `Nav: open-app` and names its deep link or handoff payload and the stack built in the app.
- Every widget/extension screen appears in an edge and states how it ends (`open-app` or completion back to the host); every watch screen is reachable from `ENTRY:watch-launch`.
- Every sheet/fullScreenCover has a `dismiss` edge or another way out.
- Cancel/error flows exist for tasks that can fail.
- The Mermaid diagrams match the defined edges.
- The scan reports no unreachable screen and no dead end.

## Output

Copy `SKILL_DIR/assets/05-flows.template.md` to `spec/05-flows.md` and fill it. Keep the template's `##` headings exactly — the script checks them.

## End of step (gate)

1. Set `status: review` (never set `approved` yourself), run `trace.py scan`, fix every `[flow]` error.
2. Present: navigation structure per surface, list of flows (ID, F, edge count), cross-surface edges, overall map, open questions.
3. Stop and wait for approval. Next step: `ios-logic`.

## Common traps

- **Happy path only**: forgetting cancel, errors, lost permissions, signing in again.
- **Sheet overuse**: multi-step tasks as sheets stacked on sheets. See `navigation-guide.md`.
- **Orphan screens**: listed in the inventory but no edge leads there — usually settings or permission screens.
- **Silent hand-off**: a widget or extension edge with no deep link or payload, so the app cannot know which screen and record to open.
- **Navigation inside a widget or extension**: widgets have no stacks and extensions show one host-presented screen; deeper work belongs in the app via `open-app`.
- **Adding new screens** so a flow "closes" → file a CR for step 3; do not create SCR yourself.
