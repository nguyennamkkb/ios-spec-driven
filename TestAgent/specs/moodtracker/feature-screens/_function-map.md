# Function Map — `feature-screens/_function-map.md`

> **Step-4 inventory (P0).** Built by `project-docs-feature-screens` from approved PRD + Design Direction BEFORE any per-screen file, and frozen afterwards: `F-XXX` (`F-NNN` sequential) is minted ONLY here and never re-minted or renumbered downstream. One file per project, flat — never split per screen. Presentation (sheet / fullscreen / inline) is NOT decided here — Step 5 decides. Missing information stays `DEFERRED: <question>` — never invented.

## Function inventory

| F-ID | Name (verb+object, never a UI control) | UCs | Type | GoalCrit 1-5 | UserVal 1-5 | Freq 1-5 | Aha 1-5 | DepUnlock 1-5 | Biz 0-5 | Friction 1-5 | Priority P0-P3 | Evidence (PRD/INFERRED/RECOMMENDED) | Depends on (F-IDs) | Screen (FS-XXX + role Primary/Secondary/Supporting) |
|------|----------------------------------------|-----|------|--------------|-------------|----------|-------|---------------|---------|--------------|----------------|-------------------------------------|--------------------|-----------------------------------------------------|
| `F-001` | Display launch promise | `UC-011` | System | 2 | 2 | 5 | 1 | 1 | 0 | 1 | P2 | PRD | — | `FS-001` Primary |
| `F-002` | Start guided first run | `UC-011` | Core | 5 | 5 | 2 | 4 | 3 | 0 | 1 | P0 | PRD | — | `FS-002` Primary |
| `F-003` | Skip onboarding | `UC-011` | Configure | 3 | 3 | 2 | 1 | 1 | 0 | 1 | P1 | PRD | — | `FS-002` Secondary |
| `F-004` | Capture first mood | `UC-001`, `UC-002`, `UC-011` | Input | 5 | 5 | 2 | 5 | 3 | 0 | 1 | P0 | PRD | — | `FS-003` Primary |
| `F-005` | Seal first entry | `UC-001`, `UC-011` | Core | 5 | 5 | 2 | 4 | 4 | 0 | 1 | P0 | PRD | `F-004` | `FS-003` Primary |
| `F-006` | Grant reminder permission | `UC-010`, `UC-011` | Configure | 4 | 4 | 1 | 2 | 2 | 0 | 2 | P0 | PRD | `F-005` | `FS-004` Primary |
| `F-007` | Defer permission | `UC-010` | Configure | 2 | 3 | 1 | 1 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-004` Secondary |
| `F-008` | Seal daily mood | `UC-001` | Core | 5 | 5 | 5 | 4 | 4 | 0 | 1 | P0 | PRD | — | `FS-005` Primary |
| `F-009` | Compose enriched entry | `UC-002`, `UC-003` | Input | 5 | 4 | 4 | 3 | 2 | 0 | 2 | P0 | PRD | — | `FS-006` Primary |
| `F-010` | Seal enriched entry | `UC-001` | Core | 5 | 5 | 4 | 3 | 3 | 0 | 1 | P0 | PRD | `F-009` | `FS-006` Primary |
| `F-011` | Review today's entry | `UC-001` | Browse | 3 | 4 | 4 | 2 | 1 | 0 | 1 | P1 | PRD | `F-008` | `FS-005` Secondary |
| `F-012` | Open earned insight | `UC-007` | Browse | 3 | 4 | 3 | 5 | 2 | 0 | 1 | P1 | PRD | — | `FS-005` Secondary |
| `F-013` | Attach note to entry | `UC-004` | Input | 3 | 4 | 2 | 2 | 1 | 0 | 2 | P1 | PRD | — | `FS-007` Primary |
| `F-014` | Discard note draft | `UC-004` | Recovery | 2 | 3 | 1 | 1 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-007` Secondary |
| `F-015` | Scrub reel by week | `UC-005` | Browse | 5 | 5 | 4 | 4 | 2 | 0 | 1 | P0 | PRD | — | `FS-008` Primary |
| `F-016` | Open day detail | `UC-005` | Browse | 5 | 4 | 4 | 3 | 3 | 0 | 1 | P0 | PRD | — | `FS-008` Primary |
| `F-017` | Stamp blank frame | `UC-001` | Core | 4 | 5 | 3 | 3 | 2 | 0 | 1 | P0 | PRD | — | `FS-008` Secondary |
| `F-018` | Review day entry | `UC-005` | Review | 4 | 4 | 3 | 2 | 2 | 0 | 1 | P0 | PRD | — | `FS-009` Primary |
| `F-019` | Amend entry | `UC-005` | Manage | 3 | 4 | 2 | 1 | 1 | 0 | 2 | P1 | PRD | — | `FS-009` Secondary |
| `F-020` | Remove entry | `UC-005` | Manage | 3 | 3 | 1 | 1 | 1 | 0 | 2 | P1 | INFERRED | — | `FS-009` Secondary |
| `F-021` | Review trend charts | `UC-006` | Review | 4 | 4 | 3 | 3 | 2 | 0 | 1 | P0 | PRD | — | `FS-010` Primary |
| `F-022` | Switch trend range | `UC-006` | Configure | 3 | 3 | 3 | 1 | 1 | 0 | 1 | P1 | PRD | — | `FS-010` Secondary |
| `F-023` | Read earned letter | `UC-007` | Review | 5 | 5 | 3 | 5 | 3 | 0 | 1 | P0 | PRD | — | `FS-011` Primary |
| `F-024` | Open correlation letter | `UC-008` | Review | 4 | 4 | 2 | 4 | 3 | 0 | 2 | P1 | PRD | — | `FS-011` Secondary |
| `F-025` | Inspect signal correlation | `UC-008` | Review | 4 | 4 | 2 | 3 | 2 | 0 | 2 | P1 | PRD | — | `FS-012` Primary |
| `F-026` | Open Health connect | `UC-013` | Configure | 3 | 3 | 1 | 2 | 3 | 0 | 2 | P1 | PRD | — | `FS-012` Secondary |
| `F-027` | Track unlock progress | `UC-007` | Browse | 4 | 4 | 3 | 4 | 1 | 0 | 1 | P0 | PRD | — | `FS-013` Primary |
| `F-028` | Preview locked letter | `UC-007` | Browse | 2 | 3 | 2 | 3 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-013` Secondary |
| `F-029` | Resume logging run | `UC-001` | Core | 4 | 4 | 2 | 2 | 2 | 0 | 1 | P0 | PRD | — | `FS-013` Secondary |
| `F-030` | Configure export | `UC-009` | Configure | 4 | 4 | 1 | 2 | 2 | 0 | 2 | P1 | PRD | — | `FS-014` Primary |
| `F-031` | Generate export file | `UC-009` | Transform | 4 | 5 | 1 | 3 | 2 | 2 | 2 | P1 | PRD | `F-030` | `FS-014` Primary |
| `F-032` | Review clinician preview | `UC-009` | Review | 4 | 4 | 1 | 3 | 1 | 0 | 1 | P1 | PRD | `F-031` | `FS-015` Primary |
| `F-033` | Share export | `UC-009` | Share | 4 | 5 | 1 | 2 | 1 | 0 | 1 | P1 | PRD | `F-032` | `FS-015` Primary |
| `F-034` | Adjust app settings | `UC-016` | Configure | 4 | 4 | 2 | 1 | 1 | 0 | 1 | P0 | PRD | — | `FS-016` Primary |
| `F-035` | Toggle privacy lock | `UC-012` | Configure | 4 | 4 | 2 | 2 | 2 | 0 | 1 | P1 | PRD | — | `FS-016` Secondary |
| `F-036` | Export personal data | `UC-016` | Share | 4 | 4 | 1 | 2 | 1 | 0 | 1 | P0 | PRD | — | `FS-017` Primary |
| `F-037` | Erase all data | `UC-016` | Manage | 4 | 5 | 1 | 1 | 1 | 0 | 3 | P0 | PRD | — | `FS-017` Primary |
| `F-038` | Compare plans | `UC-015` | Review | 5 | 4 | 1 | 3 | 3 | 4 | 1 | P0 | PRD | — | `FS-018` Primary |
| `F-039` | Purchase premium | `UC-015` | Transform | 5 | 4 | 1 | 2 | 4 | 5 | 2 | P0 | PRD | `F-038` | `FS-018` Primary |
| `F-040` | Restore purchase | `UC-015` | Recovery | 4 | 4 | 1 | 1 | 2 | 3 | 1 | P1 | PRD | — | `FS-018` Secondary |
| `F-041` | Confirm premium unlock | `UC-015` | Core | 3 | 4 | 1 | 4 | 1 | 2 | 1 | P1 | PRD | `F-039` | `FS-019` Primary |
| `F-042` | Tour unlocked capabilities | `UC-015` | Browse | 2 | 3 | 1 | 3 | 1 | 1 | 1 | P2 | INFERRED | `F-041` | `FS-019` Secondary |
| `F-043` | Schedule reminder | `UC-010` | Configure | 4 | 4 | 2 | 2 | 2 | 0 | 2 | P0 | PRD | — | `FS-020` Primary |
| `F-044` | Set quiet hours | `UC-010` | Configure | 3 | 3 | 1 | 1 | 1 | 0 | 2 | P1 | PRD | — | `FS-020` Secondary |
| `F-045` | Preview theme | `UC-016` | Review | 2 | 3 | 1 | 2 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-021` Primary |
| `F-046` | Apply theme | `UC-016` | Configure | 2 | 3 | 1 | 1 | 1 | 0 | 1 | P2 | INFERRED | `F-045` | `FS-021` Primary |
| `F-047` | Preview locale | `UC-016`, `UC-015` | Review | 2 | 3 | 1 | 2 | 1 | 0 | 1 | P2 | PRD | — | `FS-022` Primary |
| `F-048` | Apply locale | `UC-016` | Configure | 3 | 3 | 1 | 1 | 1 | 0 | 1 | P1 | PRD | `F-047` | `FS-022` Primary |
| `F-049` | Enable biometric lock | `UC-012` | Configure | 4 | 4 | 1 | 2 | 2 | 0 | 2 | P1 | PRD | — | `FS-023` Primary |
| `F-050` | Disable lock | `UC-012` | Configure | 2 | 3 | 1 | 1 | 1 | 0 | 2 | P2 | INFERRED | — | `FS-023` Secondary |
| `F-051` | Authorize HealthKit read | `UC-013` | Configure | 4 | 3 | 1 | 2 | 3 | 0 | 2 | P1 | PRD | — | `FS-024` Primary |
| `F-052` | Authorize State of Mind write | `UC-013` | Configure | 3 | 3 | 1 | 2 | 2 | 0 | 2 | P1 | PRD | — | `FS-024` Secondary |
| `F-053` | Preview widget | `UC-014` | Review | 2 | 3 | 1 | 2 | 1 | 0 | 1 | P2 | PRD | — | `FS-025` Primary |
| `F-054` | Confirm widget choice | `UC-014` | Configure | 3 | 3 | 1 | 1 | 1 | 0 | 1 | P1 | PRD | `F-053` | `FS-025` Primary |
| `F-055` | Resume from reminder | `UC-010` | Core | 4 | 4 | 2 | 3 | 2 | 0 | 1 | P0 | PRD | — | `FS-026` Primary |
| `F-056` | Dismiss landing | `UC-010` | Recovery | 2 | 3 | 2 | 1 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-026` Secondary |
| `F-057` | Retry failed operation | `UC-005`, `UC-009` | Recovery | 4 | 4 | 2 | 1 | 1 | 0 | 1 | P1 | INFERRED | — | `FS-027` Primary |
| `F-058` | Read offline content | `UC-005` | Browse | 3 | 3 | 2 | 1 | 1 | 0 | 1 | P1 | INFERRED | — | `FS-027` Secondary |
| `F-059` | Log day-zero mood | `UC-001` | Core | 5 | 5 | 1 | 5 | 3 | 0 | 1 | P0 | PRD | — | `FS-028` Primary |
| `F-060` | Preview sample reel | `UC-005` | Browse | 2 | 3 | 1 | 3 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-028` Secondary |
| `F-061` | Abandon enrichment | `UC-002`, `UC-003` | Recovery | 2 | 3 | 2 | 1 | 1 | 0 | 1 | P2 | INFERRED | — | `FS-006` Secondary |
| `F-062` | Absorb value proof | `UC-011` | Browse | 4 | 5 | 1 | 5 | 2 | 0 | 1 | P0 | PRD | — | `FS-029` Primary |
| `F-063` | Continue to personalization | `UC-011` | Core | 3 | 4 | 1 | 2 | 2 | 0 | 1 | P1 | PRD | `F-062` | `FS-029` Secondary |
| `F-064` | Choose goal | `UC-018` | Configure | 4 | 4 | 1 | 3 | 3 | 0 | 1 | P0 | PRD | — | `FS-030` Primary |
| `F-065` | Skip goal | `UC-018` | Configure | 2 | 3 | 1 | 1 | 1 | 0 | 1 | P2 | PRD | — | `FS-030` Secondary |
| `F-066` | Set reminder time (onboarding) | `UC-010`, `UC-018` | Configure | 4 | 4 | 1 | 3 | 3 | 0 | 2 | P0 | PRD | — | `FS-031` Primary |
| `F-067` | Skip reminder time | `UC-010` | Configure | 2 | 3 | 1 | 1 | 1 | 0 | 1 | P2 | PRD | — | `FS-031` Secondary |
| `F-068` | Preview theme teaser | `UC-016` | Review | 3 | 4 | 1 | 4 | 1 | 1 | 1 | P1 | PRD | — | `FS-032` Primary |
| `F-069` | Decide theme teaser | `UC-016` | Configure | 3 | 3 | 1 | 2 | 1 | 0 | 1 | P2 | PRD | `F-068` | `FS-032` Primary |
| `F-070` | Start trial from onboarding | `UC-015` | Transform | 4 | 4 | 1 | 3 | 3 | 5 | 2 | P0 | PRD | — | `FS-033` Primary |
| `F-071` | Decline trial | `UC-015` | Recovery | 3 | 4 | 1 | 1 | 1 | 2 | 1 | P1 | PRD | — | `FS-033` Secondary |
| `F-072` | Complete onboarding | `UC-011` | Core | 4 | 5 | 1 | 4 | 2 | 0 | 1 | P0 | PRD | — | `FS-034` Primary |

