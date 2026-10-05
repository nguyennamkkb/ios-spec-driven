# 05 — Engagement and Habit

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-019, UC-020, UC-021 + GF-005) ← 1:1 match
> Source FR file: ../functional-requirements/05-engagement-and-habit.md ← 1:1 match
> Source WF file: ../wireframes/05-engagement-and-habit.md ← 1:1 match
> Source Flow file: ../ux-flows/05-engagement-and-habit.md ← 1:1 match
> Phase: Phase-3 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain covers
One spec owns quiet habit machinery: one reminder, kind streaks, leak-free widgets. No sub-spec (3 FRs, 2 High).

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-007 | engagement-and-habit | No | Phase-3 | FR-019 → FR-021 | UC-019 → UC-021 | WF-020 → WF-022 |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-001 project-structure
- Spec-002 shared-foundations (notification helper, widget extension scaffold)
- Spec-003 check-in-and-logging (streak credit signal, Today target)

**Blocks** (specs that depend on this domain):
- None (rescue links target Spec-003 screens, no build dependency)

### A.4 Total files in this domain
6 (auto-count from §C)

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-007: engagement-and-habit

**Sub-spec?**: No
**Phase**: Phase-3
**Depends on**: Spec-001, Spec-002, Spec-003
**Status**: Planned

**Screens covered** (WF-XXX):
- WF-020 (from `wireframes/05-engagement-and-habit.md §G`)
- WF-021
- WF-022

**FRs covered** (cite `functional-requirements/05-engagement-and-habit.md §B`):
- FR-019 → FR-021 (Silent-when-logged reminder; Kind streaks; Glanceable widgets)

**UCs covered** (cite `PRD.md §5`):
- UC-019 (Smart reminders)
- UC-020 (Streaks and milestones)
- UC-021 (Widgets)

**Flows covered** (cite `ux-flows/05-engagement-and-habit.md §B`):
- Flow-024 (Reminder Settings)
- Flow-025 + Flow-028 (Streaks + stale recovery)
- Flow-026 (Widget Gallery)
- Flow-027 (Denied permission)

**Sub-spec decomposition** (if triggered):
- None (3 FRs — rule not triggered)

**Risks + mitigation** (cite domain §G):
- Risk: duplicate notifications from non-idempotent rebuild
- Mitigation: rebuild replaces pending requests by identifier; 30-day notification audit

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-007: engagement-and-habit — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/05-engagement-and-habit.md §G`
**Source Flow**: `ux-flows/05-engagement-and-habit.md §B`

**Files**:

```
Spec-007/
├── Services/
│   ├── ReminderScheduler.swift
│   │   Classes: ReminderScheduler
│   │   Functions: [rebuildSchedule], [fireTest], [isSilentToday]
│   │   Covers: FR-019
│   └── StreakStore.swift
│       Classes: StreakStore
│       Functions: [creditDay], [currentStreak], [milestones]
│       Covers: FR-020
├── ViewModels/
│   └── HabitViewModel.swift
│       Classes: HabitViewModel (UI-thread-isolated observable object)
│       Functions: [load], [saveSchedule], [shareMilestone]
│       Covers: FR-019, FR-020
└── Views/
    ├── ReminderSettingsView.swift
    │   Components: switch, time wheel, day chips, tone picker
    │   Covers: FR-019, UC-019, WF-020
    ├── StreaksView.swift
    │   Components: counter, milestone shelf, miss note
    │   Covers: FR-020, UC-020, WF-021
    └── WidgetGalleryView.swift
        Components: previews, setup guide, privacy note
        Covers: FR-021, UC-021, WF-022
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-007 — Screen-to-File

