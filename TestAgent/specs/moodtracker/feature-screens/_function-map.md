# Function Map — `feature-screens/_function-map.md`

> **Step-4 inventory (P0).** Built by `project-docs-feature-screens` from approved PRD + Design Direction BEFORE any per-screen file, and frozen afterwards: `F-XXX` (`F-NNN` sequential) is minted ONLY here and never re-minted or renumbered downstream. One file per project, flat — never split per screen. Presentation (sheet / fullscreen / inline) is NOT decided here — Step 6 decides.

## Function inventory

| F-ID | Name (verb+object, never a UI control) | UCs | Type | GoalCrit 1-5 | UserVal 1-5 | Freq 1-5 | Aha 1-5 | DepUnlock 1-5 | Biz 0-5 | Friction 1-5 | Priority P0-P3 | Evidence | Depends on | Screen |
|------|----------------------------------------|-----|------|--------------|-------------|----------|-------|---------------|---------|--------------|----------------|----------|------------|--------|
| `F-001` | Log emotion anchor | `UC-001` | Input | 5 | 5 | 5 | 4 | 5 | 0 | 1 | P0 | PRD | — | `FS-004` Primary |
| `F-002` | Log energy level | `UC-002` | Input | 5 | 5 | 5 | 4 | 5 | 0 | 1 | P0 | PRD | `F-001` | `FS-005` Primary |
| `F-003` | Save check-in entry offline | `UC-003` | Core | 5 | 5 | 5 | 3 | 5 | 0 | 1 | P0 | PRD | `F-001`, `F-002` | `FS-008` Primary |
| `F-004` | Edit today's entry | `UC-004` | Manage | 4 | 4 | 3 | 2 | 1 | 0 | 2 | P0 | PRD | `F-003` | `FS-014` Secondary |
| `F-005` | Delete today's entry | `UC-004` | Manage | 3 | 3 | 2 | 1 | 0 | 0 | 2 | P1 | PRD | `F-003` | `FS-014` Secondary |
| `F-006` | Attach tags to entry | `UC-002` | Input | 4 | 5 | 5 | 4 | 5 | 0 | 1 | P0 | PRD | `F-001` | `FS-006` Primary |
| `F-007` | Create custom tag | `UC-002` | Configure | 3 | 4 | 2 | 3 | 2 | 0 | 2 | P1 | PRD | `F-006` | `FS-006` Secondary |
| `F-008` | Write free journal | `UC-005` | Input | 4 | 5 | 3 | 4 | 3 | 1 | 2 | P0 | PRD | `F-003` | `FS-007` Primary |
| `F-009` | Answer guided prompt | `UC-006` | Input | 4 | 5 | 3 | 5 | 3 | 4 | 2 | P0 | PRD | `F-008` | `FS-007` Primary |
| `F-010` | View week/month charts | `UC-007` | Browse | 4 | 4 | 4 | 3 | 2 | 0 | 1 | P0 | PRD | `F-003` | `FS-011` Primary |
| `F-011` | Browse calendar heatmap | `UC-008` | Browse | 3 | 4 | 3 | 3 | 1 | 0 | 1 | P1 | PRD | `F-003` | `FS-012` Primary |
| `F-012` | Inspect tag correlation | `UC-009` | Review | 5 | 5 | 3 | 5 | 3 | 4 | 2 | P0 | PRD | `F-006`, `F-003` | `FS-009` Primary |
| `F-013` | Inspect sleep correlation | `UC-010` | Review | 4 | 4 | 2 | 5 | 2 | 4 | 3 | P0 | PRD | `F-003` | `FS-010` Primary |
| `F-014` | Read weekly report | `UC-011` | Review | 5 | 5 | 2 | 5 | 4 | 5 | 1 | P0 | PRD | `F-012` | `FS-013` Primary |
| `F-015` | Receive burnout warning | `UC-012` | System | 4 | 5 | 1 | 5 | 2 | 4 | 1 | P1 | PRD | `F-003` | `FS-021` Primary |
| `F-016` | Complete breathing session | `UC-013` | Core | 4 | 4 | 2 | 4 | 1 | 3 | 1 | P1 | PRD | `F-015` | `FS-022` Primary |
| `F-017` | Configure smart reminder | `UC-014` | Configure | 4 | 4 | 1 | 2 | 4 | 0 | 2 | P0 | PRD | — | `FS-016` Primary |
| `F-018` | Sustain recovery streak | `UC-015` | System | 3 | 4 | 5 | 3 | 1 | 1 | 1 | P1 | PRD | `F-003` | `FS-003` Secondary |
| `F-019` | Start free trial | `UC-016` | Manage | 4 | 3 | 1 | 2 | 5 | 5 | 2 | P0 | PRD | — | `FS-017` Primary |
| `F-020` | Manage subscription | `UC-017` | Manage | 4 | 3 | 1 | 1 | 1 | 5 | 2 | P0 | PRD | `F-019` | `FS-018` Primary |
| `F-021` | Unlock paid feature | `UC-018` | System | 4 | 4 | 2 | 3 | 4 | 5 | 2 | P0 | PRD | `F-019` | `FS-017` Secondary |
| `F-022` | Sync health data | `UC-019` | System | 3 | 4 | 1 | 3 | 3 | 2 | 3 | P1 | PRD | — | `FS-002` Secondary |
| `F-023` | Share mindful minutes | `UC-020` | Share | 3 | 3 | 2 | 2 | 1 | 1 | 2 | P1 | PRD | `F-016` | `FS-022` Secondary |
| `F-024` | Sync entries via cloud | `UC-021` | System | 3 | 4 | 5 | 1 | 2 | 2 | 3 | P1 | PRD | `F-003` | `FS-019` Secondary |
| `F-025` | Log from widget | `UC-022` | Input | 3 | 4 | 4 | 3 | 2 | 2 | 1 | P1 | PRD | `F-003` | `FS-023` Primary |
| `F-026` | Log from Watch | `UC-022` | Input | 3 | 4 | 3 | 4 | 2 | 2 | 1 | P1 | PRD | `F-003` | `FS-024` Primary |
| `F-027` | Complete onboarding consent | `UC-023` | Configure | 5 | 3 | 1 | 1 | 5 | 0 | 1 | P0 | PRD | — | `FS-002` Primary |
| `F-028` | Export entries PDF | `UC-024` | Share | 3 | 4 | 1 | 3 | 1 | 4 | 2 | P1 | PRD | `F-003` | `FS-025` Primary |
| `F-029` | Delete all data | `UC-025` | Manage | 4 | 3 | 1 | 1 | 0 | 0 | 2 | P0 | PRD | — | `FS-020` Primary |
| `F-030` | Open crisis resources | `UC-025` | Support | 5 | 4 | 1 | 1 | 0 | 0 | 1 | P0 | PRD | — | `FS-026` Primary |
| `F-031` | Launch app cold | `UC-003` | System | 4 | 3 | 5 | 1 | 5 | 0 | 1 | P0 | INFERRED | — | `FS-001` Primary |
| `F-032` | Search journal entries | `UC-005` | Browse | 3 | 4 | 2 | 2 | 1 | 1 | 1 | P1 | INFERRED | `F-008` | `FS-014` Primary |
| `F-033` | Edit journal entry | `UC-005` | Manage | 3 | 4 | 2 | 1 | 0 | 1 | 2 | P1 | INFERRED | `F-008` | `FS-015` Primary |
| `F-034` | Configure app preferences | `UC-021` | Configure | 2 | 3 | 1 | 1 | 0 | 0 | 1 | P2 | INFERRED | — | `FS-019` Primary |
| `F-035` | Revoke data consent | `UC-025` | Manage | 4 | 4 | 1 | 2 | 0 | 0 | 1 | P0 | INFERRED | — | `FS-020` Secondary |

