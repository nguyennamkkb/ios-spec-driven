---
name: mobile-ui-pencil-renderer
description: Resumable Pencil rendering and target-specific review for Project Docs Step 3 Concept Board, Low-Fi, and Functional Prototype handoffs plus Step 3 High-Fi (v2.3 six-step Concept-First pipeline). Uses Pencil MCP or the installed pencil-design CLI adapter. Owns canvas execution, manifest evidence, Pencil state transitions, and the final metadata-only Render-Validated update. MUST NOT allocate EI/WF/VD or silently change specification bodies.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md §0.4` — `mode=review` invocation contract
2. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md §18.3` — Review Gate rubric
3. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md §18.6` — Concept Gate rubric
4. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md §Pencil Naming Convention` — canonical naming patterns
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md §Pencil Handoff Rules` — responsibility split
6. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md §Loop-back Rules` — when to escalate upstream
7. `{{IDE_CONFIG_DIR}}skills/pencil-design/SKILL.md` — CLI execution adapter when Pencil MCP is unavailable
8. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/pencil-naming.md` — Pencil-specific naming details
9. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/concept-rendering.md` — Concept board rendering protocol; read only for `--concept`
10. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/lowfi-rendering.md` — Low-Fi rendering protocol
11. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/prototype-rendering.md` — Functional Prototype state-sequence protocol; read only for `--prototype`
12. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/highfi-rendering.md` — High-Fi rendering protocol
13. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/references/revision-protocol.md` — revision loop workflow
14. `{{IDE_CONFIG_DIR}}skills/mobile-ui-pencil-renderer/templates/pencil-manifest.md` — persistent evidence template
15. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — screen value, anti-boxing, and density review protocol

**Project artifacts (selectively consumed; Pencil state/manifest are writable):**

16. `{{IDE_CONFIG_DIR}}specs/[project-name]/.project-docs-state.json` — resumable state (Pencil block is writable)
17. `{{IDE_CONFIG_DIR}}specs/[project-name]/pencil/Pencil_Manifest.md` — persistent evidence index (create from template if absent and replace every template placeholder with project data)
18. Concept only: approved PRD (research + competitors), UC Goal Flows, Experience Model EI classes, and persisted `Prototype_Concept.md` directions
19. Low-Fi only: matching `wireframes/0N-[slug].md §B`, `experience-model/0N-[slug].md`, and source `use-cases/0N-[slug].md`
20. Prototype only: matching `wireframes/0N-[slug].md §D`, reviewed Low-Fi evidence, source EI, and source UC
21. High-Fi only: matching `ui-design/0N-[slug].md`, WF/EI/UC sources, relevant FR/UX Flow sections, and cached `_visual-direction-contract.md`

## Non-Negotiable Rules

- **Renderer owns Pencil runtime execution** — use Pencil MCP when available; otherwise execute through the installed `pencil-design` CLI skill. Canvas manipulation, frame/component creation, rendering, revisions, naming, and evidence extraction remain renderer-owned.
- **Renderer MUST NOT allocate IDs** — no `EI-XXX`, `WF-XXX`, `VD-XXX`. These are workflow responsibilities (Step 3A / 3F / 3G).
- **Renderer MUST NOT modify specification bodies silently** — no silent changes to UC, EI, WF, FR, UX Flow, VD, or UI Blueprint content. The sole direct upstream write is the `UI_Design.md` Visual Status metadata change after final High-Fi approval.
- **Renderer MUST obey Pencil naming contract** — all frames / states / variants / components use canonical patterns (e.g., `WF-013 / selected`, `COMP / PrimaryButton`).
- **Renderer MUST invoke `mode=review` after rendering** — Low-Fi and Functional Prototype use target-specific evidence checks; High-Fi validates fidelity against EI + WF + UI Blueprint + VD.
- **Renderer MUST NOT invoke `mode=ui`** — `mode=ui` re-decides design → drift from approved spec. Renderer consumes UI Blueprint, does not regenerate.
- **No new ID prefix** — Pencil concepts and prototype states use local labels (`Concept-A/B/C`, `Prototype-A/B`, `P0/P1/...`) within EI scope.
- **Pencil file/document is source of truth for visual artifact** — state tracks workflow progress; `pencil/Pencil_Manifest.md` indexes per-EI/per-WF evidence without duplicating the visual artifact.
- **Loop-back mandatory on upstream issue** — see contract §Loop-back Rules.
- **No placeholders.** TBD, TODO, blank sections fail Quality Check.

