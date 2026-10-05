# 03 — Insights and Charts

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-010, UC-011, UC-012, UC-013, UC-014 + GF-003) ← 1:1 match
> Source FR file: ../functional-requirements/03-insights-and-charts.md ← 1:1 match
> Source WF file: ../wireframes/03-insights-and-charts.md ← 1:1 match
> Source Flow file: ../ux-flows/03-insights-and-charts.md ← 1:1 match
> Phase: Phase-3 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain covers
One spec owns sentence-first charts: trend hub, mix bars, energy scatter, tag ranking, weekly verdict. No sub-spec (5 FRs, 3 High).

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-005 | insights-and-charts | No | Phase-3 | FR-010 → FR-014 | UC-010 → UC-014 | WF-011 → WF-015 |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-001 project-structure
- Spec-002 shared-foundations (chart tokens, Swift Charts setup)
- Spec-003 check-in-and-logging (entry corpus)

**Blocks** (specs that depend on this domain):
- Spec-006 ai-guidance (reads aggregates)

### A.4 Total files in this domain
7 (auto-count from §C)

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-005: insights-and-charts

**Sub-spec?**: No
**Phase**: Phase-3
**Depends on**: Spec-001, Spec-002, Spec-003
**Status**: Planned

**Screens covered** (WF-XXX):
- WF-011 (from `wireframes/03-insights-and-charts.md §G`)
- WF-012
- WF-013
- WF-014
- WF-015

**FRs covered** (cite `functional-requirements/03-insights-and-charts.md §B`):
- FR-010 → FR-014 (Trend; Distribution; Energy linkage; Tag ranking; Weekly report)

**UCs covered** (cite `PRD.md §5`):
- UC-010 (Mood trend chart)
- UC-011 (Emotion distribution)
- UC-012 (Energy correlation)
- UC-013 (Tag impact ranking)
- UC-014 (Weekly report)

**Flows covered** (cite `ux-flows/03-insights-and-charts.md §B`):
- Flow-012 (Trend Dashboard)
- Flow-013 (Emotion Distribution)
- Flow-014 (Energy Correlation)
- Flow-015 (Tag Correlation)
- Flow-016 (Weekly Report)

**Sub-spec decomposition** (if triggered):
- None (5 FRs, 3 High — rule not triggered)

**Risks + mitigation** (cite domain §G):
- Risk: 90-day recompute exceeds render budget
- Mitigation: cached datasets, dirty-flag recompute only, timed probe before exit

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-005: insights-and-charts — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/03-insights-and-charts.md §G`
**Source Flow**: `ux-flows/03-insights-and-charts.md §B`

**Files**:

```
Spec-005/
├── Models/
│   └── Aggregates.swift
│       Classes/structs: DayAverage, TagDelta, WeekVerdict
│       Functions: init, computed summaries
│       Covers: FR-010, FR-011, FR-012, FR-013, FR-014
├── Services/
│   └── TrendCalculator.swift
│       Classes: TrendCalculator
│       Functions: [trendForRange], [distributionForRange], [energyLinkage], [tagRanking], [weeklyReport]
│       Covers: FR-010, FR-011, FR-012, FR-013, FR-014
├── ViewModels/
│   └── InsightsViewModel.swift
│       Classes: InsightsViewModel (UI-thread-isolated observable object)
│       Functions: [load], [changeRange], [scrub]
│       Covers: FR-010, FR-013, FR-014
└── Views/
    ├── TrendView.swift
    │   Components: takeaway banner, range chips, trend card, drill cards
    │   Covers: FR-010, UC-010, WF-011
    ├── MixView.swift
    │   Components: mix sentence, share bars
    │   Covers: FR-011, UC-011, WF-012
    ├── EnergyView.swift
    │   Components: linkage sentence, scatter card, footnote
    │   Covers: FR-012, UC-012, WF-013
    ├── TagsView.swift
    │   Components: findings lines, ranked rows, sort control
    │   Covers: FR-013, UC-013, WF-014
    └── ReportView.swift
        Components: verdict header, day cards, archive, share control
        Covers: FR-014, UC-014, WF-015
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-005 — Screen-to-File

```
WF-011 → Models/Aggregates.swift, Services/TrendCalculator.swift, ViewModels/InsightsViewModel.swift, Views/TrendView.swift
WF-012 → Services/TrendCalculator.swift, Views/MixView.swift
WF-013 → Services/TrendCalculator.swift, Views/EnergyView.swift
WF-014 → Services/TrendCalculator.swift, ViewModels/InsightsViewModel.swift, Views/TagsView.swift
WF-015 → Models/Aggregates.swift, Services/TrendCalculator.swift, Views/ReportView.swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-005 | Phase-3 | Spec-003 corpus exists with 2+ weeks of TestFlight data; Swift Charts integrated | 90-day recompute under 800ms on iPhone 12; guards render on thin data; Flow-012→Flow-016 pass |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| `01-check-in-and-logging` | Spec-003 | Entry corpus + dirty-flag contract |
| (infra) | Spec-001, Spec-002 | Directories, chart tokens, Swift Charts setup |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| `04-ai-guidance` | Spec-006 | AI reads weekly aggregates produced here |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: Chart transition + scrub performance (animation + custom interaction)

- **Likelihood**: Medium
- **Impact**: Medium
- **Mitigation**: Sentence renders before plot; scrub throttled; reduce-motion disables scrub animation; probe before exit
- **Owner**: Tech Lead
- **Affected specs**: Spec-005

### Risk: VoiceOver data tables + hue-only encoding (accessibility)

- **Likelihood**: Medium
- **Impact**: High
- **Mitigation**: Every chart exposes rotor data table; deltas paired with counts as text; AA audit of chart palette
- **Owner**: Designer
- **Affected specs**: Spec-005

### Risk: Thin-data honesty gaps (complex state)

- **Likelihood**: Low
- **Impact**: High
- **Mitigation**: Guard CTAs on all five screens verified with empty + 3-entry corpora; no plot renders under minimums
- **Owner**: Tech Lead
- **Affected specs**: Spec-005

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
- [x] **[REQUIRED]** Total Files (estimated): 7 (§Counts)
- [x] **[REQUIRED]** Total Screens covered: 5 (distinct WF-XXX) (§Counts)
- [x] **[REQUIRED]** Total FRs covered: 5 (§Counts)
- [x] **[REQUIRED]** Total UCs covered: 5 (§Counts)
- [x] **[REQUIRED]** High-priority FRs: 3 (≤ 5 OR sub-spec rule triggered) (§Counts)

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
- [x] **[REQUIRED]** Every FR from `functional-requirements/03-insights-and-charts.md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/03-insights-and-charts.md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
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
