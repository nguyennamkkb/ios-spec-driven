---
name: project-docs-roadmap
description: Generate the split Implementation Roadmap document set (master index + per-domain files + dependency graph + phase summary). Reads every upstream doc set (PRD, Overview, Design Direction, screenFeature, function, wireframes, flows) to detect animation / custom interaction / image processing / complex state / design-system / accessibility risks. Phase planning + feature specs + dependencies. Final step before the `ios-swiftui-architect` skill. Use when planning implementation phases, feature specs, and dependencies after all upstream doc sets are approved.
---

# Create Implementation Roadmap Document Set

## When to Use

- Every upstream doc set (PRD + Overview, Design Direction, Feature Screen, Wireframes, Functional Requirements, UX Flows) is approved in split format
- Need to plan implementation phases
- Need to map feature specs to files
- Need to identify dependencies and risk points

## Objective

Generate the **split Implementation Roadmap document set** at `specs/[project-name]/`:

```
Project_Implementation_Roadmap.md              # Master index (≤200 dòng)
roadmap/
├── _roadmap-skeleton.md                        # Reference (copied from template)
├── _dependency-graph.md                        # App-wide dependency graph (generated)
├── _phase-summary.md                           # Consolidated phase view (generated)
├── 0N-[slug].md                                # Per-feature-group roadmap (slug 1:1 with upstream)
└── ...
```

Source of truth is every upstream split doc set (PRD + Overview, Design Direction, Feature Screen, Wireframes, Functional Requirements, UX Flows). Roadmap assigns phases, defines feature specs, breaks each spec into files.

## Prerequisites

- `specs/[project-name]/PRD.md` exists (tech stack via `Overview.md`, project structure via §7)
- `specs/[project-name]/PRD.md` §5 Product Truth exists AND is approved
- `specs/[project-name]/Functional_Requirements.md` (split) exists AND is approved
- `specs/[project-name]/Design_Direction.md` §§1–5 exists AND is approved (incl. §§4–5 UI direction + VD annex)
- `specs/[project-name]/Wireframes.md` (split) exists AND is approved
- `specs/[project-name]/UX_Flows.md` (split) exists AND is approved
- Templates: `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/Project_Implementation_Roadmap.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_roadmap-skeleton.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_dependency-graph.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_phase-summary.md`
- Shared lifecycle + contract (slug alignment, sub-spec, scaling, ID linkage): see `project-docs-lifecycle`, `project-docs-contract`

If the UI-direction approval is incomplete (`design_direction.status = "approved"`, non-null `design_direction.confirmed_at`, approved §§4–5), STOP and direct the user to record approval; do not create any Roadmap file.

## Non-Negotiable Rules

- **Every upstream doc set (PRD + Overview, Design Direction, Feature Screen, Wireframes, Functional Requirements, UX Flows) must be approved first.** Roadmap is the final stage.
- **UI-direction approval is a hard prerequisite.** Require `design_direction.status = "approved"`, non-null `design_direction.confirmed_at`, and approved `Design_Direction.md` §§4–5 before reading roadmap inputs.
- **Slug 1:1 alignment** across **4** doc-sets: `roadmap/0N-[slug].md` slug MUST match `wireframes/`, `functional-requirements/`, `ux-flows/` slug.
- **project-structure = directories and files only.** Never include code in roadmap deliverables (only template-scaffolding snippets, e.g. `Package.swift`, cited as `[project-structure §X]`).
- **Sub-spec rule**: any feature spec with >5 High-priority FRs OR >15 total FRs MUST be split into sub-specs by sub-feature, NOT by layer (see `project-docs-contract` §Sub-Spec Splitting). Same rule applies per-domain at the roadmap level.
- **Phase constraints**: phase count follows `project-docs-contract` scaling — Small (1-2), Medium (2-4), Large (4+). **Maximum 3 specs per phase.**
- Each phase must state: entry criteria, deliverables, exit criteria (in `_phase-summary.md`).
- Dependencies must be explicit edges (Spec A depends on Spec B), in `_dependency-graph.md`. **No circular deps.**
- **Every feature spec must list its screens (WF-XXX).** No spec without screen mapping.
- **Every WF-XXX must map to exactly one feature spec.** No orphan screens.
- **Read EI + UI for risk detection.** Flag specs with animation / custom interaction / image processing / complex state / design-system implementation / accessibility complexity risks (risk table at P3.5).
- **Traceability chain**: every FR/UC/EI/WF must appear in at least one file's `Covers` field.
- **Always create split format from the start** — master + N domain files + dependency graph + phase summary in one pass. Never produce a monolithic intermediate.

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
mkdir -p specs/[project-name]/roadmap
```

### P3: Seed Cross-Cutting Files

```bash
# Copy reference skeleton (don't overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_roadmap-skeleton.md \
      specs/[project-name]/roadmap/_roadmap-skeleton.md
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
- Sub-spec naming: `[FeatureGroup]-[SubFeature]` (e.g., `auth-login`, `auth-signup`). Sub-spec IDs (Spec-XXX) must NOT renumber. Always keep the parent domain's slug as the prefix for 1:1 alignment across doc sets.
- Always include shared infrastructure specs: `project-structure` (Spec-001), `shared-foundations` (Spec-002). Infra specs do NOT own screens. **Infra specs first** (project-structure, shared-foundations) in Phase-1.
- **Max 3 specs per phase.**
- Phase count follows `project-docs-contract` scaling: 1-2 (small), 2-4 (medium), 4+ (large).
- Each feature spec MUST list all WF-XXX screens it covers.
- Every WF-XXX must belong to exactly one feature spec. Orphan screens = Checklist failure.
- Dependency order: infrastructure before features; module before screen; auth before gated features; all edges point from later to earlier.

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
| **E. Phase Assignment** | Per spec: phase + entry/exit criteria (a feature landing off-priority for NFR/technical reasons documents explicit rationale here) |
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

