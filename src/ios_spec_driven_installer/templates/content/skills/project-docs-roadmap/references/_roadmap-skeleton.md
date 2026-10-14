# Roadmap Per-Domain File Skeleton

> **Reference template** — `project-docs-roadmap` agent generates one `roadmap/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific content.
> Slug rule: feature group name → lowercase, hyphenated. **Must match `functional-requirements/`, `wireframes/`, `ux-flows/` slug 1:1**.

---

## File naming convention

```
roadmap/
├── 0N-[slug-from-prd-§2.N].md    # MUST match PRD §5 feature-group order (same index 0N, same slug) + functional-requirements/ + wireframes/ + ux-flows/
├── ...
├── _roadmap-skeleton.md            # this file (reference)
├── _dependency-graph.md            # app-wide dependency graph
└── _phase-summary.md               # consolidated phase view
```

---

## Per-domain file structure (sections A→G)

```markdown
# [NN] — [Domain Name]

> Part of: Implementation Roadmap (master: ../Project_Implementation_Roadmap.md)
> Dependency graph: ../roadmap/_dependency-graph.md
> Phase summary: ../roadmap/_phase-summary.md
> Source UC: PRD.md §5 (UC-XXX + GF flows)             ← 1:1 match
> Source FR file: ../../functional-requirements/0N-[slug].md ← 1:1 match
> Source WF file: ../../wireframes/0N-[slug].md             ← 1:1 match
> Source Flow file: ../../ux-flows/0N-[slug].md             ← 1:1 match
> Phase: Phase-N | Owner: [Tech Lead]

## A. Domain Overview

### A.1 What this domain covers
[1 paragraph: which feature specs belong to this domain]

### A.2 Spec list

| Spec ID | Name | Sub-spec? | Phase | FRs covered | UCs covered | Screens covered |
|---------|------|-----------|-------|--------------|--------------|-------------------|
| Spec-XXX | [name] | [yes/no] | Phase-N | FR-XXX → FR-YYY | UC-XXX → UC-YYY | WF-XXX → WF-YYY |
| ... | ... | ... | ... | ... | ... | ... |

### A.3 Dependencies

**Depends on** (specs that must complete first):
- Spec-YYY (in same phase or earlier)
- shared-foundations (always)

**Blocks** (specs that depend on this domain):
- Spec-XXX (in later phase, depends on this domain)

### A.4 Total files in this domain
[Auto-count from §C]

---

## B. Feature Spec Registry

> One subsection per spec (or sub-spec) in this domain. Sub-spec when triggered (>5 High FRs OR >15 total FRs OR >500 lines).

### B.1 Spec-XXX: [Feature Spec Name]

**Sub-spec?**: No (or Yes — see `0M-[sub-feature].md`)
**Phase**: Phase-N
**Depends on**: Spec-YYY, Spec-ZZZ
**Status**: Planned / In Progress / Completed / Deferred

**Screens covered** (WF-XXX):
- WF-XXX (from `wireframes/0N-[slug].md §B.X`)
- WF-YYY

**FRs covered** (cite `functional-requirements/0N-[slug].md §B`):
- FR-XXX → FR-XXX (Name)
- FR-YYY → FR-YYY (Name)

**UCs covered** (cite `PRD.md §5`):
- UC-XXX (Name)
- UC-YYY (Name)

**Flows covered** (cite `ux-flows/0N-[slug].md §B`):
- Flow-XXX (Name)
- Flow-YYY (Name)

**Sub-spec decomposition** (if triggered):
- Sub-spec 1: `0M-[sub-feature-1].md` — [scope]
- Sub-spec 2: `0M-[sub-feature-2].md` — [scope]

**Risks + mitigation** (cite domain §G):
- Risk: [...]
- Mitigation: [...]

---

### B.2 Spec-YYY: [Next Spec]
[Repeat structure for every spec in this domain]

---

## C. File Breakdown per Spec

> Per-spec, enumerate every file. Each file MUST include path, key functions/classes, what it covers.

### Spec-XXX: [Name] — File Breakdown

**Source FR/UC/WF**: cite from §B.1 above
**Source Wireframe**: `wireframes/0N-[slug].md §B.X`
**Source Flow**: `ux-flows/0N-[slug].md §B.X`

**Files**:

```
Spec-XXX/
├── Models/
│   └── [ModelName].swift
│       Classes/structs: [ModelName]
│       Functions: init, computed properties
│       Covers: FR-XXX
├── Services/
│   └── [ServiceName].swift
│       Classes: [ServiceName]
│       Functions: [fetchData], [saveData]
│       Covers: FR-XXX, FR-YYY
├── ViewModels/
│   └── [ViewModelName].swift
│       Classes: [ViewModelName] (@MainActor, ObservableObject)
│       Functions: [load], [submit]
│       Covers: FR-XXX
└── Views/
    ├── [ViewName].swift
    │   Components: [View], [ComponentName]
    │   Covers: FR-XXX, UC-XXX, WF-XXX
    └── [ViewName2].swift
        Components: [View], [ComponentName2]
        Covers: FR-XXX, UC-XXX, WF-XXX
```

**Rules:**
- Every FR must appear in at least one file's `Covers`
- Every UC must appear in at least one file's `Covers`
- Every WF must appear in at least one file's `Covers`
- A feature spec with multiple screens MUST have at least one View file per screen (WF-XXX)

---

### Spec-YYY: [Next Spec] — File Breakdown
[Repeat structure]

---

## D. Screen → File Cross-Reference

> Per spec, map WF-XXX → files implementing it.

### Spec-XXX — Screen-to-File

```
WF-XXX → Models/[X].swift, ViewModels/[Y].swift, Views/[Z].swift
WF-YYY → ViewModels/[Y].swift, Views/[Z2].swift
```

**Rule**: every WF-XXX must have ≥1 View file. If a screen has zero View files, it is unimplemented — flag as GAP.

---

## E. Phase Assignment

**This domain's specs land in**:

| Spec ID | Phase | Entry criteria | Exit criteria |
|---------|-------|----------------|----------------|
| Spec-XXX | Phase-N | [what must be done before starting] | [what must be done to consider complete] |
| Spec-YYY | Phase-N+1 | [entry] | [exit] |

---

## F. Cross-Domain Dependencies

**This domain depends on** (other domains whose specs must complete first):

| Depends on | Spec | Reason |
|-----------|------|--------|
| `0M-[other-slug]` | Spec-XXX | [why this domain needs that spec] |

**This domain blocks** (other domains that depend on this):

| Blocks | Spec | Reason |
|--------|------|--------|
| `0M-[other-slug]` | Spec-XXX | [why that domain needs this spec] |

---

## G. Domain-Specific Risks + Mitigation

> Per-domain risks that aren't captured in `_dependency-graph.md` or `_phase-summary.md`.

### Risk: [Description]

- **Likelihood**: High / Medium / Low
- **Impact**: High / Medium / Low
- **Mitigation**: [concrete actions to reduce risk]
- **Owner**: [Tech Lead]
- **Affected specs**: Spec-XXX, Spec-YYY

### Risk: [Next Risk]
[Repeat]

---

**Domain Version**: 1.0
**Last Updated**: 2026
**Owner**: [Tech Lead name]

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [ ] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Spec list table (Spec ID, Name, Sub-spec?, Phase, FRs, UCs, Screens), A.3 Dependencies (depends on + blocks), A.4 Total files in domain (§Structural)
- [ ] **[REQUIRED]** §B Feature Spec Registry — per-spec: Sub-spec?, Phase, Depends on, Status, Screens covered (WF-XXX), FRs covered (with cite), UCs covered (with cite), Flows covered, Sub-spec decomposition (if triggered), Risks (§Structural)
- [ ] **[REQUIRED]** §C File Breakdown per Spec — per-spec file path (Models/Services/ViewModels/Views) + classes/functions + Covers (FR/UC/WF) (§Structural)
- [ ] **[REQUIRED]** §D Screen → File Cross-Reference — per-spec WF-XXX → files implementing it (§Structural)
- [ ] **[REQUIRED]** §E Phase Assignment — per-spec entry criteria + exit criteria (§Structural)
- [ ] **[REQUIRED]** §F Cross-Domain Dependencies — this domain depends on + blocks (§Structural)
- [ ] **[REQUIRED]** §G Domain-Specific Risks + Mitigation — Risk + Likelihood + Impact + Mitigation + Owner + Affected specs (§Structural)

