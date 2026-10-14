# MoodTracker — Feature Screen Index

> Master index (rows only). Each screen lives in `feature-screens/FS-NNN-[slug].md`. Screens are numbered in PRD §8 inventory order. Trace is UC + EI only (no forward links at this stage).

| FS | Screen | PRD §8 | Source UCs | Source EI |
|----|--------|--------|------------|-----------|
| `FS-001` | Splash | #1 | `UC-011` | `EI-004` |
| `FS-002` | Onboarding Welcome | #2 | `UC-011`, `UC-017` | `EI-004` |
| `FS-003` | Onboarding First Check-In | #3 | `UC-001`, `UC-002`, `UC-011` | `EI-001`, `EI-004` |
| `FS-004` | Onboarding Notification | #4 | `UC-010`, `UC-011` | `EI-004` |
| `FS-005` | Home (Today) | #5 | `UC-001`, `UC-006`, `UC-007` | `EI-001` |
| `FS-006` | Mood Picker | #6 | `UC-001`, `UC-002`, `UC-003` | `EI-001` |
| `FS-007` | Note Composer | #7 | `UC-004` | `EI-001` |
| `FS-008` | History Calendar | #8 | `UC-001`, `UC-005` | `EI-002` |
| `FS-009` | Day Detail | #9 | `UC-005` | `EI-002` |
| `FS-010` | Trends | #10 | `UC-006` | `EI-002` |
| `FS-011` | Insights | #11 | `UC-007`, `UC-008` | `EI-003` |
| `FS-012` | Correlation Detail | #12 | `UC-008`, `UC-013` | `EI-003` |
| `FS-013` | Insights Empty | #13 | `UC-001`, `UC-007` | `EI-003` |
| `FS-014` | Export Report Config | #14 | `UC-009` | `EI-006` |
| `FS-015` | Therapist PDF Preview | #15 | `UC-009` | `EI-006` |
| `FS-016` | Settings | #16 | `UC-012`, `UC-016`, `UC-017` | `EI-005` |
| `FS-017` | Data Management | #17 | `UC-016` | `EI-005` |
| `FS-018` | Subscription and Paywall | #18 | `UC-015` | `EI-007` |
| `FS-019` | Premium Unlocked Success | #19 | `UC-015` | `EI-007` |
| `FS-020` | Reminder Config | #20 | `UC-010` | `EI-004` |
| `FS-021` | Theme Picker | #21 | `UC-015`, `UC-016` | `EI-007` |
| `FS-022` | Language Picker | #22 | `UC-015`, `UC-016` | `EI-005` |
| `FS-023` | Privacy Lock Setup | #23 | `UC-012` | `EI-005` |
| `FS-024` | Apple Health Connect | #24 | `UC-013` | `EI-005` |
| `FS-025` | Widget Config | #25 | `UC-014` | `EI-001` |
| `FS-026` | Notification Landing | #26 | `UC-001`, `UC-010` | `EI-001` |
| `FS-027` | Error Offline | #27 | `UC-005`, `UC-009` | `EI-005` |
| `FS-028` | Empty Home | #28 | `UC-001`, `UC-005` | `EI-002`, `EI-004` |
| `FS-029` | Value Reel | #29 | `UC-011` | `EI-004` |
| `FS-030` | Goal Select | #30 | `UC-018` | `EI-004` |
| `FS-031` | Reminder Time | #31 | `UC-010`, `UC-018` | `EI-004` |
| `FS-032` | Theme Teaser | #32 | `UC-016` | `EI-007` |
| `FS-033` | Paywall Entry | #33 | `UC-015` | `EI-007` |
| `FS-034` | Onboarding Done | #34 | `UC-011` | `EI-004` |

State vocabulary (§6): loading · content · empty · error · offline · permission-denied — every per-screen file covers all six states or marks N/A with reason (bridge: `Feature_Screen.md` §6.1 in the per-screen template).
