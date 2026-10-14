# Function Map — `feature-screens/_function-map.md`

> **Step-4 inventory (P0).** Built by `project-docs-feature-screens` from approved PRD + Design Direction BEFORE any per-screen file, and frozen afterwards: `F-XXX` (`F-NNN` sequential) is minted ONLY here and never re-minted or renumbered downstream. One file per project, flat — never split per screen. Presentation (sheet / fullscreen / inline) is NOT decided here — Step 5 decides. Missing information stays `DEFERRED: <question>` — never invented.

## Function inventory

| F-ID | Name (verb+object, never a UI control) | UCs | Type | GoalCrit 1-5 | UserVal 1-5 | Freq 1-5 | Aha 1-5 | DepUnlock 1-5 | Biz 0-5 | Friction 1-5 | Priority P0-P3 | Evidence (PRD/INFERRED/RECOMMENDED) | Depends on (F-IDs) | Screen (FS-XXX + role Primary/Secondary/Supporting) |
|------|----------------------------------------|-----|------|--------------|-------------|----------|-------|---------------|---------|--------------|----------------|-------------------------------------|--------------------|-----------------------------------------------------|
| `F-001` | Log current mood | `UC-001` | Core | 5 | 5 | 5 | 4 | 5 | 0 | 1 | P0 | PRD | — | `FS-005` Primary, `FS-003` Supporting |
| `F-002` | Rate mood intensity | `UC-001` | Input | 5 | 4 | 5 | 3 | 4 | 0 | 2 | P0 | PRD | `F-001` | `FS-005` Primary, `FS-003` Supporting |
| `F-003` | Name secondary emotions | `UC-002` | Input | 4 | 4 | 4 | 3 | 3 | 0 | 2 | P0 | PRD | `F-001` | `FS-005` Primary, `FS-003` Supporting |
| `F-004` | Attach activity tags | `UC-003` | Input | 4 | 4 | 4 | 4 | 4 | 0 | 2 | P0 | PRD | `F-001` | `FS-005` Primary, `FS-003` Supporting |
| `F-005` | Dictate voice note | `UC-004` | Input | 3 | 3 | 2 | 2 | 1 | 0 | 3 | P1 | PRD | `F-001` | `FS-005` Secondary |
| `F-006` | Write text note | `UC-004` | Input | 3 | 3 | 2 | 2 | 1 | 0 | 3 | P1 | PRD | `F-001` | `FS-005` Secondary |
| `F-007` | Browse month calendar | `UC-005` | Browse | 4 | 5 | 4 | 3 | 3 | 0 | 1 | P0 | PRD | `F-001` | `FS-008` Primary |
| `F-008` | Review year-in-pixels | `UC-005` | Review | 4 | 5 | 3 | 4 | 2 | 0 | 1 | P0 | PRD | `F-007` | `FS-008` Primary |
| `F-009` | Inspect day detail | `UC-005` | Review | 3 | 4 | 3 | 2 | 1 | 0 | 1 | P1 | PRD | `F-007` | `FS-008` Secondary |
| `F-010` | Edit past entry | `UC-005` | Manage | 3 | 3 | 2 | 1 | 1 | 0 | 2 | P1 | PRD | `F-009` | `FS-008` Secondary |
| `F-011` | Delete single entry | `UC-005` | Manage | 3 | 3 | 1 | 1 | 1 | 0 | 3 | P1 | PRD | `F-009` | `FS-008` Secondary |
| `F-012` | Read trend charts | `UC-006` | Review | 4 | 4 | 3 | 4 | 3 | 0 | 1 | P0 | PRD | `F-001` | `FS-010` Primary |
| `F-013` | Track streak | `UC-006` | Review | 3 | 4 | 4 | 3 | 2 | 0 | 1 | P1 | PRD | `F-001` | `FS-005` Secondary, `FS-010` Supporting |
| `F-014` | Receive free weekly insight | `UC-007` | Review | 4 | 5 | 2 | 5 | 4 | 2 | 1 | P0 | PRD | `F-001` | `FS-011` Primary, `FS-013` Supporting |
| `F-015` | Unlock premium correlations | `UC-008` | Review | 3 | 4 | 2 | 5 | 4 | 5 | 2 | P1 | PRD | `F-014` | `FS-011` Primary |
| `F-016` | Drill into signal correlation | `UC-008` | Review | 3 | 3 | 2 | 4 | 2 | 4 | 2 | P2 | PRD | `F-015` | `FS-012` Primary |
| `F-017` | Read AI why-narrative | `UC-007` | Transform | 3 | 4 | 1 | 5 | 2 | 4 | 2 | P1 | PRD | `F-015` | `FS-011` Secondary |
| `F-018` | Configure export range and format | `UC-009` | Configure | 3 | 3 | 1 | 2 | 2 | 3 | 2 | P1 | PRD | `F-007` | `FS-014` Primary |
| `F-019` | Generate therapist PDF | `UC-009` | Transform | 3 | 5 | 1 | 4 | 3 | 4 | 2 | P1 | PRD | `F-018` | `FS-014` Primary |
| `F-020` | Export entries as CSV and JSON | `UC-009` | Share | 3 | 3 | 1 | 2 | 1 | 2 | 2 | P1 | PRD | `F-018` | `FS-014` Primary |
| `F-021` | Schedule daily reminder | `UC-010` | Configure | 4 | 4 | 1 | 3 | 5 | 0 | 2 | P0 | PRD | — | `FS-020` Primary, `FS-031` Supporting |
| `F-022` | Respect quiet hours | `UC-010` | Configure | 2 | 3 | 1 | 1 | 1 | 0 | 2 | P2 | PRD | `F-021` | `FS-020` Secondary |
| `F-023` | Arrive via notification deeplink | `UC-010` | System | 3 | 3 | 3 | 2 | 3 | 0 | 1 | P1 | PRD | `F-021` | `FS-026` Primary |
| `F-024` | Grasp product value | `UC-011` | Support | 4 | 4 | 1 | 4 | 5 | 0 | 1 | P0 | PRD | — | `FS-002` Primary, `FS-029` Supporting |
| `F-025` | Preview filled-week evidence | `UC-011` | Review | 4 | 4 | 1 | 5 | 4 | 0 | 1 | P0 | PRD | `F-024` | `FS-029` Primary |
| `F-026` | Complete guided first check-in | `UC-011` | Core | 5 | 5 | 1 | 5 | 5 | 0 | 2 | P0 | PRD | `F-024` | `FS-003` Primary |
| `F-027` | Grant notification permission | `UC-010`, `UC-011` | Configure | 3 | 3 | 1 | 2 | 4 | 0 | 2 | P1 | PRD | `F-026` | `FS-004` Primary |
| `F-028` | Express goal preference | `UC-018` | Input | 3 | 3 | 1 | 3 | 3 | 0 | 1 | P1 | PRD | — | `FS-030` Primary |
| `F-029` | Choose reminder time | `UC-018`, `UC-010` | Input | 3 | 4 | 1 | 3 | 4 | 0 | 1 | P1 | PRD | `F-028` | `FS-031` Primary |
| `F-030` | Preview app theme | `UC-018`, `UC-016` | Review | 2 | 3 | 1 | 3 | 1 | 0 | 1 | P1 | PRD | `F-028` | `FS-032` Primary |
| `F-031` | Evaluate premium trial | `UC-015` | Review | 4 | 4 | 1 | 4 | 3 | 5 | 2 | P0 | PRD | `F-026` | `FS-033` Primary, `FS-018` Supporting |
| `F-032` | Finish onboarding handoff | `UC-011` | Support | 3 | 3 | 1 | 2 | 4 | 0 | 1 | P1 | PRD | `F-026` | `FS-034` Primary |
| `F-033` | Lock app with biometrics | `UC-012` | System | 3 | 4 | 2 | 2 | 2 | 0 | 2 | P1 | PRD | — | `FS-023` Primary |
| `F-034` | Auto-lock on background | `UC-012` | System | 3 | 3 | 5 | 1 | 1 | 0 | 1 | P1 | PRD | `F-033` | `FS-023` Secondary |
| `F-035` | Sync Apple Health signals | `UC-013` | Manage | 3 | 3 | 2 | 3 | 4 | 3 | 3 | P1 | PRD | — | `FS-024` Primary |
| `F-036` | Check in from home-screen widget | `UC-014` | Core | 4 | 5 | 5 | 3 | 4 | 0 | 1 | P0 | PRD | `F-001` | `FS-025` Primary |
| `F-037` | View streak on widget | `UC-014` | Review | 2 | 3 | 4 | 2 | 1 | 0 | 1 | P2 | PRD | `F-036` | `FS-025` Secondary |
| `F-038` | Purchase premium plan | `UC-015` | Manage | 4 | 4 | 1 | 3 | 5 | 5 | 3 | P0 | PRD | `F-031` | `FS-018` Primary |
| `F-039` | Restore past purchases | `UC-015` | Recovery | 4 | 3 | 1 | 1 | 4 | 4 | 1 | P0 | PRD | `F-038` | `FS-018` Secondary, `FS-033` Supporting |
| `F-040` | Confirm premium unlock | `UC-015` | Support | 3 | 3 | 1 | 3 | 2 | 3 | 1 | P1 | PRD | `F-038` | `FS-019` Primary |
| `F-041` | Adjust app settings | `UC-016` | Configure | 3 | 3 | 2 | 1 | 2 | 0 | 1 | P1 | PRD | — | `FS-016` Primary |
| `F-042` | Switch app theme | `UC-016` | Configure | 2 | 3 | 1 | 2 | 1 | 0 | 1 | P2 | PRD | `F-041` | `FS-021` Primary |
| `F-043` | Switch app language | `UC-016` | Configure | 2 | 3 | 1 | 2 | 1 | 0 | 2 | P2 | PRD | `F-041` | `FS-022` Primary |
| `F-044` | Delete all local data | `UC-016` | Manage | 4 | 4 | 1 | 1 | 1 | 0 | 4 | P0 | PRD | — | `FS-017` Primary |
| `F-045` | Export personal data copy | `UC-016` | Share | 3 | 3 | 1 | 2 | 1 | 0 | 2 | P1 | PRD | — | `FS-017` Secondary |
| `F-046` | Use app with assistive technology | `UC-017` | Support | 4 | 4 | 5 | 1 | 1 | 0 | 1 | P0 | PRD | — | `FS-005` Supporting, `FS-016` Supporting |