---

# Pencil Renderer Workflow

## When to Use

- Project Docs pauses at Step 3B and requests `/pencil-ui <project> --concept`
- Project Docs pauses at Step 3C and requests `/pencil-ui <project> --lowfi`
- Project Docs resumes Step 3D, selects prototype candidates, then requests `/pencil-ui <project> --prototype`
- Project Docs pauses after Step 3G approval and requests `/pencil-ui <project> --highfi`
- Five actions: `--concept`, `--lowfi`, `--prototype`, `--highfi`, and `--review` for the active target
- Auto-detect mode from state if no flag specified (recommended)

## Objective

Render the requested Concept Board, Low-Fi, Functional Prototype, or High-Fi handoff, validate the same target via `mode=review`, persist evidence, and return control to the exact Project Docs checkpoint.

## Prerequisites

- Concept: PRD, UC, and EI approved; product directions persisted in `Prototype_Concept.md`; state requests Step 3B Concept. WF/FR/UX Flow/UI Blueprint are not prerequisites.
- Low-Fi: PRD, UC, and EI approved; concept rationale already persisted in matching `wireframes/0N-[slug].md §B`; state requests Step 3C Low-Fi. WF/FR/UX Flow/UI Blueprint are not prerequisites.
- Prototype: Low-Fi evidence reviewed; Step 3D has selected candidates and persisted Function Visibility Matrix + state sequences in matching `wireframes/0N-[slug].md §D`; state requests Step 3D Prototype. WF/FR/UX Flow/UI Blueprint are not prerequisites.
- High-Fi: PRD, UC, EI, WF, UI Blueprint approved, `concept_direction` recorded; state requests Step 3H High-Fi.
- Review: requested target has rendered evidence in `pencil/Pencil_Manifest.md`.
- `mobile-ui-master` v1.7+ available for target-specific `mode=review`, Concept Gate §18.6, and Functional Prototype Evidence Check.
- Pencil MCP connection available **or** `pencil-design` CLI adapter installed and operational.

---

## Workflow

### Step 0: Detect Mode

Read the `pencil` block in `.project-docs-state.json`:

```text
phase: concept | lowfi | prototype | highfi | idle | complete
handoff_step: 3 | null
review_target: concept | lowfi | prototype | highfi | null
concept_status: pending | requested | in_progress | rendered | reviewed
concept_review_status: pending | passed | failed
concept_direction: null | Concept-A | Concept-B | Concept-C
lowfi_status: pending | requested | in_progress | rendered | reviewed
lowfi_review_status: pending | passed | failed
prototype_status: pending | requested | in_progress | rendered | reviewed
prototype_review_status: pending | passed | failed
highfi_status: pending | requested | in_progress | rendered | reviewed
highfi_review_status: pending | passed | failed
review_status: pending | passed | failed
```

If `phase`, `handoff_step`, `review_target`, either target-specific review status, or `manifest` is missing, this is a legacy Pencil block. Preserve its existing values, add the missing fields, and return control to `/ios-project-docs --continue` to establish a target handoff. A legacy aggregate pass is ambiguous and MUST NOT unlock High-Fi or Roadmap.

Determine mode:
- `phase = concept` + `concept_status = requested|in_progress` → `--concept`
- `phase = concept` + `concept_status = rendered` → `--review` with target `concept`
- `phase = lowfi` + `lowfi_status = requested|in_progress` → `--lowfi`
- `phase = lowfi` + `lowfi_status = rendered` → `--review` with target `lowfi`
- `phase = prototype` + `prototype_status = requested|in_progress` → `--prototype`
- `phase = prototype` + `prototype_status = rendered` → `--review` with target `prototype`
- `phase = highfi` + `highfi_status = requested|in_progress` → `--highfi`
- `phase = highfi` + `highfi_status = rendered` → `--review` with target `highfi`
- Final High-Fi `review_status = passed` + non-null `approved_at` → complete

