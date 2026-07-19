# Roadmap Per-Domain File Skeleton

> **Reference template** — `project-docs-roadmap` agent generates one `roadmap/0N-[slug].md` per PRD feature group using this skeleton.
> Read first, then fill with project-specific content.
> Slug rule: feature group name → lowercase, hyphenated. **Must match `use-cases/`, `functional-requirements/`, `wireframes/`, `ux-flows/` slug 1:1**.

---

## File naming convention

```
roadmap/
├── 0N-[slug-from-prd-§2.N].md    # MUST match use-cases/0N-[slug].md + functional-requirements/ + wireframes/ + ux-flows/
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
> Source UC file: ../../use-cases/0N-[slug].md             ← 1:1 match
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

**UCs covered** (cite `use-cases/0N-[slug].md §B`):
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

## Validator Invocation (NEW — v2.0)

After completing this domain file, run:

```bash
python3 scripts/validate_project_docs.py all {{IDE_CONFIG_DIR}}specs/[project-name] [--size ...]
python3 scripts/validate_project_docs.py check catalog-discipline --doc-set roadmap {{IDE_CONFIG_DIR}}specs/[project-name]
python3 scripts/validate_dependency_graph.py all {{IDE_CONFIG_DIR}}specs/[project-name] --size ...
```

Hard fail on:
- `roadmap.slug-alignment-5way` — roadmap slug matches UC + FR + wireframes + ux-flows slug 1:1
- `roadmap.dependency-cycle` — DAG, no cycle (topological sort pass)
- `roadmap.max-specs-per-phase` — ≤3 specs/phase
- `roadmap.fr-coverage` — every FR covered by ≥1 spec
- `roadmap.wf-ownership` — every WF-XXX owned by exactly 1 spec
- `roadmap.phase-ordering` — edges point from later to earlier phase
- `roadmap.no-code` — no Swift/Kotlin/Python/Go code blocks in roadmap files
- `roadmap.sub-spec-depth` — sub-spec folder ≤ 2 levels deep
- `roadmap.phase-count-scaling` — phase count matches project size (Small 1-2, Medium 2-4, Large 4+)

Fix failures before declaring domain complete. Tech Lead review after.
```