---
name: project-docs-contract
description: Full workflow contract for project documentation. Enforces document sequence (PRD through UX Flows plus Roadmap), ID schemes, cross-reference rules, boundary ownership, scaling guidance, Quality Check cascading, and resume protocol. Use this skill when orchestrating or validating the project docs pipeline.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Project Docs Flow Contract

## Purpose

Govern the full project documentation pipeline. Every doc has a defined place, ownership boundary, and traceability chain. No duplication, no gaps, no orphan requirements.

---

## Document Sequence

Documents must be produced in this order. Each step depends on its predecessor.

```
Step 1:  PRD.md                                  (market, problem, competitors, goals)
Step 2:  Project_Overview.md                     (architecture, tech stack, roadmap summary)
Step 3:  Use_Cases.md                            (master index ≤200 dòng)
        + use-cases/0N-[slug].md                (one per PRD feature group)
        + use-cases/_actions-catalog.md         (canonical reactions)
        + use-cases/_screen-uc-coverage.md      (UC↔Screen matrices)
Step 4:  Functional_Requirements.md              (master index ≤200 dòng)
        + functional-requirements/0N-[slug].md  (slug 1:1 với use-cases/)
        + functional-requirements/_nfr-catalog.md
        + functional-requirements/_fr-uc-traceability.md
Step 5:  Wireframes.md                           (master index ≤200 dòng)
        + wireframes/0N-[slug].md               (slug 1:1 với use-cases/ + functional-requirements/)
        + wireframes/_wireframes-skeleton.md
        + wireframes/_common-components.md
        + wireframes/_app-wide-patterns.md
Step 6:  UX_Flows.md                             (master index ≤200 dòng)
        + ux-flows/0N-[slug].md                 (slug 1:1 với wireframes/)
        + ux-flows/_ux-flows-skeleton.md
        + ux-flows/_cross-cutting-flows.md
        + ux-flows/_app-wide-patterns.md
Step 7:  Project_Implementation_Roadmap.md       (master index ≤200 dòng)
        + roadmap/0N-[slug].md                  (slug 1:1 với ux-flows/)
        + roadmap/_roadmap-skeleton.md
        + roadmap/_dependency-graph.md
        + roadmap/_phase-summary.md
```

Rules:

- PRD-first always. Skip PRD only with explicit user confirmation.
- Never skip a downstream step when the full workflow is requested.
- Roadmap depends on all prior docs being complete and reviewed.
- **Slug 1:1 alignment**: from Step 3 onward, all per-domain files across `use-cases/`, `functional-requirements/`, `wireframes/`, `ux-flows/`, `roadmap/` share the same `{NN}-{slug}.md` filename. Index `{NN}` matches PRD feature-group order.

---

## ID Schemes

Every artifact gets a stable, typed ID. Format: `TYPE-NNN` with optional sub-IDs using `.Y` notation.

| Prefix | Artifact | Example |
|--------|----------|---------|
| UC- | Use Case | UC-003 |
| FR- | Functional Requirement | FR-012 |
| WF- | Wireframe Screen | WF-007 |
| NFR- | Non-Functional Requirement | NFR-002 |
| AC- | Acceptance Criterion | AC-003.1 |
| AF- | Alternative Flow | AF-001.1 |
| TF- | Task Flow | TF-003 |
| SF- | Sub-Flow | SF-002.1 |
| BR- | Business Rule | BR-004.1 |
| ERR- | Error Scenario | ERR-005.2 |
| VR- | Validation Rule | VR-003.1 |

Rules:

- IDs are sequential within each prefix (UC-001, UC-002, not UC-100).
- Once assigned, IDs never change. New items get new IDs, they do not renumber existing ones.
- Sub-IDs (`.Y`) extend a parent. `AC-003.1` is the first criterion of `UC-003`. (AC extends UC, not FR — UC skill assigns AC IDs at UC creation time; FR carries them forward verbatim.)
- Cross-references always use the full ID, never plain text descriptions.

---

