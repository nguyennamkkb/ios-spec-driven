# Function Map — `feature-screens/_function-map.md`

> **Step-4 inventory (P0).** Built by `project-docs-feature-screens` from approved PRD + Design Direction BEFORE any per-screen file, and frozen afterwards: `F-XXX` (`F-NNN` sequential) is minted ONLY here and never re-minted or renumbered downstream. One file per project, flat — never split per screen. Presentation (sheet / fullscreen / inline) is NOT decided here — Step 5 decides. Missing information stays `DEFERRED: <question>` — never invented.
>
> Frozen: 2026-10-12. 64 functions, UC-001…UC-035 all covered (see Audit 3).

## Function inventory

| F-ID | Name (verb+object, never a UI control) | UCs | Type | GoalCrit 1-5 | UserVal 1-5 | Freq 1-5 | Aha 1-5 | DepUnlock 1-5 | Biz 0-5 | Friction 1-5 | Priority P0-P3 | Evidence (PRD/INFERRED/RECOMMENDED) | Depends on (F-IDs) | Screen (FS-XXX + role Primary/Secondary/Supporting) |
|------|----------------------------------------|-----|------|--------------|-------------|----------|-------|---------------|---------|--------------|----------------|-------------------------------------|--------------------|-----------------------------------------------------|
| `F-001` | Log mood entry | `UC-001` | Core | 5 | 5 | 5 | 3 | 4 | 0 | 1 | P0 | PRD | — | `FS-006` Primary |
| `F-002` | Log entry via widget | `UC-016` | Core | 5 | 4 | 4 | 3 | 3 | 0 | 2 | P0 | PRD | `F-001` | `FS-006` Secondary |
| `F-003` | Enrich entry with tags-energy-sleep-stress | `UC-004`, `UC-005` | Input | 5 | 4 | 4 | 2 | 3 | 0 | 2 | P0 | PRD | `F-001` | `FS-007` Primary |
| `F-004` | Attach journal note | `UC-006` | Input | 4 | 4 | 3 | 2 | 2 | 0 | 2 | P0 | PRD | `F-001` | `FS-007` Secondary |
| `F-005` | Attach photo-voice media | `UC-007` | Input | 4 | 3 | 3 | 3 | 2 | 0 | 3 | P0 | PRD | `F-001` | `FS-008` Primary |
| `F-006` | Edit saved entry | `UC-003` | Manage | 4 | 4 | 2 | 1 | 2 | 0 | 2 | P0 | PRD | `F-001` | `FS-013` Primary |
| `F-007` | Delete entry with undo | `UC-003` | Recovery | 4 | 3 | 2 | 1 | 1 | 0 | 2 | P0 | PRD | `F-001` | `FS-012` Primary |
| `F-008` | Browse multi-entry day | `UC-002` | Browse | 4 | 3 | 3 | 1 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-024` Primary |
| `F-009` | Browse calendar month | `UC-002` | Browse | 4 | 3 | 4 | 2 | 3 | 0 | 1 | P0 | PRD | `F-001` | `FS-023` Primary |
| `F-010` | Review weekly chart | `UC-008` | Review | 5 | 5 | 4 | 3 | 3 | 0 | 1 | P0 | PRD | `F-001` | `FS-015` Primary |
| `F-011` | Review monthly chart | `UC-008` | Review | 5 | 4 | 3 | 3 | 3 | 0 | 1 | P0 | PRD | `F-001` | `FS-016` Primary |
| `F-012` | Review yearly trend | `UC-009` | Review | 4 | 3 | 2 | 3 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-017` Primary |
| `F-013` | Explore Year in Pixels | `UC-009` | Browse | 4 | 5 | 3 | 5 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-018` Primary |
| `F-014` | Review mood counts | `UC-010` | Review | 4 | 4 | 3 | 3 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-019` Primary |
| `F-015` | Filter timeline by mood | `UC-010` | Browse | 3 | 3 | 2 | 2 | 2 | 0 | 2 | P1 | PRD | `F-014` | `FS-019` Secondary |
| `F-016` | Review activity correlation | `UC-011` | Review | 4 | 4 | 3 | 4 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-020` Primary |
| `F-017` | Select activity for correlation | `UC-011` | Input | 3 | 3 | 3 | 2 | 1 | 0 | 2 | P1 | PRD | `F-016` | `FS-020` Secondary |
| `F-018` | Review correlation insight | `UC-011` | Review | 3 | 3 | 2 | 4 | 1 | 0 | 1 | P1 | PRD | `F-016` | `FS-021` Primary |
| `F-019` | View weekly insight report | `UC-012` | Review | 5 | 4 | 3 | 4 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-022` Primary |
| `F-020` | View monthly insight report | `UC-034` | Review | 4 | 4 | 2 | 4 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-051` Primary |
| `F-021` | Generate AI summary | `UC-035` | Core | 4 | 4 | 2 | 5 | 2 | 0 | 2 | P0 | PRD | `F-001` | `FS-052` Primary |
| `F-022` | Check habit for today | `UC-013` | Core | 5 | 4 | 5 | 2 | 3 | 0 | 1 | P0 | PRD | — | `FS-025` Primary |
| `F-023` | Backfill missed habit day | `UC-013` | Recovery | 4 | 3 | 2 | 2 | 1 | 0 | 2 | P0 | PRD | `F-022` | `FS-026` Primary |
| `F-024` | Review habit statistics | `UC-014` | Review | 4 | 3 | 3 | 3 | 2 | 0 | 1 | P0 | PRD | `F-022` | `FS-026` Secondary |
| `F-025` | Create habit | `UC-013` | Manage | 4 | 3 | 2 | 2 | 2 | 0 | 2 | P0 | PRD | — | `FS-028` Primary |
| `F-026` | Edit-archive habit | `UC-013`, `UC-014` | Manage | 3 | 3 | 2 | 1 | 1 | 0 | 2 | P1 | PRD | `F-025` | `FS-029` Primary |
| `F-027` | View streak counters | `UC-015` | Review | 5 | 4 | 4 | 3 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-034` Primary |
| `F-028` | Observe Live Activity streak | `UC-018` | System | 3 | 3 | 3 | 2 | 2 | 0 | 2 | P1 | PRD | `F-027` | `FS-034` Secondary |
| `F-029` | Configure reminders | `UC-017` | Configure | 4 | 4 | 3 | 2 | 2 | 0 | 2 | P0 | PRD | — | `FS-033` Primary |
| `F-030` | Toggle reminder | `UC-017` | Configure | 3 | 3 | 4 | 1 | 1 | 0 | 1 | P1 | PRD | `F-029` | `FS-032` Primary |
| `F-031` | Observe quiet hours | `UC-017` | System | 4 | 3 | 5 | 1 | 2 | 0 | 1 | P0 | PRD | `F-029` | `FS-045` Primary |
| `F-032` | Manage notification settings | `UC-017` | Configure | 3 | 3 | 2 | 1 | 1 | 0 | 1 | P1 | PRD | `F-029` | `FS-045` Secondary |
| `F-033` | Pair watch and guide complications | `UC-019`, `UC-020` | Configure | 4 | 3 | 1 | 2 | 3 | 0 | 2 | P0 | PRD | — | `FS-047` Primary |
| `F-034` | Log mood on watch | `UC-019` | Core | 5 | 4 | 4 | 3 | 2 | 0 | 1 | P0 | PRD | `F-001` | `FS-048` Primary |
| `F-035` | Read complication state | `UC-020` | Review | 3 | 3 | 4 | 2 | 1 | 0 | 1 | P1 | PRD | `F-034` | `FS-048` Secondary |
| `F-036` | Transfer watch offline queue | `UC-021` | System | 5 | 4 | 3 | 1 | 3 | 0 | 2 | P0 | PRD | `F-034` | `FS-048` Supporting |
| `F-037` | Browse watch history | `UC-019` | Browse | 2 | 2 | 2 | 1 | 1 | 0 | 1 | P1 | PRD | `F-034` | `FS-049` Primary |
| `F-038` | Open widget gallery help | `UC-016` | Support | 2 | 2 | 1 | 2 | 1 | 0 | 1 | P1 | PRD | `F-002` | `FS-050` Primary |
| `F-039` | Browse timeline | `UC-022` | Browse | 5 | 4 | 5 | 2 | 3 | 0 | 1 | P0 | PRD | `F-001` | `FS-010` Primary |
| `F-040` | Search entries | `UC-022` | Browse | 4 | 4 | 3 | 3 | 2 | 0 | 1 | P0 | PRD | `F-039` | `FS-011` Primary |
| `F-041` | View entry detail | `UC-023` | Review | 4 | 4 | 4 | 2 | 2 | 0 | 1 | P0 | PRD | `F-039` | `FS-012` Secondary |
| `F-042` | Share chart image | `UC-024` | Share | 4 | 4 | 2 | 4 | 1 | 0 | 1 | P0 | PRD | `F-010` | `FS-039` Primary |
| `F-043` | Export PDF-CSV report | `UC-024` | Share | 3 | 4 | 1 | 3 | 1 | 2 | 2 | P1 | PRD | `F-042` | `FS-039` Secondary |
| `F-062` | Confirm saved entry toast | `UC-001` | Core | 5 | 5 | 5 | 3 | 4 | 0 | 1 | P0 | PRD | `F-001` | `FS-009` Supporting |
| `F-063` | Open weekly chart from dashboard | `UC-008` | Review | 5 | 5 | 4 | 3 | 3 | 0 | 1 | P0 | PRD | `F-010` | `FS-014` Supporting |
| `F-064` | Review habit statistics monthly grid | `UC-014` | Review | 4 | 3 | 3 | 3 | 2 | 0 | 1 | P0 | PRD | `F-022` | `FS-027` Supporting |
| `F-044` | Pass launch gate | `UC-025` | System | 4 | 3 | 5 | 1 | 3 | 0 | 1 | P0 | PRD | — | `FS-001` Primary |
| `F-045` | Enable privacy lock | `UC-025` | Configure | 4 | 4 | 2 | 2 | 2 | 0 | 1 | P0 | PRD | `F-044` | `FS-042` Primary |
| `F-046` | Review local backup status | `UC-026` | Support | 3 | 3 | 2 | 1 | 1 | 0 | 1 | P2 | PRD | — | `FS-043` Primary |
| `F-047` | Authorize HealthKit sync | `UC-027` | Configure | 4 | 4 | 1 | 2 | 3 | 0 | 2 | P0 | PRD | — | `FS-044` Primary |
| `F-048` | View achievement wall | `UC-028` | Review | 4 | 4 | 3 | 4 | 1 | 0 | 1 | P0 | PRD | `F-027` | `FS-035` Primary |
| `F-049` | View achievement detail | `UC-028` | Review | 3 | 3 | 2 | 3 | 1 | 0 | 1 | P1 | PRD | `F-048` | `FS-036` Primary |
| `F-050` | View daily quote | `UC-029` | Browse | 4 | 4 | 4 | 3 | 1 | 0 | 1 | P0 | PRD | — | `FS-037` Primary |
| `F-051` | Save-share quote | `UC-029` | Share | 3 | 3 | 2 | 2 | 1 | 0 | 1 | P1 | PRD | `F-050` | `FS-037` Secondary |
| `F-052` | Browse saved quotes | `UC-029` | Browse | 2 | 3 | 2 | 2 | 1 | 0 | 1 | P1 | PRD | `F-050` | `FS-038` Primary |
| `F-053` | Answer reflection prompt | `UC-030` | Input | 3 | 3 | 3 | 3 | 1 | 0 | 1 | P1 | PRD | `F-001` | `FS-005` Secondary |
| `F-054` | View onboarding value props | `UC-031` | Browse | 4 | 3 | 1 | 3 | 3 | 0 | 1 | P0 | PRD | — | `FS-002` Primary |
| `F-055` | Grant onboarding permissions | `UC-031` | Configure | 4 | 3 | 1 | 2 | 3 | 0 | 2 | P0 | PRD | `F-054` | `FS-003` Primary |
| `F-056` | Personalize onboarding | `UC-031` | Configure | 4 | 3 | 1 | 3 | 2 | 0 | 1 | P0 | PRD | `F-054` | `FS-004` Primary |
| `F-057` | View paywall and restore | `UC-032` | Manage | 3 | 4 | 1 | 2 | 2 | 4 | 2 | P1 | PRD | — | `FS-046` Primary |
| `F-058` | Open settings section | `UC-033` | Browse | 3 | 3 | 3 | 1 | 2 | 0 | 1 | P1 | PRD | — | `FS-040` Primary |
| `F-059` | Adjust appearance | `UC-033` | Configure | 3 | 3 | 2 | 2 | 1 | 0 | 1 | P1 | PRD | `F-058` | `FS-041` Primary |
| `F-060` | Manage tags | `UC-004` | Manage | 4 | 3 | 2 | 2 | 2 | 0 | 1 | P0 | PRD | `F-003` | `FS-030` Primary |
| `F-061` | Log sleep-stress backfill | `UC-005` | Input | 3 | 3 | 2 | 2 | 1 | 0 | 1 | P1 | PRD | `F-003` | `FS-031` Primary |

