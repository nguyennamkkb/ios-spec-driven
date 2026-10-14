---
name: project-docs-flows
description: Generate the split UX Flows document set (master index + per-domain files + cross-cutting journeys). Detailed Interaction Flow — covers loading/error/recovery/interruption/cancel/back/retry/permission/offline states. Each step references WF + FR + FS. Reads Wireframes + PRD + FR (all split format). Cross-domain journeys live in _cross-cutting-flows.md. Use when defining how screens connect into user journeys with state transitions and recovery paths.
---

# Create UX Flows Document Set

## When to Use

- Wireframes (split format) is approved
- Need to define how screens connect into user journeys
- Need to document state transitions and recovery paths

## Objective

Generate the **split UX Flows document set** at `specs/[project-name]/`:

```
UX_Flows.md                                # Master index (≤200 dòng)
ux-flows/
├── _ux-flows-skeleton.md                   # Reference (copied from template)
├── _cross-cutting-flows.md                 # Multi-domain journeys (generated, not just copied)
├── _app-wide-patterns.md                   # App-wide patterns (copied from template)
├── 0N-[slug].md                            # Per-feature-group flows (slug 1:1 with wireframes/)
└── ...
```

Source of truth is `wireframes/` (per-screen layouts) and `PRD.md` §5 (feature groups + GF flows + ACs).

## Prerequisites

- `specs/[project-name]/PRD.md` exists (incl. §5 Product Truth + §7.2.1 architecture decisions)
- `specs/[project-name]/Functional_Requirements.md` (split format) exists AND is approved
- `specs/[project-name]/Wireframes.md` (split format) exists AND is approved
- `specs/[project-name]/Feature_Screen.md` (`FS-XXX`) exists AND is approved (§6 states + §7 error mapping drive TF/SF error cover)
- `specs/[project-name]/Design_Direction.md` §§1–3 exists (state attention shifts)
- Templates: `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/UX_Flows.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_ux-flows-skeleton.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_cross-cutting-flows.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_app-wide-patterns.md`, `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/_actions-catalog.md`
- `ios-ui-ux` skill loaded for the 12 enhancement pattern specs
- `mobile-ux-fundamentals` — UX patterns (§7) and state lifecycle idle/loading/empty/error/offline for flow paths (success / error / recovery), plus presentation surfaces for interruption / cancel / back
- Shared lifecycle + contract (slug alignment, sub-spec): see `project-docs-lifecycle`, `project-docs-contract`

## Non-Negotiable Rules

- **Wireframes (split) must be approved first.** Flows read Wireframes §D per-screen.
- **Functional Requirements also approved first.** Flows reference EI (state attention shifts) + FR (error/recovery behavior) per step.
- **Every WF-XXX from `wireframes/` MUST appear in ≥1 flow.** No orphaned screens.
- **Every critical user goal MUST have success path AND recovery path.** No dead ends.
- **Detailed Interaction Flow covers:** loading, success, error, recovery, interruption, cancel, back, retry, permission, offline. Each is a state transition path with explicit WF-XXX + UC-XXX + FS-XXX + FR-XXX references.
- **State attention shifts respected.** If EI marks error state as focal, flow must NOT skip over error handling. If EI marks peripheral as suppressed, flow does not promote peripheral to focal.
- **All Mermaid diagrams MUST use the same syntax and color coding** (green/red/blue/yellow, see `_app-wide-patterns.md §15`).
- **Multi-domain journeys live in `_cross-cutting-flows.md`** — NOT duplicated in per-domain files. Per-domain `§D/§E` cross-reference by Journey ID.
- **App-wide patterns cited from `_app-wide-patterns.md`** — NOT reproduced in per-domain files.
- **MUST NOT include placeholder flows.** Every flow has real screens, real transitions, real outcomes.
- **Slug 1:1 alignment**: `ux-flows/0N-[slug].md` slug MUST match `wireframes/0N-[slug].md`, `functional-requirements/0N-[slug].md` slug.
- **Always create split format from the start** — master + N domain files + cross-cutting journeys + app-wide patterns in one pass. Never produce monolithic intermediate.
- **Per-domain sub-spec rule**: if a per-domain file has >5 High-priority flows OR >15 total flows OR >500 lines, split into `ux-flows/0N-[slug]/` sub-folder (see `project-docs-contract` §Sub-Spec Splitting).

## Workflow

### P1: Read Context (Selective per Domain)

**Selective-read rule**: for each per-domain flow file you generate, read only:
- The matching `wireframes/0N-[slug].md §A, §C (Selected Composition + WF Allocation), §D (Per-Screen)` (screens in this domain)
- The matching `PRD.md` §5 feature group (GF flows + ACs → these drive flow paths)
- **The matching `Design_Direction.md` §§1–3 (direction + First Glance/Counter Hypothesis)** (state attention shifts)
- The matching `functional-requirements/0N-[slug].md §B, §B ter, §D (Error Scenarios Index)` (FR error/recovery behavior)
- The matching `Feature_Screen.md` (`FS-XXX` screens in this domain) §6 states + §7 error mapping (TF/SF error cover MUST cite the FS mapping)

