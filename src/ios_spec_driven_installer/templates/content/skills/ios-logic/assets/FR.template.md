---
spec: 06-logic/FR-group
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 05-flows@X.Y
updated: YYYY-MM-DD
---

# FR · <Group name>

Group scope: <which blocks and edges belong to this group>

## Requirements

### FR-NNN · <behaviour, one short sentence>
Trace: SCR-NN.B01
Status: active

WHEN <event> THE SYSTEM SHALL <behaviour>.

#### FR-NNN.AC1 · <name>
Status: active

- Given
- When
- Then

## State machine

| State | Event | Condition | New state | FR |
|---|---|---|---|---|

## Edge cases

| Situation | Expected behaviour | FR |
|---|---|---|

## Self-check

- ⬜ Every FR follows exactly one EARS pattern and describes one behaviour
- ⬜ Every FR has a Trace to an SCR.B or FL.E and ≥ 1 measurable AC
- ⬜ No Swift code or implementation details
- ⬜ Relevant NFRs have become FRs
- ⬜ State machine (when behaviour has several states) and edge cases are present
- ⬜ No contradiction with an NFR
- ⬜ Cross-target data FRs (only when optional targets exist) state what is written, where (App Group / WatchConnectivity), the trigger (timeline reload, sync, hand-off pickup) and the failure or conflict rule, and trace the SCR.B or FL.E where it happens
- ⬜ Analytics FRs exist only for a feature KPI or an NFR and name the event from 00-market.md

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