## Cross-Reference Rules

Documents must link forward and backward to maintain traceability.

| Source | Must Reference | Example |
|--------|---------------|---------|
| UC- entries | WF- screens | `UC-003` involves `WF-005, WF-008` |
| UC- entries | Primary WF- screen | `UC-003` primary screen `WF-005` |
| Screen-Context | UC- references, user intent, primary action | Home screen serves `UC-001, UC-002` |
| Task Flows | UC- + WF- per step | Step 1: `WF-005`, `UC-003` |
| FR- entries | UC- parent | `FR-012` → `UC-003` |
| WF- screens | UC- requirements | `WF-007` covers `UC-001, UC-002` |
| WF- screens | FR- requirements | `WF-007` covers `FR-012, FR-013` |
| UX_Flows | WF- screens | Flow: `WF-003 → WF-007` |
| AC- criteria | UC- parent | `AC-003.1` validates `UC-003` |
| Roadmap phases | FR- batch groups | Phase 1: `FR-001`-`FR-008` |
| NFR- entries | Affected FR- list | `NFR-002` constrains `FR-012, FR-015` |
| BR- entries | Applicable UC- list | `BR-004.1` governs `UC-003` |
| ERR- entries | Triggering FR-/UC- | `ERR-005.2` from `UC-003` alt |

Rules:

- Every UC must trace to at least one WF screen (§3 UC → Screen Mapping).
- Every WF screen must trace to at least one UC (§3 Screen → UC Coverage).
- Every FR must trace to at least one UC.
- Every WF must trace to at least one FR or UC.
- Every UX Flow must reference the WF screens it traverses.
- Every Task Flow step must reference both a WF-XXX and a UC-XXX.
- Every Screen-Context entry must have a user intent and primary action.
- Orphan IDs (no incoming or outgoing references) fail the Quality Check.

---

## Boundary Contract

Each document owns a domain. Downstream docs refine, never duplicate.

In split format, each row below applies per-domain file where applicable:

| Document | Owns | Does Not Own |
|----------|------|--------------|
| PRD | Market analysis, competitor depth, business goals, success metrics | Architecture decisions, implementation details |
| Overview | Architecture, tech stack, roadmap summary, team structure | Market analysis (reference PRD), detailed UC flows |
| Use Cases (master + per-domain) | Actor interactions, primary/alt flows, pre/post conditions, **UC → Screen mapping, screen-context use cases (user intent, primary/secondary actions), task flows across screens** | Feature specifications (FR territory), screen layouts |
| FR (master + per-domain) | Feature specs, acceptance criteria, business rules, constraints, NFR mapping | Screen layouts, navigation flows |
| Wireframes (master + per-domain) | Screen layouts, component placement, visual hierarchy, **common component catalog** (cross-cutting), **app-wide patterns** (a11y/responsive/dark mode — cross-cutting) | Use case flows (reference UC), requirement text |
| UX Flows (master + per-domain) | Navigation paths, state transitions, error handling paths, **multi-domain journeys** (cross-cutting), **app-wide patterns** (error/loading/offline — cross-cutting) | Screen content details (reference WF) |
| Roadmap (master + per-domain) | Phase grouping, milestone deadlines, priority ordering, **dependency graph** (cross-cutting), **phase summary** (cross-cutting) | New requirements, new analysis |

Cross-cutting files are read-only references shared by all per-domain files. They document app-wide concerns that don't fit a single domain (typography, common components, error patterns, dependency graph).

When a document needs content from another domain, reference the owning document's file path + ID rather than restating the content.

Example reference (cross-doc):
- `use-cases/01-auth-account.md §B UC-007` (UC source)
- `functional-requirements/01-auth-account.md §B FR-012` (FR satisfying that UC)
- `wireframes/01-auth-account.md §B WF-005` (screen for that FR)
- `ux-flows/01-auth-account.md §B Flow-Login` (flow using that screen)
- `roadmap/01-auth-account.md §B Spec-Auth-Login` (spec implementing that flow)