**Cache once**:
- `ux-flows/_app-wide-patterns.md` (error/loading/offline/a11y)
- `ux-flows/_cross-cutting-flows.md` (multi-domain journeys)
- `use-cases/_actions-catalog.md` (project copy, seeded by FR P2) — reaction vocabulary

### P2: Create Directory Structure

```bash
mkdir -p specs/[project-name]/ux-flows
```

### P3: Seed Cross-Cutting Files

```bash
# Copy reference + app-wide patterns (don't overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_ux-flows-skeleton.md \
      specs/[project-name]/ux-flows/_ux-flows-skeleton.md

cp -n {{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_app-wide-patterns.md \
      specs/[project-name]/ux-flows/_app-wide-patterns.md
```

The `_cross-cutting-flows.md` is **generated** based on multi-domain journeys discovered across the 5 split doc sets. Don't copy the template — generate it. New app-wide pattern needed → extend the project's `_app-wide-patterns.md` with a new section first, then cite it (never inline the pattern in a per-domain file).

### P4: Generate Per-Domain Flow Files

For each PRD feature group (in PRD order, mirroring `wireframes/0N-*.md` order):

#### 4.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = ux-flows/{counter:02d}-{slug}.md
# MUST match wireframes/{counter:02d}-{slug}.md + functional-requirements/{counter:02d}-{slug}.md
```

#### 4.2 Generate the file using the 7-section skeleton

Read `ux-flows/_ux-flows-skeleton.md` for canonical structure. Every per-domain flow file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Screen inventory (cite split files) / Flow types / Entry-Exit |
| **B. Screen Navigation Flows** | Per-screen Mermaid diagrams (color-coded), success + alternative paths, cross-domain refs |
| **C. UX Enhancement Flows** | Per-screen enhancements (pull-to-refresh, skeleton, swipe, etc.) — cite `_app-wide-patterns.md §X.Y` |
| **D. Cross-Domain Flows IN** | List of journeys arriving at this domain from other domains, cite `_cross-cutting-flows.md §Journey-XXX` |
| **E. Cross-Domain Flows OUT** | List of journeys leaving this domain to other domains, cite `_cross-cutting-flows.md §Journey-XXX` |
| **F. Domain-Specific Error Paths** | Error states per screen (cite `_app-wide-patterns.md §1.X`) |
| **G. Domain-Specific Recovery Paths** | Recovery per screen (cite `_app-wide-patterns.md §1.X` + recovery pattern) |

#### 4.3 Slug alignment check

Before writing:
- `wireframes/{NN}-{slug}.md` exists
- `PRD.md` §5 feature group exists for this `{NN}-{slug}`
- `functional-requirements/{NN}-{slug}.md` exists
- `ux-flows/{NN}-{slug}.md` target uses the same `{NN}-{slug}`

Mismatched slug fails the Checklist.

#### 4.4 Per-screen flow minimum content

For each screen in §B, must include:
- Mermaid diagram with consistent color coding
- Success path (green)
- Alternative / error path (red)
- Cross-domain references (purple for handoffs)
- Reaction citations: `[Alert §1.1]` etc. from `use-cases/_actions-catalog.md` (project copy, seeded by FR P2)

For each UX Enhancement listed in `wireframes/0N-[slug].md §C`, create a flow section in `ux-flows/0N-[slug].md §C` (trigger → action → feedback → resolution). Reference `ios-ui-ux` skill for full pattern specification. **Do NOT reproduce all 12 pattern specs here.** Cite `_app-wide-patterns.md §X` by section.

#### 4.5 Sub-spec rule check

After generating, count flows per domain. If High > 5 OR Total > 15 OR >500 lines, split into sub-folder:

```
ux-flows/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §F + §G + scope
├── 01-[sub-feature-1].md    # flows for WF-XXX to WF-YYY
├── 02-[sub-feature-2].md    # ...
└── ...
```

### P5: Repeat for All Domains

For each `wireframes/0N-*.md`, produce a matching `ux-flows/0N-*.md`. Same order. Same slugs.

### P6: Generate Multi-Domain Journeys

After per-domain files exist, populate `_cross-cutting-flows.md`:

1. Scan all per-domain `§B` (Screen Navigation Flows) for flows that span 2+ domains
2. For each multi-domain journey, write a section in `_cross-cutting-flows.md`:
   - Journey ID (Journey-001, ...)
   - Spans domains
   - Touches screens
   - Trigger + success path + alternative paths
   - Mermaid diagram
   - Domain references (which `§D`/`§E` to update)
3. Update each affected per-domain file's `§D` and `§E` to reference the Journey ID
4. Do NOT duplicate Mermaid diagrams in per-domain files
5. Late-discovered journey: add it to `_cross-cutting-flows.md`, update affected `§D`/`§E` only — do NOT re-architect per-domain files unless critical.

### P6.5: Deduplication Check

After populating `_cross-cutting-flows.md`, verify dedup manually:
- Scan all `ux-flows/0N-*.md §B` for Mermaid diagrams referencing ≥2 domains (different slug prefixes).
- Verify each multi-domain journey appears ONLY in `_cross-cutting-flows.md`, NOT duplicated in per-domain files.
- Per-domain files should reference by Journey ID in §D/§E only.

**Hard fail if any duplication detected.**

### P7: Rewrite UX_Flows.md as Master Index

Overwrite with the template content, filling:
- §1 Project Meta (counts from per-domain files + cross-cutting)
- §2 High-Level Journeys Summary (compact view of `_cross-cutting-flows.md` entries)
- §3 Domain Map (auto-fill from `ux-flows/0N-*.md` filenames, paired with wireframes/ + functional-requirements/)
- §4 App-Wide Pattern Index (compact reference to `_app-wide-patterns.md`)

Do NOT copy detailed flow content here — it lives in domain files + cross-cutting file.

### P8: Checklist and Confirmation

1. **Run Checklist sections** at end of:
   - `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/UX_Flows.md` (master index)
   - `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_ux-flows-skeleton.md` (per-domain file)
   - `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/_cross-cutting-flows.md` (multi-domain journeys)
   Self-verify every item before declaring complete.
2. Fix any items that fail the check
3. Confirm per `project-docs-lifecycle` Phase 4 (delivery summary → Approve / Modify / Pause)

## State writes

- No validator gate at this stage — no `state.validator_runs` write. Upstream gates (wireframe, FR) must already be recorded before P1.

## Checklist

Self-verify every item in all three template `## Checklist` sections (master index, per-domain skeleton, cross-cutting journeys) before declaring complete. No machine gate at this stage — the Checklist is the gate.