User can override with explicit flags (`--concept`, `--lowfi`, `--prototype`, `--highfi`, `--review`).

An override may choose an action but may not bypass its target-specific prerequisites. Never infer High-Fi readiness from a passed Low-Fi review.

### Step 1: Read Approved Design Specification

For current mode, read:

| Mode | Read | Skip |
|---|---|---|
| `--concept` | Approved PRD (research + competitors) + UC Goal Flows + EI classes + persisted `Prototype_Concept.md` directions | WF allocation, FR, UX Flow, UI Blueprint, design tokens |
| `--lowfi` | Current domain's EI + persisted §B concepts + source UC/UX Goal | WF allocation, FR, UX Flow, UI Blueprint, design tokens |
| `--prototype` | Current EI/UC + reviewed Low-Fi evidence + persisted §D prototype specification | WF allocation, FR, UX Flow, UI Blueprint, design tokens |
| `--highfi` | Current WF's UI spec + VD subset + source EI/UC + relevant FR/UX Flow | Unrelated domains and unused upstream sections |
| `--review` target=concept | PRD research anchors + UC coverage + persisted directions + concept boards + manifest rows | WF allocation, FR, UX Flow, UI Blueprint, VD |
| `--review` target=lowfi | Current EI + source UC + §B rationale + Low-Fi render + manifest row | UI/VD/WF/FR/UX Flow |
| `--review` target=prototype | Current EI/UC + §D prototype specification + state renders + manifest rows | WF allocation, FR, UX Flow, UI Blueprint, VD |
| `--review` target=highfi | Current WF + matching EI/UC + relevant FR/UX Flow + UI spec/VD + render + manifest row | Unrelated domains |

Cache project-wide contracts once, then process one EI/WF at a time. Do not load every upstream document into every review invocation.

### Step 2: Render (mode-specific)

Before the first canvas mutation, set the requested target status to `in_progress`. Preserve that status and all existing manifest evidence if execution is interrupted.

#### Step 2A: Concept Board Rendering (`--concept`)

Read `references/concept-rendering.md`, then render one rough concept board per persisted product direction in `Prototype_Concept.md`.

- ≥3 structurally distinct directions; one board per direction (1–2 key screens each)
- Rough, structure-level fidelity: communicate the navigation model, mental model, and interaction metaphor — NOT polish
- Rough/neutral foundation; no design tokens, no branded palette
- Canonical names: `PROJECT / Concept-A / board`, `PROJECT / Concept-B / board`, and so on
- Record one manifest row per direction board
- Set `concept_status = "rendered"`, `review_target = "concept"`, then invoke `mode=review`, target `concept` for the Concept Gate §18.6

The renderer MUST NOT select the winning direction. Direction selection belongs to the user via the orchestrator (`concept_direction`).

#### Step 2B: Low-Fi Rendering (`--lowfi`)

**Per EI, render divergent concepts:**

| EI Class | Concepts to render |
|---|---|
| Core | all 3 (A/B/C) |
| Supporting | 2 (structurally distinct) |
| Commodity | skip with justification |

**Pencil setup:**
- Create new document or open existing
- Use neutral foundation (no color system, no glass/gradient, basic typography, minimal icons)
- Goal: test composition, scan, density, hierarchy — NOT visual polish

**Pencil naming** (canonical):
- `EI-XXX / Concept-A / lowfi`
- `EI-XXX / Concept-B / lowfi`
- `EI-XXX / Concept-C / lowfi`