---

## Scaling Guidance

Scale document depth to project size. Over-documenting small projects wastes time. Under-documenting large ones creates risk.

### Small (fewer than 5 features)

- Use Cases: 10-18 | FRs: 12-25 | Screens: ≥12 (incl. modals/overlays) | Per-Screen Nav Flows: 3-5 | Phases: 1-2

### Medium (5-10 features)

- Use Cases: 20-35 | FRs: 50-100 | Screens: ≥25 (incl. modals/overlays) | Per-Screen Nav Flows: 6-10 | Phases: 2-4

### Large (10+ features)

- Use Cases: 35+ | FRs: 100+ | Screens: ≥40 (incl. modals/overlays) | Per-Screen Nav Flows: 10+ | Phases: 4+

Adjust by domain complexity, not just feature count. A 3-feature fintech app needs more rigor than a 10-feature TODO list.

> **Flows metric scope:** The "Per-Screen Nav Flows" count above is the **target** for detailed screen-to-screen navigation flows (per-template §3). The `project-docs-flows` skill additionally defines a "High-Level Journeys" count (2-3 / 3-5 / 5+ for Small/Medium/Large) — these are separate metrics, not duplicates.

> **Scope note:** These counts are **targets** for production-quality specs. Each value is typically 2-3× the minimum viable floor defined in the corresponding per-doc skill (e.g., FR count floors in `project-docs-fr`). When a project is on a tight schedule, treat the per-doc skill counts as the working target and document the rationale for deviating from the contract targets.

---

## Quality Check Cascading

Each document must pass its Quality Check (the `## Quality Check` section at end of its template) before the next document starts. Checks cascade: a failure at step N blocks all steps after N.

Gate format for each document:

```
GATE: [DocumentName]
STATUS: Pass | Fail
CHECKS:
  - [x] IDs present and sequential
  - [x] Cross-references valid
  - [x] No orphan IDs
  - [x] Boundary rules respected
  - [x] No unresolved placeholders
  - [ ] [document-specific checks]

REQUIRED_FIXES (if Fail):
  - Fix 1: description
```

Rules:

- A failed Quality Check means revisions, not progression.
- User must explicitly approve each Quality Check before proceeding.
- If a downstream doc reveals an upstream gap, fix the upstream doc first, then regenerate downstream.
- Checks are defined in the `## Quality Check` section at end of each template file. Do not duplicate them here.

---

## Resume Protocol

When resuming a partially completed pipeline:

1. Scan `{{IDE_CONFIG_DIR}}specs/[project-name]/` for existing files.
2. For each existing file, re-run the `## Quality Check` section at end of its template.
3. If a file passes validation, skip its creation step.
4. If a file fails validation, flag it for revision and re-enter that step.
5. Never overwrite a passing file without user confirmation.
6. Continue from the first incomplete step.

---

## Template References

Each document uses a template from the `doc-templates/` directory.

```
{{IDE_CONFIG_DIR}}doc-templates/
  PRD.md
  Project_Overview.md
  Use_Cases.md                                    # master index
  use-cases/                                      # per-domain UC files
    _actions-catalog.md
    _domain-skeleton.md
    _screen-uc-coverage.md
    0N-[slug].md
  Functional_Requirements.md                      # master index
  functional-requirements/                        # per-domain FR files
    _nfr-catalog.md
    _fr-skeleton.md
    _fr-uc-traceability.md
    0N-[slug].md
  Wireframes.md                                   # master index
  wireframes/                                     # per-domain wireframe files
    _wireframes-skeleton.md
    _common-components.md
    _app-wide-patterns.md
    0N-[slug].md
  UX_Flows.md                                     # master index
  ux-flows/                                       # per-domain flow files
    _ux-flows-skeleton.md
    _cross-cutting-flows.md
    _app-wide-patterns.md
    0N-[slug].md
  Project_Implementation_Roadmap.md               # master index
  roadmap/                                        # per-domain roadmap files
    _roadmap-skeleton.md
    _dependency-graph.md
    _phase-summary.md
    0N-[slug].md
```