## Mermaid Conventions

(Reference — also in `_app-wide-patterns.md §15` for canonical version.)

```mermaid
flowchart TD
    WF-XXX[Screen Name] -->|trigger| WF-YYY[Next Screen]
    WF-XXX -->|success| WF-XXX-S[Success State]
    WF-XXX -->|error| WF-XXX-E[Error State]
    style WF-XXX fill:#87CEEB    # blue = normal
    style WF-XXX-S fill:#90EE90  # green = success
    style WF-XXX-E fill:#FFB6C1  # red = error
```

**Color coding** (mandatory):
- **Green `#90EE90`**: success / happy path
- **Red `#FFB6C1`**: error / failure states
- **Blue `#87CEEB`**: normal navigation
- **Yellow `#FFE4B5`**: warning / confirmation
- **Purple `#DDA0DD`**: cross-domain handoff
- **Gray `#D3D3D3`**: disabled / inactive

Reference screens by their Wireframes IDs (`WF-XXX`). Flow IDs use format `Flow-XXX` per domain file (or `Journey-XXX` for cross-cutting). Steps reference the same WF-XXX IDs so Wireframes and Flows stay linked. Scale journeys per `project-docs-contract` Scaling Guidance (Small: 2-3 high-level journeys; Medium: 3-5; Large: 5+ grouped by user type).

## Error Handling

- **Missing Wireframes.md (split format)**: stop. Direct user to complete wireframes step first.
- **Orphaned WF-XXX**: add a flow covering the screen or flag for removal.
- **Critical goal with no recovery path**: add explicit recovery flow before approval.
- **Slug mismatch between wireframes/ and ux-flows/**: STOP. Align slugs 1:1 (fix at source — e.g. `01-auth-&-account` vs `01-auth-account` — never a local workaround).
- **Multi-domain journey duplicated in per-domain**: remove from per-domain, keep only in `_cross-cutting-flows.md`.
- **Checklist incomplete**: revise, re-run checklist.

## Output Contract

- File set: `UX_Flows.md` (master, ≤200 lines) + `ux-flows/_ux-flows-skeleton.md` + `ux-flows/_cross-cutting-flows.md` + `ux-flows/_app-wide-patterns.md` + `ux-flows/0N-*.md` (per-domain, slug-aligned)
- **Always create split format from the start** — never write monolithic intermediate
- **1:1 slug alignment** with `wireframes/`, `functional-requirements/`
- Master index: no detailed flow content, only meta + domain map + journey summary
- Per-domain files: 7 sections A→G, all populated, every reaction cited
- Mermaid color coding: green/red/blue/yellow consistent
- App-wide patterns cited from `_app-wide-patterns.md`, never duplicated in per-domain
