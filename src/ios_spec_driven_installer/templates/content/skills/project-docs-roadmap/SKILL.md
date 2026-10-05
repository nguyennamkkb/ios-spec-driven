---
name: project-docs-roadmap
description: Generate the split Implementation Roadmap document set (master index + per-domain files + dependency graph + phase summary). Reads ALL 7 upstream doc-sets (PRD, Overview, Design Direction, screenFeature, function, wireframes, flows) to detect animation / custom interaction / image processing / complex state / design-system / accessibility risks. Phase planning + feature specs + dependencies. Final step before the `ios-spec` skill.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` — Roadmap master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_roadmap-skeleton.md` — 7-section per-domain reference
3. `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_dependency-graph.md` — app-wide dependency graph reference
4. `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_phase-summary.md` — phase template reference
5. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle
6. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (slug alignment + sub-spec rule)
7. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD (tech stack via `Overview.md`, project structure via §7)
8. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` §5 Product Truth (REQUIRED)
9. `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` + `functional-requirements/` — FR (split)
10. `{{IDE_CONFIG_DIR}}specs/[project-name]/Design_Direction.md` §§1–5 (REQUIRED; selected direction + VD annex)
11. `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` + `wireframes/` — Wireframes (split)
12. `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md` + `ux-flows/` — UX Flows (split)
13. `{{IDE_CONFIG_DIR}}specs/[project-name]/Design_Direction.md` §§4–5 — approved UI direction + VD annex (approval input)

---

- **All 7 upstream doc-sets (PRD, UC, EI, WF, FR, UX Flow, UI) must be approved first.** Roadmap is the final step.
- **UI-direction approval is a hard prerequisite.** Require `design_direction.status = "approved"`, non-null `design_direction.confirmed_at`, and approved `Design_Direction.md` §§4–5 before reading roadmap inputs.
- **Slug 1:1 alignment** across **4** doc-sets: `roadmap/0N-[slug].md` slug MUST match `wireframes/`, `functional-requirements/`, `ux-flows/` slug.
- **project-structure = directories and files only.** Never include code in roadmap deliverables.
- **Sub-spec rule**: any feature spec with >5 High-priority FRs OR >15 total FRs MUST be split into sub-specs by sub-feature, NOT by layer. Same rule applies per-domain at the roadmap level.
- **Phase constraints**: phase count follows `project-docs-contract` scaling — Small (1-2), Medium (2-4), Large (4+). **Maximum 3 specs per phase.**
- Each phase must state: entry criteria, deliverables, exit criteria (in `_phase-summary.md`).
- Dependencies must be explicit edges (Spec A depends on Spec B), in `_dependency-graph.md`. **No circular deps.**
- **Every feature spec must list its screens (WF-XXX).** No spec without screen mapping.
- **Every WF-XXX must map to exactly one feature spec.** No orphan screens.
- **Read EI + UI for risk detection.** Flag specs with:
  - High animation risk (EI motion language, UI motion spec)
  - Custom interaction risk (EI interaction gravity, WF composition)
  - Image processing risk (UI imagery + NFR)
  - Complex state risk (UX Flow state count)
  - Design-system implementation risk (UI Design tokens, custom components)
  - Accessibility complexity (A11y mapping in UI Design)
- **Traceability chain**: every FR/UC/EI/WF must appear in at least one file's `Covers` field.
- **Always create split format from the start** — master + N domain files + dependency graph + phase summary in one pass. Never produce a monolithic intermediate.
- Write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

---

# Create Implementation Roadmap Document Set

## When to Use

- All 5 upstream doc sets (UC, FR, WF, Flows) are approved in split format
- Need to plan implementation phases
- Need to map feature specs to files
- Need to identify dependencies and risk points

## Objective

Generate the **split Implementation Roadmap document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Project_Implementation_Roadmap.md              # Master index (≤200 dòng)
roadmap/
├── _roadmap-skeleton.md                        # Reference (copied from template)
├── _dependency-graph.md                        # App-wide dependency graph (generated)
├── _phase-summary.md                           # Consolidated phase view (generated)
├── 0N-[slug].md                                # Per-feature-group roadmap (slug 1:1 with upstream)
└── ...
```