- **Name** is a user-observable capability/outcome (`verb + object`); a button, spinner, card, or animation is never a function.
- **Type** is exactly one of `Core` / `Input` / `Browse` / `Configure` / `Transform` / `Review` / `Manage` / `Share` / `Recovery` / `Support` / `System`.
- **Priority bands**: `P0` core/required (without it the primary goal fails) / `P1` high / `P2` useful / `P3` supporting/later. `P0` iff `GoalCrit ≥ 4` or a hard constraint applies (legal / safety / auth dependency); a required dependency of a `P0` function is at least `P1`. `Friction` is a placement/optimization penalty only — never a reason to delete a valuable function.
- **Evidence** is exactly one of `PRD` / `INFERRED` / `RECOMMENDED`; anything undecided stays `DEFERRED: <question>`.

## Audit 1 — Duplicates

- The daily-seal family (seal daily mood on Home, seal enriched entry in the picker, stamp blank frame in History, seal first entry in onboarding, resume logging run on the empty-insight screen, log day-zero mood on Empty Home, resume from reminder on the landing) is marked CONTEXTUAL_DUPLICATE, not merged: each carries a different entry intent and object state (first vs daily vs inline vs returning), and merging them would hide the per-screen enabled-conditions Stage 6 needs.
- Compare plans vs preview theme vs preview locale is VARIANT (same comparison shape, different entitlement objects) — kept separate because entitlements gate different premium capabilities.
- No exact DUPLICATE remains.

## Audit 2 — Missing (trigger → input → decision → action → result → confirm → next)

- Walked per goal: added defer-permission, discard-note-draft, remove-entry, dismiss-landing, disable-lock, and retry/read-offline recovery functions that the PRD implies but never names. Confirm steps are covered by seal functions; resume steps by restore-purchase and resume-from-reminder.

## Audit 3 — Coverage (every UC maps to ≥1 function, or explicit NOT MAPPED)

- UC-001 through UC-016 each map to at least one function above.
- UC-017 (Accessibility): NOT MAPPED as a function — accessibility is a cross-cutting constraint honored in every screen file (§3 touch targets, §6 states, VoiceOver order), not a user-observable capability with its own trigger chain.

## Audit 4 — Overload flags

- No screen flagged OVERLOADED: each screen carries one primary goal; History pairs browsing with inline stamping but both serve the same reel object in one task session, so no mental-model switch occurs. Paywall pairs comparison with purchase/restore, which share one decision context.