- **Name** is a user-observable capability/outcome (`verb + object`); a button, spinner, card, or animation is never a function.
- **Type** is exactly one of `Core` / `Input` / `Browse` / `Configure` / `Transform` / `Review` / `Manage` / `Share` / `Recovery` / `Support` / `System`.
- **Priority bands**: `P0` core/required (without it the primary goal fails) / `P1` high / `P2` useful / `P3` supporting/later. `P0` iff `GoalCrit ≥ 4` or a hard constraint applies (legal / safety / auth dependency); a required dependency of a `P0` function is at least `P1`. `Friction` is a placement/optimization penalty only — never a reason to delete a valuable function.
- **Evidence** is exactly one of `PRD` / `INFERRED` / `RECOMMENDED`; anything undecided stays `DEFERRED: <question>`.

## Audit 1 — Duplicates

- `F-039` Browse timeline vs `F-009` Browse calendar month: `VARIANT` — same entries, different object (list vs month grid); both kept, different screens.
- `F-014` Review mood counts vs `F-016` Review activity correlation: `VARIANT` — different evidence (mood distribution vs activity drivers).
- `F-019` / `F-020` weekly vs monthly insight: `VARIANT` — different cadence, threshold, and screen.
- `F-042` Share chart image vs `F-043` Export PDF-CSV: `VARIANT` — instant share vs therapy document.
- `F-050` View daily quote vs `F-052` Browse saved quotes: `CONTEXTUAL_DUPLICATE` — today card vs library; kept on different screens.
- No full `DUPLICATE` pairs remain.