Source of truth is the 5 upstream split doc sets. Roadmap assigns phases, defines feature specs, breaks each spec into files.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists (tech stack via `Overview.md`, project structure via §7)
- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` §5 Product Truth exists AND is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` (split) exists AND is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Design_Direction.md` §§1–5 exists AND is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` (split) exists AND is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md` (split) exists AND is approved
- `Design_Direction.md` §§4–5 approved (approval above)

If the UI-direction approval is incomplete, STOP and direct the user to record approval; do not create any Roadmap file.

---

## Workflow

### P1: Read Context (Selective per Domain)

**Selective-read rule**: for each per-domain roadmap file you generate, read only:
- The matching `PRD.md` §5 feature group, `functional-requirements/0N-[slug].md`, `wireframes/0N-[slug].md`, `ux-flows/0N-[slug].md`, `Feature_Screen.md` (`FS-XXX`), `Design_Direction.md` §§4–5 — upstream files for the same slug.

**Cache once**:
- `functional-requirements/_fr-uc-traceability.md` (FR traceability matrix)
- `wireframes/_common-components.md` (component catalog)
- `Design_Direction.md` §5 (the 12-section visual direction contract — VD reference)

### P2: Create Directory Structure

```bash
mkdir -p {{IDE_CONFIG_DIR}}specs/[project-name]/roadmap
```

### P3: Seed Cross-Cutting Files

```bash
# Copy reference skeleton (don't overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}doc-templates/roadmap/_roadmap-skeleton.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/roadmap/_roadmap-skeleton.md
```

The `_dependency-graph.md` and `_phase-summary.md` are **generated** based on the actual specs you produce. Don't copy the template — generate them per P6–P7.

### P3.5: Risk Detection from EI + UI

After reading upstream files, identify risk signals for each domain:

| Risk Type | Signal Source | Example |
|---|---|---|
| Animation risk | UI motion spec, EI motion language | Continuous gesture-driven motion, complex transitions |
| Custom interaction risk | EI Interaction Gravity, WF composition | Direct manipulation, spatial canvas, gesture-first |
| Image processing risk | UI imagery + NFR | Real-time filters, complex cropping, generated imagery |
| Complex state risk | UX Flow state count | Multi-domain journeys with >5 state transitions |
| Design-system implementation risk | UI Design tokens, custom components | Derive strategy (no preset), many custom components |
| Accessibility complexity | UI A11y mapping | Custom VoiceOver semantics, complex keyboard alternatives |

Add risk flags to per-domain spec list (P4).

### P4: Build Spec List with Sub-Spec Splitting

Map FR sections (per-domain) to specs. Apply these rules:

- **Each FR domain = one or more feature specs.** A domain with many UCs may produce multiple specs (e.g., `01-auth-account` → `auth-login` + `auth-signup` + `auth-password-reset`).
- **FR domain with >5 High-priority FRs MUST be split into sub-specs** — split by sub-feature (NOT by layer). Example: `01-auth-account` (>5 High FRs) → `auth-login` + `auth-signup` + `auth-password-reset` (each still a vertical slice with model/service/viewmodel/view).
- Sub-spec naming: `[FeatureGroup]-[SubFeature]` (e.g., `auth-login`, `auth-signup`).
- Always include shared infrastructure specs: `project-structure` (Spec-001), `shared-foundations` (Spec-002). Infra specs do NOT own screens.
- **Max 3 specs per phase.**
- Phase count follows `project-docs-contract` scaling: 1-2 (small), 2-4 (medium), 4+ (large).
- Each feature spec MUST list all WF-XXX screens it covers.
- Every WF-XXX must belong to exactly one feature spec. Orphan screens = Checklist failure.

### P5: Generate Per-Domain Roadmap Files

For each PRD feature group (in PRD order, mirroring upstream doc sets):

#### 5.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = roadmap/{counter:02d}-{slug}.md
# MUST match upstream: PRD §5 feature groups + functional-requirements/ + wireframes/ + ux-flows/
```

