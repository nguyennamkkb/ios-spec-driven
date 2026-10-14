# MoodTracker — Feature Screen Index

> **Master index (Step 4).** One row per PRD §8 screen, nothing inline — screens live in `feature-screens/FS-NNN-[slug].md`. Merged/deferred §8 entries name their host with the reason; nothing vanishes silently.

| FS | Screen | PRD §8 # | Source UC | Source EI |
|----|--------|----------|-----------|-----------|
| `FS-001` | Splash | 1 | UC-001 | EI-010 |
| `FS-002` | Onboarding Welcome | 2 | UC-011 | EI-005 |
| `FS-003` | Onboarding First Check-In | 3 | UC-011, UC-001, UC-002, UC-003 | EI-001, EI-002, EI-003, EI-005, EI-006 |
| `FS-004` | Onboarding Notification | 4 | UC-010, UC-011 | EI-005 |
| `FS-005` | Home Today | 5 | UC-001, UC-002, UC-003, UC-004, UC-006, UC-017 | EI-001, EI-002, EI-003, EI-006 |
| `FS-006` | Mood Picker Sheet (§8 #6) | 6 | — | — | deferred → merged into `FS-005` (same check-in session; inline instrument per Concept-A; CONTEXTUAL_DUPLICATE per map Audit 1) |
| `FS-007` | Note Composer Sheet (§8 #7) | 7 | — | — | deferred → merged into `FS-005` (UC-004 branch of the same session; CONTEXTUAL_DUPLICATE) |
| `FS-008` | History Calendar | 8 | UC-005 | EI-004 |
| `FS-009` | Day Detail Sheet (§8 #9) | 9 | — | — | deferred → merged into `FS-008` (same calendar object; inline expansion, not a route) |
| `FS-010` | Trends | 10 | UC-006 | EI-004 |
| `FS-011` | Insights | 11 | UC-007, UC-008 | EI-004 |
| `FS-012` | Correlation Detail | 12 | UC-008 | EI-004 |
| `FS-013` | Insights Empty State (§8 #13) | 13 | — | — | deferred → merged into `FS-011` (day<14 progress variant of the same Insights context) |
| `FS-014` | Export Report Config | 14 | UC-009 | EI-008 |
| `FS-015` | Therapist PDF Preview (§8 #15) | 15 | — | — | deferred → merged into `FS-014` (same export session review step; no independent re-entry) |
| `FS-016` | Settings | 16 | UC-016, UC-017 | EI-008 |
| `FS-017` | Data Management | 17 | UC-016 | EI-008, EI-009 |
| `FS-018` | Subscription Paywall | 18 | UC-015 | EI-007, EI-009 |
| `FS-019` | Premium Unlocked Success | 19 | UC-015 | EI-007 |
| `FS-020` | Reminder Config | 20 | UC-010 | EI-008 |
| `FS-021` | Theme Picker | 21 | UC-016 | EI-008 |
| `FS-022` | Language Picker | 22 | UC-016 | EI-008 |
| `FS-023` | Privacy Lock Setup | 23 | UC-012 | EI-008 |
| `FS-024` | Apple Health Connect | 24 | UC-013 | EI-008 |
| `FS-025` | Widget Config | 25 | UC-014 | EI-001, EI-006 |
| `FS-026` | Notification Landing | 26 | UC-010 | EI-010 |
| `FS-027` | Error / Offline State (§8 #27) | 27 | — | — | deferred → app-wide component contract specified inline in every FS §6/§7 (not a context; no-inflation rule) |
| `FS-028` | Empty Home (§8 #28) | 28 | — | — | deferred → merged into `FS-005` (§6 empty day-0 state) |
| `FS-029` | Onboarding Value Reel | 29 | UC-011 | EI-005 |
| `FS-030` | Onboarding Goal Select | 30 | UC-018 | EI-005 |
| `FS-031` | Onboarding Reminder Time | 31 | UC-018, UC-010 | EI-005 |
| `FS-032` | Onboarding Theme Teaser | 32 | UC-018, UC-016, UC-011 | EI-005 |
| `FS-033` | Onboarding Paywall Entry | 33 | UC-015 | EI-005, EI-007, EI-009 |
| `FS-034` | Onboarding Done | 34 | UC-011 | EI-005, EI-001 |

27 built files · 7 deferred-with-reason · 9 onboarding screens (OB-1…OB-9) · 46 functions frozen in `feature-screens/_function-map.md`.

## §6. State Vocabulary

Every per-screen §6 uses exactly these six canonical terms — loading / content / empty / error / offline / permission-denied — each covered or marked N/A with reason per screen. WF (Stage 5) uses 7 terms against these 6; the bridge is the State Crosswalk (per-screen §6.1): loading→Loading, content→Success, empty→Empty, error→Error, offline→Error (network), permission-denied→Disabled, plus WF-only First Visit / Returning.

## Back-fill receptacle

Stage 5 allocates `WF-XXX` and writes each link into the corresponding `FS-XXX` §1 trace (two-phase trace, phase 2). Re-runs of the handoff gate after that back-fill must pass `--allow-backfill`. This stage never writes forward links itself.