## Audit 2 — Missing (trigger → input → decision → action → result → confirm → next)

- Walked GF-001…GF-010: every goal has input (`F-003`, `F-004`, `F-005`, `F-017`, `F-061`), review (`F-010`…`F-024`), manage (`F-006`, `F-025`, `F-026`, `F-060`), recovery (`F-007`, `F-023`), resume (`F-036` queue transfer, `F-031` quiet-hours resume), confirm (`F-001` toast outcome, `F-057` restore). No absent function found — no additions.

## Audit 3 — Coverage (every UC maps to ≥1 function, or explicit NOT MAPPED)

`UC-001`→`F-001`,`F-062`; `UC-002`→`F-008`,`F-009`; `UC-003`→`F-006`,`F-007`; `UC-004`→`F-003`,`F-060`; `UC-005`→`F-003`,`F-061`; `UC-006`→`F-004`; `UC-007`→`F-005`; `UC-008`→`F-010`,`F-011`,`F-063`; `UC-009`→`F-012`,`F-013`; `UC-010`→`F-014`,`F-015`; `UC-011`→`F-016`,`F-017`,`F-018`; `UC-012`→`F-019`; `UC-013`→`F-022`,`F-023`,`F-025`,`F-026`; `UC-014`→`F-024`,`F-026`,`F-064`; `UC-015`→`F-027`; `UC-016`→`F-002`,`F-038`; `UC-017`→`F-029`,`F-030`,`F-031`,`F-032`; `UC-018`→`F-028`; `UC-019`→`F-033`,`F-034`,`F-037`; `UC-020`→`F-033`,`F-035`; `UC-021`→`F-036`; `UC-022`→`F-039`,`F-040`; `UC-023`→`F-041`; `UC-024`→`F-042`,`F-043`; `UC-025`→`F-044`,`F-045`; `UC-026`→`F-046` (deferred-scope cite: local-only status, no cloud behavior); `UC-027`→`F-047`; `UC-028`→`F-048`,`F-049`; `UC-029`→`F-050`,`F-051`,`F-052`; `UC-030`→`F-053`; `UC-031`→`F-054`,`F-055`,`F-056`; `UC-032`→`F-057`; `UC-033`→`F-058`,`F-059`; `UC-034`→`F-020`; `UC-035`→`F-021`. Zero `NOT MAPPED`.

## Audit 4 — Overload flags

- No screen flagged `OVERLOADED`: `FS-005` Home and `FS-014` Stats each serve one goal (start/continue today; assess direction) with secondary content strictly supporting that goal; all other screens are single-purpose. Revisit at Stage 5 if a screen gains sections.

## Amendment Log (post-freeze bindings, IDs unchanged)

- LB-002, 2026-10-12: added Supporting-screen bindings reusing existing F-IDs (`F-001`→`FS-009`, `F-010`→`FS-014`, `F-024`→`FS-027`) so every FS screen owns a gate-valid Owner F-XXX. No IDs minted, none renumbered, no existing row altered.
- LB-003, 2026-10-13: uniqueness fix — minted `F-062` (toast confirm, ex `F-001` reuse), `F-063` (dashboard weekly entry, ex `F-010` reuse), `F-064` (monthly habit grid, ex `F-024` reuse). Existing `F-001`/`F-010`/`F-024` rows unchanged; FS-009/FS-014/FS-027 §5 cites plus WF-009/WF-014/WF-027 traces updated. 64 unique IDs, header corrected.