## Audit 1 — Duplicates

- `F-004` vs `F-033`: VARIANT — entry-metadata edit (FS-014) vs journal-text edit (FS-015); different object stage, kept separate.
- `F-025` vs `F-026`: CONTEXTUAL_DUPLICATE — widget vs Watch capture; different device context, both kept (P1).
- No full DUPLICATE rows.

## Audit 2 — Missing (trigger → input → decision → action → result → confirm → next)

- Chain walked per GF-001..GF-009; added `F-031` (launch), `F-032` (search — review leg of journal goal), `F-033` (journal edit — manage leg). Confirm legs covered by `F-003` success state. No further gaps.

## Audit 3 — Coverage (every UC maps to ≥1 function, or explicit NOT MAPPED)

- UC-001→F-001; UC-002→F-002,F-006,F-007; UC-003→F-003,F-031; UC-004→F-004,F-005; UC-005→F-008,F-032,F-033; UC-006→F-009; UC-007→F-010; UC-008→F-011; UC-009→F-012; UC-010→F-013; UC-011→F-014; UC-012→F-015; UC-013→F-016; UC-014→F-017; UC-015→F-018; UC-016→F-019; UC-017→F-020; UC-018→F-021; UC-019→F-022; UC-020→F-023; UC-021→F-024; UC-022→F-025,F-026; UC-023→F-027; UC-024→F-028; UC-025→F-029,F-030. Zero NOT MAPPED.

## Audit 4 — Overload flags

- No OVERLOADED screens: Home stream separates composer (FS-003..008) into stepped check-in screens; analytics split across FS-009..013; settings split across FS-016..020. Largest action count is FS-006 (4 actions, single goal) — within bounds.