**After render:**
- Screenshot/save each concept
- Record frame name, evidence path, and status in `pencil/Pencil_Manifest.md`
- Update state: `pencil.lowfi_status = "rendered"`, `review_target = "lowfi"`
- Invoke `mobile-ui-master` with `mode=review`, target `lowfi` → gate scores concepts
- Return to Step 3D to select Functional Prototype candidates; do not run UX Direction Gate yet

#### Step 2C: Functional Prototype Rendering (`--prototype`)

Read `references/prototype-rendering.md`, then render the exact state sequences specified in `wireframes/0N-[slug].md §D`.

- Core EI: top two reviewed Low-Fi directions.
- Supporting EI: winner when interaction is non-trivial/contextual/state-heavy/progressive/gesture-based.
- Commodity EI: skip with justification when native convention is sufficient.
- Use neutral, realistic content and sequential frames when clickable interaction is unavailable.
- Canonical names: `EI-XXX / Prototype-A / P0`, `EI-XXX / Prototype-A / P1`, and so on.
- Record one manifest row per required state.
- Set `prototype_status = "rendered"`, `review_target = "prototype"`, then invoke `mode=review`, target `prototype` for the Functional Prototype Evidence Check.

The renderer MUST NOT reclassify function visibility or alter the state sequence. Raise a Step 3D loop-back when the prototype specification is incomplete or contradictory.

#### Step 2D: High-Fi Rendering (`--highfi`)

**Per approved WF (Step 3F output), render visual implementation:**

**Pencil setup:**
- Apply Visual Direction Contract tokens (typography, color, spacing, shape, surface, motion)
- Use component library per Component Specification
- Honor all states + variants per WF specification

**Pencil naming** (canonical):
- Frame: `WF-XXX / Screen Name`
- State: `WF-XXX / state-name` (default, selected, loading, error, disabled, etc.)
- Variant: `WF-XXX / variant-name` (compact, tablet, landscape)
- Component: `COMP / Name`

**After render:**
- Screenshot each WF + state + variant
- Record frame name, evidence path, and status in `pencil/Pencil_Manifest.md`
- Update state: `pencil.highfi_status = "rendered"`, `review_target = "highfi"`

#### Step 2E: Review (`--review`)

After `--concept`, `--lowfi`, `--prototype`, or `--highfi` rendering completes, invoke review:

**Input to `mode=review`:** use only the target-specific rows defined in Step 1. Every invocation includes the Pencil render and its manifest row; Low-Fi omits artifacts that do not exist yet.

**Process:**
1. Invoke `mobile-ui-master` with `mode=review`
2. Receive review report (BLOCKER / HIGH / MEDIUM / LOW per finding)
3. For each finding: generate Pencil revision instruction
4. Apply revision to Pencil
5. Re-render
6. Re-review (iterate until no BLOCKER)

**Update state:**
- Concept: set `concept_review_status = "passed"|"failed"`; on pass set `concept_status = "reviewed"`. Do not change aggregate `review_status` or `approved_at`; do not set `concept_direction`.
- Low-Fi: set `lowfi_review_status = "passed"|"failed"`; on pass set `lowfi_status = "reviewed"`. Do not change aggregate `review_status` or `approved_at`.
- Prototype: set `prototype_review_status = "passed"|"failed"`; on pass set `prototype_status = "reviewed"`. Do not change aggregate `review_status` or `approved_at`.
- High-Fi: set `highfi_review_status = "passed"|"failed"`; on pass set `highfi_status = "reviewed"`.
- Only after explicit final High-Fi user approval: set aggregate `review_status = "passed"`, `approved_at = <ISO timestamp>`, `phase = "complete"`, `handoff_step = null`, and `review_target = null`; update manifest approval record; change only `UI_Design.md` Visual Status metadata to `Render-Validated`.

### Step 3: Loop-back on Upstream Issues

If `mode=review` detects issue that cannot be fixed in Pencil:

| Phát hiện | Loop về |
|---|---|
| First Glance thesis sai | Experience Model — reopen EI allocation |
| Composition không realize EI | Wireframe — reopen UX Direction Gate |
| Behavior thiếu | UC + FR — update UC, derive FR |
| State transition thiếu | UX Flow — add state coverage |
| Visual language yếu | UI Design — revise VD-XXX |