Templates define section structure and ID placeholders. Per-doc creation instructions live in their respective skills, not here.

---

## Sub-Spec Splitting (per-domain rule)

When a single domain's content grows beyond the threshold, split it into a sub-spec folder.

**Triggers** (apply uniformly across all 5 doc sets):

- Per-domain file would have **>5 High-priority FRs**, OR
- Per-domain file would have **>15 total FRs**, OR
- Per-domain file length would exceed ~500 lines

**Structure when triggered:**

```
[doc-set]/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §G + scope + index
├── 01-[sub-feature-1].md    # FR-XXX to FR-YYY / Screen-1 to Screen-N / Spec-1 to Spec-N
├── 02-[sub-feature-2].md    # ...
└── ...
```

Rules:

- The flat `0N-[slug].md` is replaced by the folder.
- IDs stay globally unique across all sub-specs.
- Cross-cutting matrices (`_screen-uc-coverage.md`, `_fr-uc-traceability.md`, `_phase-summary.md`, `_dependency-graph.md`) are updated to reflect the new structure.
- Sub-spec naming: `[FeatureGroup]-[SubFeature]` (e.g., `auth-login`, `auth-signup`).
- Always keep the parent domain's slug as the prefix to preserve 1:1 alignment across doc sets.
- Sub-spec IDs must NOT renumber. `FR-012` stays `FR-012` regardless of file.

### Sub-Spec Depth Limit

To prevent excessive folder fragmentation, depth is bounded:

- **Level 0** (root level): `0N-[slug].md` — flat per-domain file (default)
- **Level 1** (allowed): `0N-[slug]/00-index.md` + `0M-[sub].md` — sub-spec folder for a domain
- **Level 2** (allowed with explicit justification): `0N-[slug]/0M-[sub]/00-index.md` + `0P-[leaf].md`
- **Level 3+**: **forbidden**. If a leaf still exceeds thresholds, refactor domain boundaries upstream or merge back to parent.

**Path depth convention** (counts directory levels, not file):

```
[doc-set]/                                       ← depth 0
[doc-set]/0N-[slug]/                             ← depth 1
[doc-set]/0N-[slug]/0M-[sub]/                   ← depth 2 (allowed with justification)
[doc-set]/0N-[slug]/0M-[sub]/0P-[leaf]/         ← depth 3 (forbidden)
```

The Quality Check section at end of each per-domain skeleton template enforces the sub-spec-depth limit --project <dir>`) enforces this limit across all 5 doc sets. Exceeding depth 2 fails the gate with a fix suggestion: "Refactor domain boundaries or merge sub-spec back into parent."

**Justification for Level 2**: in `0N-[slug]/00-index.md`, document why Level 2 is needed (e.g., "Sub-feature has its own FR domain boundaries"). The validator warns (Major, not Critical) for Level 2 without justification.

---

## Non-Negotiable Rules

1. **File safety**: Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`. Never outside.
2. **ID stability**: Once assigned, IDs stay. No renumbering, no recycling.
3. **No placeholders**: `TBD`, `TODO`, and blank sections fail the Quality Check.
4. **Traceability**: Every FR→UC, every WF→FR, every UX Flow→WF. No orphans.
5. **Boundary respect**: Own your domain. Reference across docs, do not duplicate.
6. **Approval gates**: User must approve each gate. No auto-advancing.
7. **Resume awareness**: Check existing files first. Never overwrite without confirmation.
8. **Completion summary**: After pipeline, list every file, ID count, and Quality Check result.
9. **Split format always**: From Step 3 onward, every doc set is master index + per-domain folder. Never produce a monolithic intermediate.
10. **Slug 1:1 alignment**: Per-domain files across `use-cases/`, `functional-requirements/`, `wireframes/`, `ux-flows/`, `roadmap/` share the same `{NN}-{slug}.md` filename. Mismatched slug fails the gate.