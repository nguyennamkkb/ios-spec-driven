---
spec: 06-logic/data-model
version: 0.1
status: draft
built_from:
  - 01-prd@X.Y
updated: YYYY-MM-DD
---

# Data Model · <App name>

## Entities

### DM-01 · <EntityName>
Trace: FR-001
Status: active

| Field | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | UUID | yes | unique | |

Relations: <to which DM, one-to-many / many-to-many, cascade delete or not>

## Diagram

<!-- Entity map: one node per DM, its label opens with the DM id. Same alias rule as the FR
     diagrams — DM_01["DM-01 · Node"]. -->

``mermaid
flowchart LR
  DM_01["DM-01 · <EntityName>"] -->|1..n| DM_02["DM-02 · <EntityName>"]
``

## Storage

- Technology: <for example local `local-database`> — because NFR-..
- Encryption / protection: <…> — because NFR-..
- Schema migration: <strategy>
- Backup / export: <if the PRD asks for it>
- Shared `shared-storage` (only with `widget` or `extension:*`): <which DM live there, who writes, who reads> — because NFR-..
- Watch-local data (only with `wearable`): <which DM or subset the watch keeps, how long, what syncs> — because NFR-..

## Self-check

- ⬜ Every DM traces to an FR that needs it
- ⬜ Every field has a type and constraints
- ⬜ Storage choice matches the NFRs
- ⬜ Shared `shared-storage` entities and watch-local data are named (only when those targets exist)
- ⬜ A migration strategy exists

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | YYYY-MM-DD | First draft | — |