#### 5.2 Generate the file using the 7-section skeleton

Read `roadmap/_roadmap-skeleton.md` for canonical structure. Every per-domain roadmap file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Spec list (table) / Dependencies / Total files |
| **B. Feature Spec Registry** | Per spec: sub-spec? + phase + depends on + screens + FRs + UCs + flows + sub-spec decomposition |
| **C. File Breakdown per Spec** | Per spec: per-file path + functions + covers (FR/UC/WF) |
| **D. Screen → File Cross-Reference** | Per spec: WF → files implementing it |
| **E. Phase Assignment** | Per spec: phase + entry/exit criteria |
| **F. Cross-Domain Dependencies** | This domain depends on / blocks other domains |
| **G. Domain-Specific Risks + Mitigation** | Per-risk: likelihood + impact + mitigation + owner + affected specs |

#### 5.3 Slug alignment check

Before writing each per-domain file, verify:
- `PRD.md` §5 feature group exists for this `{NN}-{slug}`
- `functional-requirements/{NN}-{slug}.md` exists
- `wireframes/{NN}-{slug}.md` exists
- `ux-flows/{NN}-{slug}.md` exists
- `roadmap/{NN}-{slug}.md` target uses the same `{NN}-{slug}`

Mismatched slug fails the Checklist.

#### 5.4 Per-spec file breakdown rules

For every spec in §B, §C enumerates every file:

```
Spec-XXX/
├── Models/
│   └── [ModelName].swift
│       Classes/structs: [ModelName]
│       Functions: init, computed props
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
- A feature spec with multiple screens MUST have ≥1 View file per screen
- A FR/UC/WF with zero files assigned → flag as **GAP** in §G

#### 5.5 Sub-spec rule check (per-domain file)

After generating, count High-priority FRs covered. If >5 OR >15 total FRs OR >500 lines, split into sub-folder:

```
roadmap/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §F + §G + scope + index
├── 01-[sub-feature-1].md    # Spec-XXX for sub-feature 1
├── 02-[sub-feature-2].md    # Spec-YYY for sub-feature 2
└── ...
```

Applied per-domain instead of per-section.

### P5.5: Build _id-matrix.md

Crawl the node inventory from the 7 upstream doc-sets (PRD, UC, EI, WF, FR, UX Flow, UI) and write §1 + §2 of `roadmap/_id-matrix.md` from `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_id-matrix.md`:

- §1 Node inventory (`ID | Type | Name | Home | Status`): GF/UC from `PRD.md` §5, FR from `functional-requirements/`, WF from `wireframes/`, Flow from `ux-flows/`, EI from feature screens, Spec/Phase from the P4–P5 spec list above.
- §2 Edge table (`From | Rel | To | Evidence`): use ONLY the closed relationship vocabulary in `project-docs-contract` §ID Linkage Matrix — `groups`, `derives`, `inspires`, `serves`, `realizes`, `traces`, `covers`, `visits`, `depends-on`, `lands-in`, `constrained-by` (`blocks` is derived, never stored). Banned: WF→FR direct edges, PRD minting WF-XXX, any stage but 3 minting EI-/VD-XXX. Canonical detailed-flow ID is `Flow-XXX` (TF-/SF-XXX are deprecated aliases).
- §3 Coverage snapshot is filled by the validator run in ## Validation, not by hand.

### P6: Generate _dependency-graph.md

After all per-domain files exist, aggregate cross-domain dependencies:
Read `roadmap/_id-matrix.md` first — its §2 edge table is the authoritative edge source; aggregate §F edges without inventing or dropping matrix edges.

1. Scan each per-domain `§F Cross-Domain Dependencies`
2. Build app-wide spec catalog with edges
3. Render dependency graph (visual)
4. Verify no cycles, no orphan specs

Output:
- Phase structure table (per `_phase-summary.md` format)
- Spec catalog (Spec ID, Name, Domain, Phase, Depends on, Blocks, Status)
- Visual dependency graph (ASCII art or markdown diagram)
- Cross-domain edges aggregated

### P7: Generate _phase-summary.md

After dependency graph is done, build phase summary:
Read `roadmap/_id-matrix.md` first — phase assignments must match its `lands-in` edges.

For each phase:
- Theme
- Entry criteria
- Deliverables (max 3 specs per phase)
- Exit criteria (checklist)

### P8: Rewrite Project_Implementation_Roadmap.md as Master Index

Overwrite with the template content, filling:
- §1 Project Meta (counts from per-domain files + cross-cutting)
- §2 Phase Timeline Overview (compact from `_phase-summary.md`)
- §3 Domain Map (auto-fill from `roadmap/0N-*.md` filenames, paired with upstream doc sets)
- §4 Dependency Graph Summary (compact from `_dependency-graph.md`)
- §5 Traceability Matrix Summary (compact from per-domain §D)
- §6 GAP Analysis Summary (consolidated from per-domain §G)
- §7 Next Spec Recommendation

Do NOT copy detailed spec content here — it lives in per-domain files.

### P9: Checklist and Confirmation

1. **Run Checklist sections** at end of:
   - `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` (master index)
   - `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_roadmap-skeleton.md` (per-domain file)
   - `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_dependency-graph.md` (app-wide graph)
   - `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_phase-summary.md` (consolidated phase view)
   Self-verify every item before declaring complete.
2. Fix any items that fail the check
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

**Common failures and fixes**:
- **Cycle detected**: Reorder phases or split Spec-XXX into 2 specs.
- **>3 specs/phase**: Move some specs to next phase or split.
- **Sub-spec depth > 2**: Refactor domain boundaries (per `project-docs-contract` depth limit rule).

---

## Sub-Spec Splitting (per-domain)

When a domain's feature spec count grows beyond threshold, split into sub-specs.

**Triggers**: see `project-docs-contract` §Sub-Spec Splitting (single source of truth; this skill already prereqs contract — no local copy).

**Structure when triggered** (per-domain sub-folder):

```
roadmap/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §F + §G + scope + index
├── 01-[sub-feature-1].md    # Spec-XXX for sub-feature 1
├── 02-[sub-feature-2].md    # Spec-YYY for sub-feature 2
└── ...
```

- Sub-spec naming: `[FeatureGroup]-[SubFeature]` (e.g., `auth-login`, `auth-signup`).
- Always keep the parent domain's slug as the prefix for 1:1 alignment across doc sets.
- Sub-spec IDs (Spec-XXX) must NOT renumber. `Spec-012` stays `Spec-012` regardless of file.

Applied per-domain, NOT per-section.

---

## Phase Constraints

| Project Size | Phases | Max Specs/Phase |
|--------------|--------|------------------|
| Small | 1-2 | 3 |
| Medium | 2-4 | 3 |
| Large | 4+ | 3 |

**Infra specs first** (project-structure, shared-foundations) in Phase-1.

---

## Dependency Rules

1. Infrastructure before features — `shared/` + core modules exist before feature code
2. Module before screen — data layer before UI layer for any given feature
3. Auth before gated features — auth spec in Phase-2 before any Phase-3+ feature that requires login
4. No circular deps — all edges point from later to earlier
5. Explicit edges — every Spec A → Spec B dependency is declared in `_dependency-graph.md`

---

## Roadmap Standards

- **project-structure = directories and files only.** Never include code.
- Sub-spec splitting: split by sub-feature, NOT by layer. Example: `auth-login`, `auth-signup`, `auth-password-reset` — each is a vertical slice.
- Max 3 specs per phase.
- Each phase must state entry criteria, deliverables, exit criteria.
- Dependencies are explicit edges, not implicit.
- Every feature spec lists its screens (WF-XXX).
- Every WF-XXX maps to exactly one feature spec.

---

## Validation

Validation is performed by the `## Checklist` section at end of these templates:
- `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` (master index)
- `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_roadmap-skeleton.md` (per-domain file)
- `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_dependency-graph.md` (app-wide graph)
- `{{IDE_CONFIG_DIR}}doc-templates/roadmap/_phase-summary.md` (consolidated phase view)

