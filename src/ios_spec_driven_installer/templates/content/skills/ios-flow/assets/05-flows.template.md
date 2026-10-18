---
spec: 05-flows
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 03-screens/_inventory@X.Y
updated: YYYY-MM-DD
---

# Screen Flow · <App name>

## 1. Entry points

| Entry point | Leads to | Stack built | Source requirement |
|---|---|---|---|
| ENTRY:first-launch | SCR-01 | <…> | F-.. / NFR-.. |
| ENTRY:launch | | | |
| <ENTRY:watch-launch — only when `watch` is a target> | | | |
| <ENTRY:extension — only when an `extension:<type>` target exists> | | | |

Widget / Live Activity taps: <edge `From: SCR-<widget>` `Nav: open-app`, or `ENTRY:widget` / `ENTRY:live-activity` when the widget has no SCR>

## 2. Navigation structure

- iPhone frame: <TabView with n tabs / a single NavigationStack / …> — because <DD/PER>
- Tabs and root stacks:
- Global screens (sheet/fullScreenCover):
- <watch: NavigationStack / vertical paging, root screen — delete if not targeted>
- <widget: tap targets → app screens via open-app — delete if not targeted>
- <extension:<type>: single host-presented screen; completes in place or opens the app — delete if not targeted>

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

<cross-surface edges (widget / extension / watch → iPhone app): Nav: open-app, Data names the deep-link URL or NSUserActivity type / App Group key, plus a "Stack built:" line — see references/navigation-guide.md>

## 4. Overall map

```mermaid
flowchart LR
  launch((launch)) --> SCR01["SCR-01 …"]
```

## Self-check

- ⬜ Every entry point the PRD/NFR mentions has an ENTRY edge (incl. watch-launch / extension when targeted)
- ⬜ Navigation structure settled for every declared surface, with reasons
- ⬜ Every flow traces to F; every edge has From, To, Nav, trigger, data
- ⬜ Every cross-surface edge uses Nav: open-app and names its deep link / handoff payload and the stack built
- ⬜ Every widget/extension screen appears in an edge and states how it ends; every watch screen is reachable from ENTRY:watch-launch
- ⬜ Every sheet/fullScreenCover has a way out
- ⬜ Cancel/error flows exist for tasks that can fail
- ⬜ Mermaid diagrams match the edges
- ⬜ Scan reports no unreachable screen and no dead end

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
