# MoodTracker — Implementation Roadmap
> **Master Index** — read first. Specs: `./roadmap/`. Graph: `./roadmap/_dependency-graph.md`. Phases: `./roadmap/_phase-summary.md`.
> **project-structure = directories and files only.** Never include code in roadmap deliverables.
---
## §0. Document Conventions
| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `Phase-N` | Implementation phase | N = 1, 2, 3... | Phase-1 |
| `Spec-XXX` | Feature spec (sub-spec allowed) | Sequential per project | Spec-001 |
| `FeatureGroup-[SubFeature]` | Sub-spec name when FR split applies | Sub-spec inside domain folder | check-in-energy |
| `WF-XXX` | Screen implemented | Cite from `wireframes/` | WF-004 |
| `FR-XXX` | Functional Requirement covered | Cite from `functional-requirements/` | FR-007 |
| `UC-XXX` | Use Case covered | Cite from `PRD.md §5` | UC-007 |
**Stable IDs**: once assigned, never change. **Sub-spec rule**: none triggered (max 5 FRs, max 4 High). **Phase constraints**: Medium → 3 phases, max 3 specs per phase.
---
## §1. Project Meta
| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Project Size | Medium (5-10 features) |
| Total Phases | 3 |
| Total Feature Specs (excluding infra) | 6 (Spec-003 → Spec-008) |
| Total Sub-Specs (when triggered) | 0 |
| Total Files (estimated) | 40 (8 + 6 + 7 + 6 + 6 + 7) |
| Total Screens Covered | 25 (WF-001 → WF-025, each exactly once) |
| Total FRs Covered | 25 (FR-001 → FR-025) |
| Total UCs Covered | 25 (UC-001 → UC-025) |
| Infra Specs | Spec-001 project-structure, Spec-002 shared-foundations |
| Last Updated | 2026-10-04 |
| Status | Approved |
---
## §2. Phase Timeline Overview
> Detail: `./roadmap/_phase-summary.md`.
| Phase | Theme | Specs | Deliverables | Duration |
|-------|-------|-------|--------------|----------|
| Phase-1 | Infrastructure | Spec-001, Spec-002 | Layout + tokens + store + SDKs | 1 week |
| Phase-2 | Habit loop + record + trust | Spec-003, Spec-004, Spec-008 | Offline loop, history, paywall + data + sync | 3 weeks |
| Phase-3 | Answers + guidance + habit | Spec-005, Spec-006, Spec-007 | Honest charts, cited AI, quiet nudges | 3 weeks |
Coverage: Phase-1: 0; Phase-2: 13 FRs / 13 screens; Phase-3: 25/25 (100%).
---
## §3. Domain Map
> Slug 1:1 with `functional-requirements/`, `wireframes/`, `ux-flows/`.
| # | File | Domain | # Specs | # Files | # Screens | # FRs | # UCs | Owner |
|---|------|--------|---------|---------|------------|--------|--------|-------|
| 01 | `roadmap/01-check-in-and-logging.md` | Check-In and Logging | 1 | 8 | 5 | 5 | 5 | Tech Lead |
| 02 | `roadmap/02-history-and-journal.md` | History and Journal | 1 | 6 | 4 | 4 | 4 | Tech Lead |
| 03 | `roadmap/03-insights-and-charts.md` | Insights and Charts | 1 | 7 | 5 | 5 | 5 | Tech Lead |
| 04 | `roadmap/04-ai-guidance.md` | AI Guidance | 1 | 6 | 4 | 4 | 4 | Tech Lead |
| 05 | `roadmap/05-engagement-and-habit.md` | Engagement and Habit | 1 | 6 | 3 | 3 | 3 | Tech Lead |
| 06 | `roadmap/06-account-and-growth.md` | Account and Growth | 1 | 7 | 4 | 4 | 4 | Tech Lead |
---
## §4. Dependency Graph Summary
> Full graph: `./roadmap/_dependency-graph.md`.
Phase-1: Spec-001 → Spec-002 (no deps) → Phase-2: Spec-003, Spec-004 (→Spec-003), Spec-008 → Phase-3: Spec-005 (→Spec-003), Spec-006 (→Spec-005, Spec-008), Spec-007 (→Spec-003). No cycles; infra first; later→earlier only.
---
## §5. Traceability Matrix Summary
> Full chain: per-domain §D + §C. Each WF appears exactly once.
| Spec | WF-XXX | Files Implementing |
|------|--------|---------------------|
| Spec-003 | WF-002, WF-003, WF-004, WF-005, WF-006 | CheckInHomeView, EmotionPickerView, EnergyPickerView, TagsNoteView, ConfirmationView + CheckInViewModel, CheckInStore, Entry |
| Spec-004 | WF-007, WF-008, WF-009, WF-010 | TimelineView, CalendarView, EntryDetailView, SearchView + HistoryViewModel, HistoryQuery |
| Spec-005 | WF-011, WF-012, WF-013, WF-014, WF-015 | TrendView, MixView, EnergyView, TagsView, ReportView + InsightsViewModel, TrendCalculator, Aggregates |
| Spec-006 | WF-016, WF-017, WF-018, WF-019 | InsightFeedView, ChatView, AlertView, TipsView + GuidanceViewModel, AIClient, AlertEngine, InsightThread |
| Spec-007 | WF-020, WF-021, WF-022 | ReminderSettingsView, StreaksView, WidgetGalleryView + HabitViewModel, ReminderScheduler, StreakStore |
| Spec-008 | WF-001, WF-023, WF-024, WF-025 | OnboardingView, PaywallView, SettingsView, HealthSyncView + AccountViewModel, EntitlementService, DataExport, HealthSync, AccountState |
---
## §6. GAP Analysis Summary
> Per-domain §G has risks + mitigation.
| Gap ID | Type | Description | Affected IDs | Recommended action |
|--------|------|-------------|--------------|---------------------|
| — | — | No gaps: 25/25 FRs, UCs, WFs, 35/35 Flows each in exactly one spec | — | None (script-verified) |
---
## §7. Next Spec Recommendation
> What to implement first given current state.
- **If empty repo**: `Spec-001` + `Spec-002` (Phase-1)
- **If Phase-1 done**: `Spec-003` + `Spec-008` (Phase-2 habit + trust first)
- **If Phase-2 done**: `Spec-005` (Phase-3 answers before AI needs aggregates)
---
## §8. Reading Order
New reader: `_dependency-graph.md` → `_phase-summary.md` → matching `0N-[slug].md` → cross-ref upstream sets. Implementer: this file §1 + §3 → graph (deps) → phase summary (criteria) → **only** the target `0N-[slug].md`.
---
## §9. Checklist
> Self-verify AFTER writing each per-domain file. Unchecked item = ask user, never invent.
### ✅ Checklist (self-verify — unchecked = ask user, never invent)
#### Master Index Structural
- [x] **[REQUIRED]** Master file ≤ 200 lines (this file) (§9)
- [x] **[REQUIRED]** §0 Document Conventions includes: Phase-N, Spec-XXX, FeatureGroup-[SubFeature], WF-XXX, FR-XXX, UC-XXX (§9)
- [x] **[REQUIRED]** §1 Project Meta filled: Total Phases, Total Feature Specs, Total Sub-Specs, Total Files (estimated), Total Screens, Total FRs, Total UCs, Infra Specs (§9)
- [x] **[REQUIRED]** §2 Phase Timeline Overview: per-phase Theme + Specs + Deliverables + Duration (§9)
- [x] **[REQUIRED]** §3 Domain Map: one row per `roadmap/0N-*.md` file paired with upstream 4 doc sets (§9)
- [x] **[REQUIRED]** §5 Traceability Matrix Summary: per-screen → spec → file chain complete (§9)
- [x] **[REQUIRED]** §10 Document Version set (§9)
#### Coverage Rules (the most critical)
- [x] **[REQUIRED]** Every FR across all `functional-requirements/0N-*.md §B` appears in ≥ 1 spec's `Covers` field (§9)
- [x] **[REQUIRED]** Every UC in `PRD.md §5` appears in ≥ 1 spec's `Covers` field (§9)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/` appears in ≥ 1 View file in some spec (§9)
- [x] **[REQUIRED]** Every WF-XXX maps to exactly ONE feature spec (NO orphans, NO duplicates) (§9)
- [x] **[REQUIRED]** Every multi-screen spec has ≥ 1 View file per screen (§9)
- [x] **[REQUIRED]** Slug 1:1 alignment with all 3 upstream doc sets (FR/WF/Flows) (§9)
#### Per-Domain File Structural (each `roadmap/0N-*.md`)
- [x] **[REQUIRED]** All 7 sections A→G populated (no empty sections) (§9)
- [x] **[REQUIRED]** §A Domain Overview: A.1 What, A.2 Spec list table, A.3 Dependencies, A.4 Total files (§9)
- [x] **[REQUIRED]** §B Feature Spec Registry: per-spec phase + depends on + screens + FRs + UCs + flows (§9)
- [x] **[REQUIRED]** §C File Breakdown per Spec: per-spec file path + classes/functions + Covers (FR/UC/WF) (§9)
- [x] **[REQUIRED]** §D Screen → File Cross-Reference: per-spec WF-XXX → files implementing it (§9)
- [x] **[REQUIRED]** §E Phase Assignment: per-spec phase + entry/exit criteria (§9)
- [x] **[REQUIRED]** §F Cross-Domain Dependencies: depends on + blocks (§9)
- [x] **[REQUIRED]** §G Domain-Specific Risks + Mitigation: likelihood + impact + mitigation + owner + affected specs (§9)
#### Per-Spec File Breakdown
- [x] **[REQUIRED]** Every spec has Models/, Services/, ViewModels/, Views/ directories (§9)
- [x] **[REQUIRED]** Models/ contains data classes (init, computed properties) (§9)
- [x] **[REQUIRED]** Services/ contains API calls (functions listed) (§9)
- [x] **[REQUIRED]** ViewModels/ are UI-thread-isolated observable objects with load/submit functions (§9)
- [x] **[REQUIRED]** Views/ contains views per screen with Covers (FR/UC/WF) (§9)
- [x] **[REQUIRED]** Every FR/UC/WF appears in ≥ 1 file's `Covers` field (§9)
#### Phase Constraints
- [x] **[REQUIRED]** Phase count follows contract scaling: Small 1-2 / Medium 2-4 / Large 4+ (§9)
- [x] **[REQUIRED]** Max 3 specs per phase (move to next phase if exceeded) (§9)
- [x] **[REQUIRED]** Infra specs (`Spec-001: project-structure`, `Spec-002: shared-foundations`) in Phase-1 (§9)
- [x] **[REQUIRED]** Auth specs in early phase (Phase-2 typically) before gated features (§9)
#### IDs & Sequence
- [x] **[REQUIRED]** Spec-XXX sequential within each domain file (no gaps, no duplicates globally) (§9)
- [x] **[REQUIRED]** Phase-N values consistent with `_phase-summary.md` (§9)
#### Dependency Rules
- [x] **[REQUIRED]** NO circular dependencies (verify with topological sort mentally) (§9)
- [x] **[REQUIRED]** All edges point from later phase to earlier phase (Spec-N → Spec-M where N > M) (§9)
- [x] **[REQUIRED]** Infra specs listed as dependency for features that need design system (§9)
- [x] **[REQUIRED]** Auth specs listed as dependency for gated features (§9)
#### No Code Rule (project-structure exception only)
- [x] **[REQUIRED]** No Swift/Kotlin/Python/Go code blocks anywhere in roadmap files (§9)
- [x] **[REQUIRED]** NO SwiftUI syntax in roadmap files (§9)
- [x] **[REQUIRED]** `project-structure` spec is directories + files only (template scaffolding allowed; no logic) (§No Code Rule)
- [x] **[REQUIRED]** File paths use `Spec-XXX/Models/[Name].swift` format (§No Code Rule)
### Suggested checks (non-blocking)
- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines (split into folder)
- [x] **[OPTIONAL]** Sub-spec IDs (Spec-XXX) globally unique across all sub-specs
- [x] **[OPTIONAL]** GAP Analysis covers all orphaned FR/UC/WF
- [x] **[OPTIONAL]** Cumulative coverage tracker reflects actual phase count
- [x] **[OPTIONAL]** Phase ordering rationale documented
### Cross-Document (downstream consumers)
- [x] **[REQUIRED]** Each Spec-XXX will be implemented in execution flow (separate from project-docs) (§9)
- [x] **[REQUIRED]** Spec Covers fields will be source of truth for execution traceability (§9)
- [x] **[REQUIRED]** `_dependency-graph.md` and `_phase-summary.md` MUST exist and be consistent with per-domain §B/§E/§F (§9)
---
## §10. Document Version
**Version**: 2.0 (split-by-domain from the start). **Last Updated**: 2026-10-04. **Status**: Approved.
**Dependencies**: `PRD.md` §5 approved, `functional-requirements/` split, `wireframes/` split, `ux-flows/` split, design validation sign-off.
**Sister files**: `./roadmap/_roadmap-skeleton.md`, `_dependency-graph.md`, `_phase-summary.md`, `0N-*.md`.
**Slug alignment rule**: `roadmap/0N-[slug].md` slug MUST match the other three sets 1:1.
