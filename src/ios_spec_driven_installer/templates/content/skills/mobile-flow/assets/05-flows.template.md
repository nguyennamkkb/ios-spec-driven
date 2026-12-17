---
spec: 05-flows
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 03-wireframes/_inventory@X.Y
  - 03-wireframes/WF-SCR-NN-slug@X.Y   # one line per wireframe read
updated: YYYY-MM-DD
---

# Screen Flow · <App name>

## 1. Entry points

| Entry point | Leads to | Stack built | Source requirement |
|---|---|---|---|
| ENTRY:first-launch | SCR-01 | <…> | F-.. / NFR-.. |
| ENTRY:launch | | | |
| <ENTRY:wearable-launch — only when `wearable` is a target> | | | |
| <ENTRY:extension — only when an `extension:<kind>` target exists> | | | |

Widget / `ongoing-activity` taps: <edge `From: SCR-<widget>` `Nav: open-app`, or `ENTRY:widget` / `ENTRY:ongoing-activity` when the widget has no SCR>

## 2. Navigation structure

- Phone frame: <`tab-navigation` with n tabs / a single `stack-navigation` / …> — because <DD/PER>
- Tabs and root stacks:
- Global screens (sheet/`modal-full`):
- <watch: `stack-navigation` / vertical paging, root screen — delete if not targeted>
- <widget: tap targets → app screens via open-app — delete if not targeted>
- <extension:<kind>: single host-presented screen; completes in place or opens the app — delete if not targeted>

## 3. Flows

### FL-01 · <flow name>
Trace: F-01
Status: active

<purpose of the flow, one sentence>

#### FL-01.E01 · <transition name>
From: ENTRY:launch
To: SCR-01
Nav: replace
Status: active

- Trigger:
- Condition:
- Data:
- Way back:

<cross-surface edges (widget / extension / watch → phone app): Nav: open-app, Data names the deep-link URL or `handoff-payload` type / `shared-storage` key, plus a "Stack built:" line — see references/navigation-guide.md>

## 4. Overall map

``mermaid
flowchart LR
  launch((launch)) --> SCR01["SCR-01 …"]
``

- Figma flow board: `00 · Flow · Overall map` · <node id>
- Prototype: <n>/<n> edges wired; flow starts: <FL-01 · name → node id>

## Self-check

- ⬜ Every entry point the PRD/NFR mentions has an ENTRY edge (incl. wearable-launch / extension when targeted)
- ⬜ Navigation structure settled for every declared surface, with reasons
- ⬜ Every flow traces to F; every Must/Should F is in a flow; every edge has From, To, Nav, trigger, data
- ⬜ Every wireframe interaction with → SCR-NN has its edge
- ⬜ Every cross-surface edge uses Nav: open-app and names its deep link / handoff payload and the stack built
- ⬜ Every widget/extension screen appears in an edge and states how it ends; every watch screen is reachable from ENTRY:wearable-launch
- ⬜ Every sheet/`modal-full` has a way out
- ⬜ Cancel/error flows exist for tasks that can fail
- ⬜ Mermaid diagrams match the edges
- ⬜ First launch follows the inventory's Order (splash → onboarding → home)
- ⬜ Every edge is wired in Figma; the flow board matches the Mermaid map and its node id is above
- ⬜ Every missing state an edge needs has a CR and a 00-figma-todo.md row
- ⬜ Scan reports no unreachable screen and no dead end

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