Sub-spec files keep the `[FeatureGroup]-[SubFeature]` prefix (`roadmap/01-auth-account/01-auth-login.md`, never bare `login.md`). Applied per-domain instead of per-section.

### P5.5: Build _id-matrix.md

Crawl the node inventory from the upstream doc sets (PRD + Overview, Design Direction, Feature Screen, Wireframes, Functional Requirements, UX Flows) and write §1 + §2 of `roadmap/_id-matrix.md` from `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_id-matrix.md`:

- §1 Node inventory (`ID | Type | Name | Home | Status`): GF/UC from `PRD.md` §5, FR from `functional-requirements/`, WF from `wireframes/`, Flow from `ux-flows/`, EI from feature screens, Spec/Phase from the P4–P5 spec list above.
- §2 Edge table (`From | Rel | To | Evidence`): use ONLY the closed relationship vocabulary in `project-docs-contract` §ID Linkage Matrix — `groups`, `derives`, `inspires`, `serves`, `realizes`, `traces`, `covers`, `visits`, `depends-on`, `lands-in`, `constrained-by` (`blocks` is derived, never stored). Banned: WF→FR direct edges, FR--derives-->WF edges (FR must derive via UC, never from WF), PRD minting WF-XXX, any stage but 3 minting EI-/VD-XXX. Canonical detailed-flow ID is `Flow-XXX` (TF-/SF-XXX are deprecated aliases).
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
   - `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/Project_Implementation_Roadmap.md` (master index)
   - `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_roadmap-skeleton.md` (per-domain file)
   - `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_dependency-graph.md` (app-wide graph)
   - `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/_phase-summary.md` (consolidated phase view)
   Self-verify every item before declaring complete.
2. Run `python {{IDE_CONFIG_DIR}}scripts/validate_roadmap.py <spec-dir>` after the checklist self-verify. Non-zero exit = hold: fix each `FAIL <file>:<line> <rule>` item, re-run until exit 0, and append the run to `state.validator_runs` as `{"stage": 8, "script": "validate_roadmap.py", "at": <ISO8601>, "result": "pass|fail", "failures": [...], "engine": "<engine-id>", "run-id": "<unique-per-run>"}` (`engine` + `run-id` non-empty, REQUIRED — the gate fails `record-incomplete` without them). Bootstrap: the first run on a clean set still reports `gate-not-recorded` (expected) — append the pass entry ONLY when it is the sole remaining failure, re-run to exit 0 (full protocol: `project-docs-workflow` §State writes).
3. Fix any items that fail the check
4. Confirm per `project-docs-lifecycle` Phase 4 (delivery summary → Approve / Modify / Pause)

**Common failures and fixes**:
- **Cycle detected**: Reorder phases or split Spec-XXX into 2 specs.
- **>3 specs/phase**: Move some specs to next phase or split.
- **Sub-spec depth > 2**: Refactor domain boundaries (per `project-docs-contract` depth limit rule).

## State writes

- `state.validator_runs`: append the `validate_roadmap.py` run (exit 0 required; entry carries non-empty `engine` + `run-id`, else the gate fails `record-incomplete`).
- `design_direction.status` / `design_direction.confirmed_at`: read-only precondition (must be `"approved"` / non-null before P1).

## Checklist

Self-verify every item in all four template `## Checklist` sections (master index, per-domain skeleton, dependency graph, phase summary) before declaring complete. Gate wiring:

- `python {{IDE_CONFIG_DIR}}scripts/validate_roadmap.py <spec-dir>` — exit 0 required; fix each `FAIL <file>:<line> <rule>`, re-run, append to `state.validator_runs` (with `engine` + `run-id`). First clean run still reports `gate-not-recorded` — append the pass entry ONLY when it is the sole remaining failure, re-run to exit 0 (`project-docs-workflow` §State writes).
- `_id-matrix.md` present with Node inventory + Edge table + Coverage snapshot sections, validator exit 0

## Error Handling

- **Missing upstream doc set (split format)**: stop. Direct user to complete that step first.
- **Slug mismatch between any upstream doc set and roadmap**: STOP. Align slugs 1:1.
- **Circular dependency**: re-arrange phases or split specs.
- **>3 specs in one phase**: split into multiple phases or apply sub-spec rule.
- **Orphan WF-XXX**: assign to existing spec or create new spec.
- **Orphan FR / UC**: add to existing spec or flag as GAP.
- **Checklist incomplete**: revise, re-run checklist.
- **Tempted to write a single monolithic roadmap**: STOP. Always write split format from the start.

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
