---
spec: 07-roadmap
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
  - 02-design-direction@X.Y
  - 02-components@X.Y
  - 05-flows@X.Y
  - 06-logic/FR-group@X.Y   # one line per FR file
  - 06-logic/data-model@X.Y
updated: YYYY-MM-DD
---

# Roadmap · <App name>

## 1. Overview

- Phases: <n> · Tasks: <n>
- Coverage: see `00-matrix.md` (FRs with a task: <x>/<y>)
- How to use: feed each phase into `/q-plan` at the level on its `QPlan:` line, together with its "Read before coding" list.

| Release | Phases | Targets | Exit criteria (from PRD release plan) |
|---|---|---|---|
| MVP | PH-01…PH-NN | phone | |
| v1.1 | PH-NN…PH-NN | phone, widget | |

| PH | Name | Release | QPlan | Tasks | Demo when done |
|---|---|---|---|---|---|
| PH-01 | | MVP | L2 | | |

## 2. Dependency graph

``mermaid
flowchart LR
  PH01["PH-01"] --> PH02["PH-02"]
``

## 3. Phases

### PH-01 · <phase name>
Release: MVP
QPlan: L2
Status: active
Progress: pending

- Goal:
- Demo:
- Read before coding: <IDs>

#### PH-01.T01 · <task name>
Trace: NFR-01
Status: active
Progress: pending

### PH-02 · <phase name>
Release: MVP
Depends: PH-01
QPlan: L2
Status: active

- Goal:
- Demo:
- Read before coding:

#### PH-02.T01 · <task name>
Trace: TOK-01
Status: active

## 4. Risks

| Risk | Phase | Mitigation |
|---|---|---|

## Self-check

- ⬜ ≥ 15 phases, each with a goal, demo, Release, Depends, QPlan and ID list
- ⬜ Phases ordered by release (all MVP, then v1.1, …); every Release matches the PRD release plan
- ⬜ MVP coverage: every MVP feature's tasks sit in MVP phases; MVP phases meet the MVP exit criteria
- ⬜ Each optional target has its own phase(s), after the phone slice and shared data it depends on
- ⬜ No padding phase
- ⬜ No phase too big (≤ ~8 tasks, ≤ ~10 FRs)
- ⬜ Every FR is in at least one task; every CMP and every SCR has a task; every task has Trace
- ⬜ Order respects the dependency graph
- ⬜ Has accessibility, test and release-prep phases
- ⬜ Has a risks section

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
