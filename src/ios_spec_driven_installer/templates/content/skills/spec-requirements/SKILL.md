---
name: spec-requirements
description: Create requirements.md for a feature using EARS acceptance criteria. Use when creating specs, writing user stories, defining acceptance criteria.
---

# Required Skills & Files

Before executing this skill, invoke these skills and read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/spec-requirements.md` — Requirements template
2. Invoke the `spec-creation-contract` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-creation-contract/SKILL.md` instead) — Spec workflow contract (stage model, traceability rules)
3. Invoke the `spec-quality-gates` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-quality-gates/SKILL.md` instead) — Quality gate skill

## Non-Negotiable Rules

- Every requirement MUST include a **Source** field listing FR-XXX and UC-XXX IDs from project docs.
- Every Acceptance Criterion MUST be traceable back to its source FR via the requirement's Source field.
- MUST include an **Evidence References** section with PRD data citations.
- ACs MUST use EARS notation: WHEN/IF/THEN/SHALL, testable, no ambiguity.
- IDs stay stable through revisions; never renumber.
- Include negative/error handling behavior in ACs.
- MUST NOT proceed without project docs (PRD, FR, UC). If missing, stop and direct user to the `ios-project-docs` skill.
- Write files only under `specs/[feature-name]/`.

# Create Requirements

## When to Use

- User invokes the `ios-spec` skill with `[feature-name]` (step 1: requirements)
- Project docs (PRD, FR, UC) are approved
- No existing `requirements.md` for this feature, OR refinement is minor and uses `spec-refine`

## Objective

Create `requirements.md` for one feature using strict EARS acceptance criteria with full traceability to source FR/UC IDs.

## Prerequisites

Project docs must exist at `specs/[project-name]/`:
- `Functional_Requirements.md` (for FR-XXX IDs)
- `PRD.md` (for evidence + UC-XXX IDs from §5 Product Truth)

If prerequisites are missing, stop and ask user to create project docs first using the `ios-project-docs` skill.

---

## Workflow

### Phase 1: Read Context

1. Read project documentation to extract relevant IDs:
   - `Functional_Requirements.md` → extract FR-XXX IDs relevant to [feature-name]
   - `PRD.md` §5 → extract UC-XXX IDs relevant to [feature-name]
   - `PRD.md` → extract key Evidence (market data, KPIs) from Evidence Table
2. Record all extracted FR/UC IDs for traceability

### Phase 2: Create Directory

Ensure `specs/[feature-name]/` exists. Create `spec-state.json` if missing:

```json
{
  "feature": "[feature-name]",
  "project": "[project-name]",
  "mode": "manual",
  "stage": "draft_requirements",
  "created": "[timestamp]",
  "artifacts": {
    "requirements": "pending",
    "design": "pending",
    "tasks": "pending"
  }
}
```

### Phase 3: Write Requirements

Create `requirements.md` at `specs/[feature-name]/requirements.md`.

Reference the template structure from `doc-templates/spec-requirements.md` for section layout.

#### Key Rules

- Every requirement has a user story (**As a [role], I want [capability], so that [benefit]**)
- Acceptance criteria are EARS style and testable (WHEN/THEN/IF/SHALL format)
- Include negative/error handling behavior
- IDs stay stable through revisions
- Every requirement MUST have a **Source** field referencing FR-XXX and UC-XXX IDs
- Evidence References section MUST exist with PRD data citations

#### Traceability Contract

```
FR/UC → Requirement → Acceptance Criteria → Design section → Task IDs
```

- Every requirement MUST have a **Source** field listing FR-XXX and UC-XXX IDs from project docs
- Every AC MUST be traceable back to its source FR via the requirement's Source field

### Phase 4: Quality Gate and Confirmation

1. Run the requirements quality gate: invoke `spec-quality-gates` with gate `gate-requirements`
2. Fix any issues the gate raises
3. Present delivery summary to user:

```text
✅ Created: specs/[feature-name]/requirements.md

Requirements summary:
- User stories: N
- Acceptance criteria: M
- Source FR/UC IDs: [list]
- Evidence references: [count]

Do the requirements look good?

1. ✅ Approve and continue to design
2. ✏️ Request changes
3. ⏸️ Stop here
```

- **Approve**: set `stage = approved_requirements` in spec-state.json
- **Modify**: revise requirements, re-run quality gate
- **Pause**: keep `stage = draft_requirements`, end session

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-requirements` | `spec-quality-gates` | Every requirement has Source field (FR-XXX, UC-XXX); every AC traceable to source FR; Evidence References section present; EARS format on all ACs; no placeholders |

---

## Error Handling

- **Missing project docs**: stop. Direct user to the `ios-project-docs` skill first.
- **Gate failure (e.g., orphan AC, missing Source)**: revise, re-run gate. Do NOT proceed to design.
- **User pauses at confirm**: keep `stage = draft_requirements`, end session cleanly. Do NOT mark approved.

---

## Output Contract

- File: `specs/[feature-name]/requirements.md`
- File: `specs/[feature-name]/spec-state.json` (updated: `stage = draft_requirements` on start, `approved_requirements` on user approval)
- IDs: US-XXX (user stories), AC-XXX.Y (acceptance criteria), Source fields referencing FR-XXX + UC-XXX
- Sections per template (user stories + EARS ACs + Evidence References)
