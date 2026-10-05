---
name: spec-tasks
description: Create implementation plan from design. Use when creating tasks.md, breaking down work by feature, planning implementation.
---

# Required Skills & Files

Before executing this skill, invoke these skills and read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/spec-tasks.md` — Tasks template
2. Invoke the `spec-creation-contract` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-creation-contract/SKILL.md` instead) — Spec workflow contract (stage model, traceability rules)
3. Invoke the `spec-quality-gates` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-quality-gates/SKILL.md` instead) — Quality gate skill

## Non-Negotiable Rules

- Every task MUST map to at least one AC.
- Every task MUST reference a design section number.
- **Design Ref format**: Use EXACT design section number (e.g., `7.1`, `4`, `9`).
- **Matching rule**: Task `Refs Design` MUST match a design.md section number exactly.
- Status starts at `pending`. Allowed values: `pending | in_progress | blocked | done`.
- Only include coding tasks (write/modify/test code).
- Each feature task set MUST include ViewModel, View, and Verify tasks (iOS).
- PBT tasks are optional by default but MUST still be in registry and matrix.
- MUST NOT skip phase-end debug gates (`discover_projs → list_schemes → build_sim`) at phase boundaries.
- MUST NOT run or boot simulator during phase-end gates unless user explicitly requests.
- MUST NOT auto-start execution from ambiguous user replies.
- Write files only under `specs/[feature-name]/`.

# Create Tasks

## When to Use

- `requirements.md` and `design.md` both exist and are approved
- `spec-state.json` has `stage = approved_design`
- Need execution-ready task plan for autopilot

## Objective

Create a strict, execution-ready `tasks.md` for autopilot task implementation.

## Prerequisites

- `requirements.md` exists
- `design.md` exists
- `spec-state.json` has `stage = approved_design`

If prerequisites fail, stop and ask user to complete prior stages first.

---

## Workflow

### Phase 1: Read Context

1. Read `requirements.md` to extract all AC-XXX.Y IDs
2. Read `design.md` to extract:
   - Section numbers (for Design Ref column)
   - Feature breakdown sections (7.1, 7.2, etc.)
   - Component/file plan
   - Correctness properties (for PBT tasks)
3. Map each AC to its design section

### Phase 2: Write Tasks

Create `tasks.md` at `specs/[feature-name]/tasks.md`.

Reference the template structure from `doc-templates/spec-tasks.md` for section layout.

Set `stage = draft_tasks` in spec-state.json.

#### Task Rules

- Every task must map to at least one AC
- Every task must reference a design section number
- **Design Ref format**: Use EXACT design section number (e.g., `7.1`, `4`, `9`)
- **Matching rule**: Task `Refs Design` MUST match a design.md section number exactly
- Status starts at `pending`
- Allowed status values: `pending | in_progress | blocked | done`
- Only include coding tasks (write/modify/test code)
- Task order follows user's chosen approach from design.md (logic-first, UI-first, or hybrid)
- Each feature task set must include ViewModel, View, and Verify tasks
- PBT tasks are optional by default but must still be in registry and matrix

#### Phase-End Debug Gates

- Run full debug/build gate at the end of each phase (Phase 2, Phase 3, Phase 4)
- Gate must use XcodeBuildMCP sequence: `discover_projs → list_schemes → build_sim`
- After simulator build passes, run traceability validation
- Do not promote to next phase if phase-end gate fails
- Do not run or boot simulator during phase-end gates unless user explicitly requests

#### Autopilot Sequencing Rules

- Default execution order follows checkpoint order
- Autopilot may continue automatically inside same phase
- On first blocked task, stop and report root cause and suggested fix
- Parallel tasks allowed only when dependency matrix explicitly allows

### Phase 3: Quality Gate and Confirmation

1. Run the tasks quality gate: invoke `spec-quality-gates` with gate `gate-tasks`
2. Fix any issues the gate raises
3. Present delivery summary to user:

```text
✅ Created: specs/[feature-name]/tasks.md

Tasks summary:
- Total tasks: Z
- Shared tasks: N
- Feature tasks: M
- Integration tasks: K
- Dependencies mapped
- Traceability complete

Do the tasks look good?

1. ✅ Approve tasks and stop here
2. ✏️ Request changes
3. ▶️ Start execution now (explicit)
4. ⏸️ Stop here
```

- **Approve (option 1)**: set `stage = approved_tasks`, stop and wait for explicit execution command
- **Modify**: revise tasks, keep `stage = draft_tasks`, re-run gate
- **Start execution (option 3)**: set `stage = approved_tasks`, invoke the `ios-execute` skill with `[feature-name]`
- **Pause**: end session

**Execution trigger safety**: Never auto-start execution from ambiguous user replies. Start execution only on explicit intent.

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-tasks` | `spec-quality-gates` | Every task has AC ref + Design Ref; Design Ref matches design.md section exactly; Task Registry + Dependency Matrix + Traceability Matrix present; no placeholders |

---

## Error Handling

- **Missing design.md or stage ≠ approved_design**: stop. Direct user to complete design.
- **Task missing AC or Design Ref**: revise. Fail gate if any orphan.
- **Design Ref not matching design.md section**: fix to exact match. Tasks use design section numbers verbatim.
- **Gate failure**: revise, re-run gate.
- **Ambiguous user reply on execution**: pause. Do not auto-start.

---

## Output Contract

- File: `specs/[feature-name]/tasks.md`
- File: `specs/[feature-name]/spec-state.json` (updated: `stage = draft_tasks` on start, `approved_tasks` on user approval)
- Sections per template: Task Registry + Dependency Matrix + Traceability Matrix
- Task IDs: sequential, status starts at `pending`
- Every task has Refs AC + Refs Design columns filled with exact IDs/sections
