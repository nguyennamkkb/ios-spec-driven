---
name: mobile-ui-pencil-renderer
version: 1.0.0
description: Pencil MCP integration for visual rendering and review. Owns Pencil MCP execution (canvas manipulation, frame/component creation, rendering, revision application, Pencil naming). Consumes UI Design Blueprint from `project-docs-ui` (Step 8). Invokes `mobile-ui-master-skill` with `mode=review` for visual fidelity validation. MUST NOT allocate EI/WF/VD or modify upstream artifacts silently.
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master-skill/SKILL.md §0.4` — `mode=review` invocation contract
2. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master-skill/SKILL.md §18.3` — Review Gate rubric
3. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md §Pencil Naming Convention` — canonical naming patterns
4. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md §Pencil Handoff Rules` — responsibility split
5. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md §Loop-back Rules` — when to escalate upstream
6. `{{IDE_CONFIG_DIR}}references/pencil-naming.md` — Pencil-specific naming details
7. `{{IDE_CONFIG_DIR}}references/lowfi-rendering.md` — Low-Fi rendering protocol
8. `{{IDE_CONFIG_DIR}}references/highfi-rendering.md` — High-Fi rendering protocol
9. `{{IDE_CONFIG_DIR}}references/revision-protocol.md` — revision loop workflow

**Project artifacts (consumed, not modified):**

10. `{{IDE_CONFIG_DIR}}specs/[project-name]/UI_Design.md` — UI Design Blueprint
11. `{{IDE_CONFIG_DIR}}specs/[project-name]/ui-design/_visual-direction-contract.md` — VD
12. `{{IDE_CONFIG_DIR}}specs/[project-name]/ui-design/0N-*.md` — per-WF UI Specification
13. `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` + `wireframes/` — WF (for Structural Fidelity)
14. `{{IDE_CONFIG_DIR}}specs/[project-name]/Experience_Model.md` + `experience-model/` — EI (for Perceptual Fidelity)
15. `{{IDE_CONFIG_DIR}}specs/[project-name]/.project-docs-state.json` — state file (read-only)

## Non-Negotiable Rules

- **Renderer owns Pencil MCP execution** — canvas manipulation, frame/component creation, rendering, revision application, Pencil naming (per contract), render artifact extraction.
- **Renderer MUST NOT allocate IDs** — no `EI-XXX`, `WF-XXX`, `VD-XXX`. These are workflow responsibilities (Step 4 / 5 / 8).
- **Renderer MUST NOT modify upstream silently** — no silent changes to UC, EI, WF, FR, UX Flow, VD, UI Design Blueprint. If issue detected → raise loop-back request.
- **Renderer MUST obey Pencil naming contract** — all frames / states / variants / components use canonical patterns (e.g., `WF-013 / selected`, `COMP / PrimaryButton`).
- **Renderer MUST invoke `mode=review` after rendering** — visual fidelity validation against EI + WF + UI Blueprint + VD.
- **Renderer MUST NOT invoke `mode=ui`** — `mode=ui` re-decides design → drift from approved spec. Renderer consumes UI Blueprint, does not regenerate.
- **No new ID prefix** — Pencil concepts use local labels (`Concept-A/B/C`) within EI scope.
- **Pencil file/document is source of truth for visual artifact** — state file only tracks progress (`lowfi_status` / `highfi_status` / `review_status` / `approved_at`), not Pencil content.
- **Loop-back mandatory on upstream issue** — see contract §Loop-back Rules.
- **No placeholders.** TBD, TODO, blank sections fail Quality Check.

---

# Pencil Renderer Workflow

## When to Use

- User invokes `/pencil-ui <project>` after UI Design Blueprint (Step 8) is approved
- Three modes: `--lowfi` (concept rendering before UX Direction Gate), `--highfi` (after UI Design Blueprint approved), `--review` (after render to validate fidelity)
- Auto-detect mode from state if no flag specified (recommended)

## Objective

Render visual implementation from approved design specification (UI Design Blueprint + VD + EI + WF). Validate fidelity via `mode=review`. Loop-back to upstream if issues detected.

## Prerequisites

- All upstream doc-sets approved (PRD, UC, EI, WF, FR, UX Flow, UI Blueprint)
- `mobile-ui-master-skill` v1.3+ available for `mode=review`
- Pencil MCP connection available

---

## Workflow

### Step 0: Detect Mode

Read `.project-docs-state.json.pencil` block:

```text
lowfi_status: pending
highfi_status: pending
review_status: pending
```

Determine mode:
- If `lowfi_status = "pending"` AND concepts not yet rendered → `--lowfi`
- If `highfi_status = "pending"` AND low-fi approved → `--highfi`
- If render complete AND `review_status = "pending"` → `--review`

User can override with explicit flags (`--lowfi`, `--highfi`, `--review`).

### Step 1: Read Approved Design Specification

For current mode, read:

| Mode | Read | Skip |
|---|---|---|
| `--lowfi` | EI-XXX + Concepts A/B/C + UC + UX Goal | UI Blueprint (not yet created) |
| `--highfi` | UI Blueprint + VD-XXX + WF-XXX + UC + EI + FR + UX Flow | (full spec) |
| `--review` | UI Blueprint + VD + WF + EI + UC + FR + Pencil render | — |

### Step 2: Render (mode-specific)

#### Step 2A: Low-Fi Rendering (`--lowfi`)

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
- Update state: `pencil.lowfi_status = "rendered"`
- Invoke `mobile-ui-master-skill` with `mode=review` → gate scores concepts
- UX Direction Gate (in Step 5) uses rendered evidence + concept rationale

#### Step 2B: High-Fi Rendering (`--highfi`)

**Per approved WF (Step 5 output), render visual implementation:**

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
- Update state: `pencil.highfi_status = "rendered"`

#### Step 2C: Review (`--review`)

After `--lowfi` or `--highfi` rendering complete, invoke review:

**Input to `mode=review`:**
- All 6 upstream doc-sets (PRD, UC, EI, WF, FR, UX Flow)
- UI Design Blueprint (Step 8) if exists
- VD-XXX
- Pencil screenshot/render (visual artifact)

**Process:**
1. Invoke `mobile-ui-master-skill` with `mode=review`
2. Receive review report (BLOCKER / HIGH / MEDIUM / LOW per finding)
3. For each finding: generate Pencil revision instruction
4. Apply revision to Pencil
5. Re-render
6. Re-review (iterate until no BLOCKER)

**Update state:**
- `pencil.review_status = "passed"` (no BLOCKER) or `"failed"` (BLOCKER remains)
- If passed: `pencil.approved_at = <ISO timestamp>` (only after final approval)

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
    "lowfi_status": "pending | rendered | reviewed",
    "highfi_status": "pending | rendered | reviewed",
    "review_status": "pending | passed | failed",
    "approved_at": "<ISO timestamp or null>"
  }
}
```