#### Counts (verify with grep)
- [ ] **[REQUIRED]** Total Specs in this domain: __ (§Counts)
- [ ] **[REQUIRED]** Total Files (estimated): __ (§Counts)
- [ ] **[REQUIRED]** Total Screens covered: __ (distinct WF-XXX) (§Counts)
- [ ] **[REQUIRED]** Total FRs covered: __ (§Counts)
- [ ] **[REQUIRED]** Total UCs covered: __ (§Counts)
- [ ] **[REQUIRED]** High-priority FRs: __ (≤ 5 OR sub-spec rule triggered) (§Counts)

#### IDs & Sequence
- [ ] **[REQUIRED]** Spec-XXX sequential within this file (no gaps, no duplicates globally) (§IDs)
- [ ] **[REQUIRED]** Phase-N values consistent with `_phase-summary.md` (§IDs)
- [ ] **[REQUIRED]** Once assigned, Spec IDs never change (no renumbering when adding new) (§IDs)

#### Phase Constraints (strict)
- [ ] **[REQUIRED]** Phase count follows contract scaling: Small 1-2 / Medium 2-4 / Large 4+ (§Phase Constraints)
- [ ] **[REQUIRED]** Max 3 specs per phase (move to next phase if exceeded) (§Phase Constraints)
- [ ] **[REQUIRED]** Infra specs (`Spec-001: project-structure`, `Spec-002: shared-foundations`) in Phase-1 (§Phase Constraints)
- [ ] **[REQUIRED]** Auth specs in early phase (typically Phase-2) before gated features (§Phase Constraints)

#### Spec Coverage (most critical)
- [ ] **[REQUIRED]** Every FR from `functional-requirements/0N-[slug].md §B` appears in ≥ 1 spec's `Covers` (§Coverage)
- [ ] **[REQUIRED]** Every UC from `PRD.md §5` appears in ≥ 1 spec's `Covers` (§Coverage)
- [ ] **[REQUIRED]** Every WF-XXX from `wireframes/0N-[slug].md §B` appears in EXACTLY 1 spec's `Covers` (NO orphans, NO duplicates) (§Coverage)
- [ ] **[REQUIRED]** Every multi-screen spec has ≥ 1 View file per screen (§Coverage)
- [ ] **[REQUIRED]** Zero files assigned → flag as GAP in §G (§Coverage)

#### Dependency Rules
- [ ] **[REQUIRED]** NO circular dependencies (verify with topological sort mentally) (§Dependency Rules)
- [ ] **[REQUIRED]** All edges point from later phase to earlier phase (Spec-N → Spec-M where N > M) (§Dependency Rules)
- [ ] **[REQUIRED]** Infra specs listed as dependency for features that need design system (§Dependency Rules)
- [ ] **[REQUIRED]** Auth specs listed as dependency for gated features (§Dependency Rules)

#### No Code Rule (project-structure exception only)
- [ ] **[REQUIRED]** NO Swift/Kotlin/Python/Go code blocks anywhere in roadmap files (§No Code Rule)
- [ ] **[REQUIRED]** NO SwiftUI syntax (no `@State`, `@StateObject`, `@MainActor`, `.sheet`, `NavigationStack`) (§No Code Rule)
- [ ] **[REQUIRED]** `project-structure` spec is directories + files only (template scaffolding allowed; no logic) (§No Code Rule)
- [ ] **[REQUIRED]** File paths use `Spec-XXX/Models/[Name].swift` format (§No Code Rule)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines
- [ ] **[OPTIONAL]** Sub-spec IDs (Spec-XXX) globally unique across all sub-specs
- [ ] **[OPTIONAL]** Every risk has Owner assigned
- [ ] **[OPTIONAL]** Phase entry/exit criteria are testable (not vague)

### Cross-Document (consistency with cross-cutting files)
- [ ] **[REQUIRED]** Slug 1:1 with `functional-requirements/`, `wireframes/`, `ux-flows/` (4-way alignment) (§Cross-Document)
- [ ] **[REQUIRED]** `_dependency-graph.md` includes all this domain's specs in Spec Catalog (§Cross-Document)
- [ ] **[REQUIRED]** `_phase-summary.md` entry/exit criteria match this file's §E (§Cross-Document)
- [ ] **[REQUIRED]** Every WF-XXX mapped in `_dependency-graph.md` exactly once (§Cross-Document)