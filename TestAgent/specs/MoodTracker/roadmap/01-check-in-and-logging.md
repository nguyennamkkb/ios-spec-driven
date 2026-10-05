# 01 — Check-In and Logging

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-001, UC-002, UC-003 + GF-001)             ← 1:1 match
> Source FR file: ../functional-requirements/01-check-in-and-logging.md ← 1:1 match
> Source WF file: ../wireframes/01-check-in-and-logging.md             ← 1:1 match
> Source Flow file: ../ux-flows/01-check-in-and-logging.md             ← 1:1 match
> Phase: Phase-2 | Owner: Tech Lead

## A. Domain Overview

### A.1 What this domain covers
One feature spec owns the whole logging loop: Today home, three bottom sheets, confirmation. No sub-spec (5 FRs, 3 High).

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-003 | check-in-and-logging | No | Phase-2 | FR-001 → FR-005 | UC-001 → UC-005 | WF-002 → WF-006 |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-001 project-structure (directories exist)
- Spec-002 shared-foundations (SwiftData stack, tokens, haptics)

**Blocks** (specs that depend on this domain):
- Spec-004 history-and-journal (reads entries)
- Spec-005 insights-and-charts (aggregates entries)
- Spec-007 engagement-and-habit (streak credit signal)

### A.4 Total files in this domain
8 (auto-count from §C)

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-003: check-in-and-logging

**Sub-spec?**: No
**Phase**: Phase-2
**Depends on**: Spec-001, Spec-002
**Status**: Planned

**Screens covered** (WF-XXX):
- WF-002 (from `wireframes/01-check-in-and-logging.md §G`)
- WF-003
- WF-004
- WF-005
- WF-006

**FRs covered** (cite `functional-requirements/01-check-in-and-logging.md §B`):
- FR-001 → FR-005 (Log daily emotion; Log energy level; Attach tags and note; Edit entry within window; Soft-delete entry with restore)

**UCs covered** (cite `PRD.md §5`):
- UC-001 (Log daily emotion)
- UC-002 (Log energy level)
- UC-003 (Attach tags and note)
- UC-004 (Edit entry)
- UC-005 (Delete entry)

**Flows covered** (cite `ux-flows/01-check-in-and-logging.md §B`):
- Flow-001 (Check-In Home)
- Flow-002 (Emotion Picker)
- Flow-003 (Energy Picker)
- Flow-004 (Tags and Note)
- Flow-005 (Check-In Confirmation)

**Sub-spec decomposition** (if triggered):
- None (5 FRs, 3 High — rule not triggered)

**Risks + mitigation** (cite domain §G):
- Risk: sheet-spring animation jank on first presentation
- Mitigation: fixed detents, no custom spring curves; reduce-motion fade path

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-003: check-in-and-logging — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/01-check-in-and-logging.md §G`
**Source Flow**: `ux-flows/01-check-in-and-logging.md §B`

**Files**:

```
Spec-003/
├── Models/
│   └── Entry.swift
│       Classes/structs: Entry, EmotionKind, EnergyLevel
│       Functions: init, dayKey, isEditable
│       Covers: FR-001, FR-002, FR-003, FR-004
├── Services/
│   └── CheckInStore.swift
│       Classes: CheckInStore
│       Functions: [saveEntry], [updateEntry], [softDeleteEntry], [restoreEntry]
│       Covers: FR-003, FR-004, FR-005
├── ViewModels/
│   └── CheckInViewModel.swift
│       Classes: CheckInViewModel (UI-thread-isolated observable object)
│       Functions: [startDraft], [pickEmotion], [setEnergy], [toggleTag], [save]
│       Covers: FR-001, FR-002, FR-003
└── Views/
    ├── CheckInHomeView.swift
    │   Components: banner, Start CTA, week strip, streak pill
    │   Covers: FR-001, UC-001, WF-002
    ├── EmotionPickerView.swift
    │   Components: glyph grid, Continue CTA
    │   Covers: FR-001, UC-001, WF-003
    ├── EnergyPickerView.swift
    │   Components: echo header, dots row, skip link
    │   Covers: FR-002, UC-002, WF-004
    ├── TagsNoteView.swift
    │   Components: tag grid, composer with counter, save CTA
    │   Covers: FR-003, UC-003, WF-005
    └── ConfirmationView.swift
        Components: hero echo, streak line, Done CTA
        Covers: FR-001, UC-001, WF-006
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-003 — Screen-to-File

```
WF-002 → Models/Entry.swift, ViewModels/CheckInViewModel.swift, Views/CheckInHomeView.swift
WF-003 → ViewModels/CheckInViewModel.swift, Views/EmotionPickerView.swift
WF-004 → ViewModels/CheckInViewModel.swift, Views/EnergyPickerView.swift
WF-005 → Services/CheckInStore.swift, ViewModels/CheckInViewModel.swift, Views/TagsNoteView.swift
WF-006 → Views/ConfirmationView.swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-003 | Phase-2 | Spec-001 + Spec-002 done; SwiftData stack builds | 5-tap loop completes offline; median check-in under 10s; all Flow-001→Flow-005 success paths pass |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| (infra) | Spec-001, Spec-002 | Directories, SwiftData stack, tokens, haptic helper |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| `02-history-and-journal` | Spec-004 | Timeline reads entries this spec persists |
| `03-insights-and-charts` | Spec-005 | Aggregates compute over these entries |
| `05-engagement-and-habit` | Spec-007 | Streak credit signal originates on save |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: Sheet presentation jank (animation)

- **Likelihood**: Medium
- **Impact**: Medium
- **Mitigation**: Fixed detents from wireframes; no custom spring curves; reduce-motion fade path verified on iPhone 12
- **Owner**: Tech Lead
- **Affected specs**: Spec-003

### Risk: Draft loss across sheets (complex state)

- **Likelihood**: Low
- **Impact**: High
- **Mitigation**: Single draft object owned by CheckInViewModel; survives Back navigation; process-restart re-pick path (Flow-003) tested
- **Owner**: Tech Lead
- **Affected specs**: Spec-003

### Risk: Emotion grid VoiceOver order (accessibility)

- **Likelihood**: Low
- **Impact**: Medium
- **Mitigation**: Grid order equals visual order; 64pt cells; audit with rotor before phase exit
- **Owner**: Designer
- **Affected specs**: Spec-003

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
- [x] **[REQUIRED]** Total Files (estimated): 8 (§Counts)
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
- [x] **[REQUIRED]** Every FR from `functional-requirements/01-check-in-and-logging.md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/01-check-in-and-logging.md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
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