Pencil document/file remains source of truth for visual artifact.

---

## Validation

- Pencil Low-Fi: render complete for all Core EI (3 concepts each) + Supporting EI (2 concepts each). Skip Commodity with justification.
- Pencil High-Fi: render complete for all approved WF (all states + variants per Component Specification).
- Review Gate (`mode=review`) passed: total ≥80, no dim <3, no Hard Fail.
- State file: `pencil.{lowfi_status, highfi_status, review_status, approved_at}` all updated.

---

## Error Handling

- **Pencil MCP unavailable**: report error, pause workflow, do NOT retry indefinitely.
- **`mode=review` returns BLOCKER**: do NOT auto-fix. Generate revision instruction + apply. Iterate. If iteration >3 rounds, raise loop-back.
- **Upstream spec changed during render**: STOP. Re-read spec. Restart render from scratch (never partially update).
- **User override on direction selection**: respect but log reason. UI Gate (Step 8) may need reopen.
- **Pencil naming conflict** (e.g., name already exists): append suffix (`-v2`), never overwrite.
- **Tempted to modify upstream spec**: STOP. Raise loop-back request.
- **Tempted to call `mode=ui` to re-decide design**: STOP. Consume UI Blueprint, don't regenerate.

---

## Output Contract

- **Pencil artifact**: Pencil document/file with all frames / states / variants / components using canonical naming.
- **Screenshots/renders**: extracted from Pencil for review and traceability.
- **State updates**: `pencil.{lowfi_status, highfi_status, review_status, approved_at}` updated per step.
- **No upstream modification**: UC / EI / WF / FR / UX Flow / VD / UI Blueprint all unchanged. If modification needed, loop-back raised.
- **No ID allocation**: no `EI-XXX` / `WF-XXX` / `VD-XXX` IDs created by this skill.