Read and self-verify every item in all four before declaring the document set complete.
Run `python {{IDE_CONFIG_DIR}}scripts/validate_roadmap.py <spec-dir>` after the checklist self-verify. Non-zero exit = hold: fix each `FAIL <file>:<line> <rule>` item, re-run until exit 0, and append the run to `state.validator_runs`.

---

## Error Handling

- **Missing upstream doc set (split format)**: stop. Direct user to complete that step first.
- **Slug mismatch between any upstream doc set and roadmap**: STOP. Align slugs 1:1.
- **Circular dependency**: re-arrange phases or split specs.
- **>3 specs in one phase**: split into multiple phases or apply sub-spec rule.
- **Orphan WF-XXX**: assign to existing spec or create new spec.
- **Orphan FR / UC**: add to existing spec or flag as GAP.
- **Checklist incomplete**: revise, re-run checklist.
- **Tempted to write a single monolithic roadmap**: STOP. Always write split format from the start.

---

## Exceptions

### Exception 1: Project-structure needs code example

Sometimes project-structure needs example code to clarify setup (e.g., `Package.swift` template, `project.yml` snippet). This is the ONLY spec that may contain code — and only as **template scaffolding**, not implementation.

Cite `[project-structure §X]` for the template file path; never include logic code.

### Exception 2: Sub-spec triggered by FR not by FR domain

Sometimes one FR domain has 5 High FRs but the sub-spec rule triggers because of FRs from another domain (cross-domain FRs). Apply sub-spec rule based on:
- All FRs covered by this domain's specs (per §B)

NOT based on total FRs in the upstream FR domain file. Cross-domain FRs may stay in upstream without triggering sub-spec in roadmap.

### Exception 3: Sub-spec naming with FeatureGroup prefix

When sub-specs are created, naming is `[FeatureGroup]-[SubFeature]` to preserve slug alignment with upstream:

```
roadmap/01-auth-account/01-auth-login.md      # OK
roadmap/01-auth-account/login.md             # NOT OK (breaks slug alignment)
roadmap/01-auth-account/login-feature.md     # NOT OK (no FeatureGroup prefix)
```

### Exception 4: Phase assignment by NFR or technical constraint

Sometimes a feature needs to land in a different phase than business priority suggests (e.g., security-critical features early, performance-critical features later when infra supports them). Document in per-domain `§E Phase Assignment` with explicit rationale.

---

## Output Contract

- File set: `Project_Implementation_Roadmap.md` (master, ≤200 lines) + `roadmap/_roadmap-skeleton.md` + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md` + `roadmap/0N-*.md` (per-domain, slug-aligned)
- **Always create split format from the start** — never write monolithic intermediate
- **1:1 slug alignment** with all 4 upstream doc sets
- Master index: no detailed spec content, only meta + phase overview + domain map
- Per-domain files: 7 sections A→G, all populated, every file cites Covers
- IDs: Spec-XXX, Phase-N, FeatureGroup-[SubFeature] — sequential, globally unique, never renumbered
- Every FR/UC/WF in at least 1 file's Covers
- Every WF-XXX maps to exactly 1 feature spec
- No circular deps
- Max 3 specs per phase
- Sub-spec rule applied where triggered
- project-structure = directories + files only (template scaffolding allowed; no logic code)
- `_id-matrix.md` present with Node inventory + Edge table + Coverage snapshot sections, validator exit 0