- **Name** is a user-observable capability/outcome (`verb + object`); a button, spinner, card, or animation is never a function.
- **Type** is exactly one of `Core` / `Input` / `Browse` / `Configure` / `Transform` / `Review` / `Manage` / `Share` / `Recovery` / `Support` / `System`.
- **Priority bands**: `P0` core/required (without it the primary goal fails) / `P1` high / `P2` useful / `P3` supporting/later. `P0` iff `GoalCrit ≥ 4` or a hard constraint applies (legal / safety / auth dependency); a required dependency of a `P0` function is at least `P1`. `Friction` is a placement/optimization penalty only — never a reason to delete a valuable function.
- **Evidence** is exactly one of `PRD` / `INFERRED` / `RECOMMENDED`; anything undecided stays `DEFERRED: <question>`.

## Audit 1 — Duplicates

- `CONTEXTUAL_DUPLICATE` merged at P0F: mood-picker sheet content (PRD §8 #6) into `FS-005` (same check-in session; inline instrument per Concept-A); note composer (#7) into `FS-005` (UC-004 branch of the same session); day detail (#9) into `FS-008` (same calendar object context); PDF preview (#15) into `FS-014` (same export session: configure → preview → share); reusable error component (#27) specified inline per screen (§6/§7), never a context; empty home (#28) merged into `FS-005` as the day-0 state. No `DUPLICATE` (identical intent) and no `VARIANT` remain.

## Audit 2 — Missing (trigger → input → decision → action → result → confirm → next)

- Walked per goal: logging chain gains confirm via haptic-save (`F-001` result state, no screen); history chain gains `F-010`/`F-011` repair functions; export chain gains `F-018` configure before transform; paywall chain gains `F-039` recovery and `F-040` confirm; reminder chain gains `F-022` quiet-hours and `F-023` arrival; onboarding chain gains `F-032` handoff close. No absent link remains.

## Audit 3 — Coverage (every UC maps to ≥1 function, or explicit NOT MAPPED)

- UC-001 → `F-001`, `F-002`; UC-002 → `F-003`; UC-003 → `F-004`; UC-004 → `F-005`, `F-006`; UC-005 → `F-007`..`F-011`; UC-006 → `F-012`, `F-013`; UC-007 → `F-014`, `F-017`; UC-008 → `F-015`, `F-016`; UC-009 → `F-018`..`F-020`; UC-010 → `F-021`..`F-023`, `F-027`, `F-029`; UC-011 → `F-024`..`F-027`, `F-032`; UC-012 → `F-033`, `F-034`; UC-013 → `F-035`; UC-014 → `F-036`, `F-037`; UC-015 → `F-031`, `F-038`..`F-040`; UC-016 → `F-030`, `F-041`..`F-045`; UC-017 → `F-046`; UC-018 → `F-028`..`F-030`. Zero NOT MAPPED.

## Audit 4 — Overload flags

- No `OVERLOADED` screen: `FS-005` carries instrument + strip + teaser under one primary goal (daily check-in) with the strip/teaser classified `SECONDARY`; `FS-011` carries teaser + unlock + narrative under one goal (understand this week); export and paywall funnels split configure/review/confirm across their natural steps without competing primaries. Function count alone is not the test — no screen fails the 7 P0F checks.
