# 02 — History and Journal

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-006, UC-007, UC-008, UC-009 + GF-002) ← 1:1 match
> Source FR file: ../functional-requirements/02-history-and-journal.md ← 1:1 match
> Source WF file: ../wireframes/02-history-and-journal.md ← 1:1 match
> Source Flow file: ../ux-flows/02-history-and-journal.md ← 1:1 match
> Phase: Phase-2 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain covers
One spec owns the browsable record: timeline, calendar, search, detail. No sub-spec (4 FRs, 4 High).

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-004 | history-and-journal | No | Phase-2 | FR-006 → FR-009 | UC-006 → UC-009 | WF-007 → WF-010 |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-001 project-structure
- Spec-002 shared-foundations
- Spec-003 check-in-and-logging (entries to browse)

**Blocks** (specs that depend on this domain):
- Spec-005 insights-and-charts (drill landings)
- Spec-006 ai-guidance (citation opens)

### A.4 Total files in this domain
6 (auto-count from §C)

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-004: history-and-journal

**Sub-spec?**: No
**Phase**: Phase-2
**Depends on**: Spec-001, Spec-002, Spec-003
**Status**: Planned

**Screens covered** (WF-XXX):
- WF-007 (from `wireframes/02-history-and-journal.md §G`)
- WF-008
- WF-009
- WF-010

**FRs covered** (cite `functional-requirements/02-history-and-journal.md §B`):
- FR-006 → FR-009 (Browse timeline; Calendar density; Combined search; Entry detail)

**UCs covered** (cite `PRD.md §5`):
- UC-006 (Browse timeline)
- UC-007 (Calendar heat view)
- UC-008 (Search and filter)
- UC-009 (Entry detail)

**Flows covered** (cite `ux-flows/02-history-and-journal.md §B`):
- Flow-006 (History Timeline)
- Flow-007 (Calendar Heat)
- Flow-008 + Flow-010 (Entry Detail + delete-restore)
- Flow-009 + Flow-011 (Search + apply-to-timeline)

**Sub-spec decomposition** (if triggered):
- None (4 FRs, 4 High — rule not triggered)

**Risks + mitigation** (cite domain §G):
- Risk: 12-month timeline scroll jank
- Mitigation: month-paged lazy groups; FPS probe on iPhone 12 before exit

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-004: history-and-journal — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/02-history-and-journal.md §G`
**Source Flow**: `ux-flows/02-history-and-journal.md §B`

**Files**:

```
Spec-004/
├── Services/
│   └── HistoryQuery.swift
│       Classes: HistoryQuery
│       Functions: [fetchRange], [searchEntries], [monthAggregates]
│       Covers: FR-006, FR-007, FR-008
├── ViewModels/
│   └── HistoryViewModel.swift
│       Classes: HistoryViewModel (UI-thread-isolated observable object)
│       Functions: [load], [applyFilter], [clearFilter]
│       Covers: FR-006, FR-008
└── Views/
    ├── TimelineView.swift
    │   Components: day groups, filter bar, scrubber
    │   Covers: FR-006, UC-006, WF-007
    ├── CalendarView.swift
    │   Components: month grid, pager, legend
    │   Covers: FR-007, UC-007, WF-008
    ├── EntryDetailView.swift
    │   Components: hero, context block, edit/delete toolbar
    │   Covers: FR-009, FR-004, FR-005, UC-009, UC-004, UC-005, WF-009
    └── SearchView.swift
        Components: query field, pickers, results
        Covers: FR-008, UC-008, WF-010
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-004 — Screen-to-File

```
WF-007 → Services/HistoryQuery.swift, ViewModels/HistoryViewModel.swift, Views/TimelineView.swift
WF-008 → Services/HistoryQuery.swift, Views/CalendarView.swift
WF-009 → Services/HistoryQuery.swift, Views/EntryDetailView.swift
WF-010 → Services/HistoryQuery.swift, ViewModels/HistoryViewModel.swift, Views/SearchView.swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-004 | Phase-2 | Spec-003 persists entries; local index builds | 12-month scroll without stalls; search under 1s on 2-year corpus; Flow-006→Flow-011 pass |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| `01-check-in-and-logging` | Spec-003 | Entries + edit/delete behaviors mutated here are owned there |
| (infra) | Spec-001, Spec-002 | Directories, store, tokens |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| `03-insights-and-charts` | Spec-005 | Chart drills land on these screens |
| `04-ai-guidance` | Spec-006 | Citation chips open entry detail here |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: Local search index performance (complex state + performance)

- **Likelihood**: Medium
- **Impact**: High
- **Mitigation**: Full-text index over tags/emotions/notes built at save time; timed query test under 1s before exit
- **Owner**: Tech Lead
- **Affected specs**: Spec-004

### Risk: AX5 row overflow (accessibility + adaptive)

- **Likelihood**: Medium
- **Impact**: Medium
- **Mitigation**: Rows wrap to 200% without truncation; audit pass on timeline + search at largest size
- **Owner**: Designer
- **Affected specs**: Spec-004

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
- [x] **[REQUIRED]** Total Screens covered: 4 (distinct WF-XXX) (§Counts)
- [x] **[REQUIRED]** Total FRs covered: 4 (§Counts)
- [x] **[REQUIRED]** Total UCs covered: 4 (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 4 (≤ 5 OR sub-spec rule triggered) (§Counts)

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
- [x] **[REQUIRED]** Every FR from `functional-requirements/02-history-and-journal.md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/02-history-and-journal.md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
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
