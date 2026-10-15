# Function Map — `feature-screens/_function-map.md`

> Step-4 inventory (P0). Scope of this pass (user-approved 2026-10-15): Splash + first-run + Home only (PRD §8 positions 1–7). All other UCs record explicit NOT MAPPED with the reason. `F-XXX` minted ONLY here, frozen afterwards.

## Function inventory

| F-ID | Name (verb+object, never a UI control) | UCs | Type | GoalCrit 1-5 | UserVal 1-5 | Freq 1-5 | Aha 1-5 | DepUnlock 1-5 | Biz 0-5 | Friction 1-5 | Priority P0-P3 | Evidence (PRD/INFERRED/RECOMMENDED) | Depends on (F-IDs) | Screen (FS-XXX + role Primary/Secondary/Supporting) |
|------|----------------------------------------|-----|------|--------------|-------------|----------|-------|---------------|---------|--------------|----------------|-------------------------------------|--------------------|-----------------------------------------------------|
| `F-001` | Grasp product value | `UC-001` | Core | 5 | 4 | 2 | 5 | 1 | 0 | 2 | P0 | PRD | — | `FS-002` Primary |
| `F-002` | Create local profile | `UC-002` | Input | 4 | 4 | 2 | 3 | 4 | 0 | 2 | P0 | PRD | — | `FS-003` Primary |
| `F-003` | Choose reminder window | `UC-003` | Configure | 4 | 4 | 3 | 3 | 4 | 0 | 2 | P0 | PRD | `F-002` | `FS-004` Primary |
| `F-004` | Decide notification permission | `UC-004` | Configure | 4 | 3 | 2 | 2 | 3 | 0 | 3 | P0 | PRD | — | `FS-005` Primary |
| `F-005` | Decide analytics consent | `UC-005` | Configure | 3 | 4 | 1 | 2 | 1 | 0 | 2 | P1 | PRD | — | `FS-006` Primary |
| `F-006` | Skip first-run beat | `UC-002`, `UC-003` | Recovery | 3 | 4 | 2 | 2 | 2 | 0 | 1 | P1 | INFERRED | — | `FS-003` Secondary (profile defaults to anonymous), `FS-004` Secondary (reminder defaults to evening window; contextual: different beat, different default) |
| `F-007` | Route app entry | `UC-001` | System | 5 | 2 | 5 | 1 | 5 | 0 | 1 | P0 | INFERRED | — | `FS-001` Primary |
| `F-008` | View today screen | `UC-018` | Browse | 5 | 4 | 5 | 4 | 5 | 0 | 1 | P0 | PRD | `F-007` | `FS-007` Primary |
| `F-009` | Start check-in from today | `UC-008` | Input | 5 | 5 | 5 | 5 | 5 | 0 | 1 | P0 | PRD | `F-008` | `FS-007` Secondary |

- **Name** is a user-observable capability/outcome (`verb + object`); a button, spinner, card, or animation is never a function.
- **Type** is exactly one of `Core` / `Input` / `Browse` / `Configure` / `Transform` / `Review` / `Manage` / `Share` / `Support` / `System`.
- **Priority bands**: `P0` iff `GoalCrit ≥ 4` or a hard constraint applies; a required dependency of a `P0` function is at least `P1`. `Friction` is a placement penalty only.
- **Evidence** is exactly one of `PRD` / `INFERRED` / `RECOMMENDED`; `F-006`/`F-007` are INFERRED (first-run skip and entry routing are required by the G1 flow but named by this map, not quoted from PRD prose).

## Audit 1 — Duplicates

No DUPLICATE pairs. `F-004` (decide on the rationale screen) vs the OS system prompt outcome: VARIANT of one decision — consolidated into `F-004` (the screen owns the decision; the OS prompt is its mechanism, decided at Stage 5). `F-006` on two screens: CONTEXTUAL_DUPLICATE with per-beat defaults recorded above.

## Audit 2 — Missing (trigger → input → decision → action → result → confirm → next)

G1 chain walked: trigger (install/launch → `F-007`) → value input-free (`F-001`) → profile input (`F-002`) → cadence decision (`F-003`) → permission decision (`F-004`) → consent decision (`F-005`) → skip recovery per beat (`F-006`) → today result (`F-008`) → check-in handoff (`F-009`). No missing link inside the approved scope.

## Audit 3 — Coverage (every UC maps to ≥1 function, or explicit NOT MAPPED)

Mapped: `UC-001`, `UC-002`, `UC-003`, `UC-004`, `UC-005`, `UC-008`, `UC-018`.
NOT MAPPED (deferred — outside the user-approved scope of Splash + first-run + Home; parked for the full 52-screen pass, never silently dropped): `UC-006`, `UC-007`, `UC-009`, `UC-010`, `UC-011`, `UC-012`, `UC-013`, `UC-014`, `UC-015`, `UC-016`, `UC-017`, `UC-019`, `UC-020`, `UC-021`, `UC-022`, `UC-023`, `UC-024`, `UC-025`, `UC-026`, `UC-027`, `UC-028`, `UC-029`, `UC-030`, `UC-031`, `UC-032`, `UC-033`, `UC-034`, `UC-035`, `UC-036`, `UC-037`, `UC-038`, `UC-039`, `UC-040`, `UC-041`, `UC-042`, `UC-043`, `UC-044`.

## Audit 4 — Overload flags

No OVERLOADED screen: each of `FS-001`–`FS-007` carries one primary goal in one context (single promise/ask per first-run beat; Today carries state + one handoff, which is one decision not two).