**Stop rendering. Raise loop-back. Do NOT silently modify spec.**

### Step 4: Update State File

After each successful step:

```json
{
  "pencil": {
    "phase": "idle | concept | lowfi | prototype | highfi | complete",
    "handoff_step": "3 | null",
    "review_target": "concept | lowfi | prototype | highfi | null",
    "concept_status": "pending | requested | in_progress | rendered | reviewed",
    "concept_review_status": "pending | passed | failed",
    "concept_direction": "null | Concept-A | Concept-B | Concept-C",
    "lowfi_status": "pending | requested | in_progress | rendered | reviewed",
    "lowfi_review_status": "pending | passed | failed",
    "prototype_status": "pending | requested | in_progress | rendered | reviewed",
    "prototype_review_status": "pending | passed | failed",
    "highfi_status": "pending | requested | in_progress | rendered | reviewed",
    "highfi_review_status": "pending | passed | failed",
    "review_status": "pending | passed | failed",
    "manifest": "pencil/Pencil_Manifest.md",
    "approved_at": "<ISO timestamp or null>"
  }
}
```

Pencil document/file remains source of truth for visual artifact.

---

## Validation

- Concept Board: one rendered board per required product direction (≥3, structurally distinct) with manifest evidence.
- Pencil Low-Fi: render complete for all Core EI (3 concepts each) + Supporting EI (2 concepts each). Skip Commodity with justification.
- Functional Prototype: every required candidate has a complete, ordered state sequence and manifest evidence matching the persisted Function Visibility Matrix.
- Pencil High-Fi: render complete for all approved WF (all states + variants per Component Specification).
- Concept target: `mode=review` Concept Gate §18.6 passes per direction; hard fails (reskin, missing checklist, generic Identity Statement) reject regardless of score.
- Low-Fi target: `mode=review` Low-Fi Evidence Gate passes; Step 3F later runs the weighted UX Direction Gate.
- Prototype target: Functional Prototype Evidence Check passes; Step 3F then runs Remove 30%, Power User, comparison, and the existing weighted UX Direction Gate.
- High-Fi target: Review Gate passes with total ≥80, no dimension <3, and no Hard Fail.
- All targets: screen value is legible, required information is neither meaninglessly absent nor overloaded, and visible containers pass semantic/interaction justification.
- Manifest has no missing required EI/WF evidence for the target.
- State fields for phase, target, render, review, manifest, and approval are mutually consistent.

---

## Error Handling

- **No Pencil runtime** (neither MCP nor working CLI adapter): report error, preserve handoff state, pause, and do NOT retry indefinitely.
- **`mode=review` returns BLOCKER**: do NOT auto-fix. Generate revision instruction + apply. Iterate. If iteration >3 rounds, raise loop-back.
- **Upstream spec changed during render**: STOP. Re-read spec. Restart render from scratch (never partially update).
- **User override on direction selection**: respect but log reason. UI Gate (Step 3G) may need reopen.
- **Pencil naming conflict** (e.g., name already exists): append suffix (`-v2`), never overwrite.
- **Tempted to modify upstream spec**: STOP. Raise loop-back request.
- **Tempted to call `mode=ui` to re-decide design**: STOP. Consume UI Blueprint, don't regenerate.

---

## Output Contract

- **Pencil artifact**: Pencil document/file with all frames / states / variants / components using canonical naming.
- **Screenshots/renders**: extracted from Pencil for review and traceability.
- **State + manifest updates**: target-specific Pencil state and `pencil/Pencil_Manifest.md` evidence updated per step.
- **No specification-body modification**: UC / EI / WF / FR / UX Flow / VD / UI Blueprint bodies remain unchanged. The only permitted metadata write is final `Render-Validated` after approved High-Fi review; all other changes require loop-back.
- **No ID allocation**: no `EI-XXX` / `WF-XXX` / `VD-XXX` IDs created by this skill.
