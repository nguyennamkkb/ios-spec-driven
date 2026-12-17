---
spec: 06-logic/FR-group
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 03-wireframes/WF-SCR-NN-slug@X.Y   # one line per screen whose blocks this group traces
  - 05-flows@X.Y
updated: YYYY-MM-DD
---

# FR · <Group name>

Group scope: <which blocks and edges belong to this group>

## Requirements

### FR-NNN · <behaviour, one short sentence>
Trace: SCR-NN.B01
Data: DM-01
Status: active

WHEN <event> THE SYSTEM SHALL <behaviour>.

<!-- One behaviour per FR: one WHEN/WHILE/IF clause, one Trace. A state gets its own FR. -->

#### FR-NNN.AC1 · <name>
Status: active

- Given
- When
- Then

## Logic diagram

<!-- Mermaid map of this group: every node label opens with its ID, so the next agent reads the
     graph instead of the prose. Hit the alias rule: ALIAS["ID · words"] — dashes and dots stay
     inside the label, the alias replaces them with _ (FR_034, WF_SCR_08_S_empty, FL_02_E03). -->

``mermaid
flowchart TD
  FR_NNN["FR-NNN · <behaviour>"] -->|tap| FL_02_E03
  FL_02_E03["FL-02.E03 · <edge>"] --> FR_NNN_AC1["FR-NNN.AC1 · <criterion>"]
  FR_NNN --> WF_SCR_08_S_empty["WF-SCR-08.S-empty · <state>"]
  FR_NNN --> DM_01["DM-01 · <entity>"]
``

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|

## Self-check

- ⬜ Every FR follows exactly one EARS pattern and describes one behaviour
- ⬜ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ⬜ Every non-default state, FBK and TIP of this group is named by an FR with its cause, copy keys and way out
- ⬜ Open-app and data-entry edges, onboarding answers and permission results of this group have FRs
- ⬜ No code or implementation details
- ⬜ Relevant NFRs have become FRs
- ⬜ State machine (when behaviour has several states) and edge cases are present
- ⬜ No contradiction with an NFR
- ⬜ Every edge case that shows something the screen's `## States` lacks has a CR and a 00-figma-todo.md row
- ⬜ Cross-target data FRs (only when optional targets exist) state what is written, where (`shared-storage` / `device-sync`), the trigger (timeline reload, sync, hand-off pickup) and the failure or conflict rule, and trace the SCR.B or FL.E where it happens
- ⬜ Analytics FRs exist only for a feature KPI or an NFR and name the event from 00-market.md

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