```
WF-020 → Services/ReminderScheduler.swift, ViewModels/HabitViewModel.swift, Views/ReminderSettingsView.swift
WF-021 → Services/StreakStore.swift, ViewModels/HabitViewModel.swift, Views/StreaksView.swift
WF-022 → Views/WidgetGalleryView.swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-007 | Phase-3 | Spec-003 credit signal works; notification permission testable | Max 1 nudge/day verified over 7 days; misses cost only count; widgets leak no text; Flow-024→Flow-028 pass |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| `01-check-in-and-logging` | Spec-003 | Streak credit signal + Today target screens |
| (infra) | Spec-001, Spec-002 | Directories, notification helper, widget scaffold |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| — | — | None (no build-time dependents) |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: Notification duplication + battery (reliability)

- **Likelihood**: Medium
- **Impact**: High
- **Mitigation**: Idempotent rebuild by identifier; local-only scheduling (no polling); background drain measured under budget
- **Owner**: Tech Lead
- **Affected specs**: Spec-007

### Risk: Widget text leak (privacy)

- **Likelihood**: Low
- **Impact**: High
- **Mitigation**: Payload inspection in review (glyph + count only); lock-screen variant audited separately
- **Owner**: Tech Lead
- **Affected specs**: Spec-007

---

**Domain Version**: 1.0
**Last Updated**: 2026-10-04
**Owner**: Tech Lead

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [x] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Spec list table (Spec ID, Name, Sub-spec?, Phase, FRs, UCs, Screens), A.3 Dependencies (depends on + blocks), A.4 Total files in domain (§Structural)
- [x] **[REQUIRED]** §B Feature Spec Registry — per-spec: Sub-spec?, Phase, Depends on, Status, Screens covered (WF-XXX), FRs covered (with cite), UCs covered (with cite), Flows covered, Sub-spec decomposition (if triggered), Risks (§Structural)
- [x] **[REQUIRED]** §C File Breakdown per Spec — per-spec file path (Models/Services/ViewModels/Views) + classes/functions + Covers (FR/UC/WF) (§Structural)
- [x] **[REQUIRED]** §D Screen → File Cross-Reference — per-spec WF-XXX → files implementing it (§Structural)
- [x] **[REQUIRED]** §E Phase Assignment — per-spec entry criteria + exit criteria (§Structural)
- [x] **[REQUIRED]** §F Cross-Domain Dependencies — this domain depends on + blocks (§Structural)
- [x] **[REQUIRED]** §G Domain-Specific Risks + Mitigation — Risk + Likelihood + Impact + Mitigation + Owner + Affected specs (§Structural)

#### Counts (verify with grep)
- [x] **[REQUIRED]** Total Specs in this domain: 1 (§Counts)
- [x] **[REQUIRED]** Total Files (estimated): 6 (§Counts)
- [x] **[REQUIRED]** Total Screens covered: 3 (distinct WF-XXX) (§Counts)
- [x] **[REQUIRED]** Total FRs covered: 3 (§Counts)
- [x] **[REQUIRED]** Total UCs covered: 3 (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 2 (≤ 5 OR sub-spec rule triggered) (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Spec-XXX sequential within this file (no gaps, no duplicates globally) (§IDs)
- [x] **[REQUIRED]** Phase-N values consistent with `_phase-summary.md` (§IDs)
- [x] **[REQUIRED]** Once assigned, Spec IDs never change (no renumbering when adding new) (§IDs)

#### Phase Constraints (strict)
- [x] **[REQUIRED]** Phase count follows contract scaling: Small 1-2 / Medium 2-4 / Large 4+ (§Phase Constraints)
- [x] **[REQUIRED]** Max 3 specs per phase (move to next phase if exceeded) (§Phase Constraints)
- [x] **[REQUIRED]** Infra specs (`Spec-001: project-structure`, `Spec-002: shared-foundations`) in Phase-1 (§Phase Constraints)
- [x] **[REQUIRED]** Auth specs in early phase (typically Phase-2) before gated features (§Phase Constraints)

#### Spec Coverage (most critical)
- [x] **[REQUIRED]** Every FR from `functional-requirements/05-engagement-and-habit.md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/05-engagement-and-habit.md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
- [x] **[REQUIRED]** Every multi-screen spec has ≥ 1 View file per screen (§Coverage)
- [x] **[REQUIRED]** Zero files assigned → flag as GAP in §G (§Coverage)

#### Dependency Rules
- [x] **[REQUIRED]** NO circular dependencies (verify with topological sort mentally) (§Dependency Rules)
- [x] **[REQUIRED]** All edges point from later phase to earlier phase (Spec-N → Spec-M where N > M) (§Dependency Rules)
- [x] **[REQUIRED]** Infra specs listed as dependency for features that need design system (§Dependency Rules)
- [x] **[REQUIRED]** Auth specs listed as dependency for gated features (§Dependency Rules)

#### No Code Rule (project-structure exception only)
- [x] **[REQUIRED]** NO Swift/Kotlin/Python/Go code blocks anywhere in roadmap files (§No Code Rule)
- [x] **[REQUIRED]** NO SwiftUI syntax (no `@State`, `@StateObject`, `@MainActor`, `.sheet`, `NavigationStack`) (§No Code Rule)
- [x] **[REQUIRED]** `project-structure` spec is directories + files only (template scaffolding allowed; no logic) (§No Code Rule)
- [x] **[REQUIRED]** File paths use `Spec-XXX/Models/[Name].swift` format (§No Code Rule)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines
- [x] **[OPTIONAL]** Sub-spec IDs (Spec-XXX) globally unique across all sub-specs
- [x] **[OPTIONAL]** Every risk has Owner assigned
- [x] **[OPTIONAL]** Phase entry/exit criteria are testable (not vague)

### Cross-Document (consistency with cross-cutting files)
- [x] **[REQUIRED]** Slug 1:1 with `functional-requirements/`, `wireframes/`, `ux-flows/` (4-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** `_dependency-graph.md` includes all this domain's specs in Spec Catalog (§Cross-Document)
- [x] **[REQUIRED]** `_phase-summary.md` entry/exit criteria match this file's §E (§Cross-Document)
- [x] **[REQUIRED]** Every WF-XXX mapped in `_dependency-graph.md` exactly once (§Cross-Document)
