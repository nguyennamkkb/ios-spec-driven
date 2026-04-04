---
name: spec-creation-contract
description:
  Spec workflow contract for feature-level delivery. Use when creating requirements, design, tasks, refinement, and execution with stage gates and traceability.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Spec Flow Contract

## Purpose
Use this skill as the workflow contract for feature-spec agents:
- `spec-creator-requirements`
- `spec-creator-design`
- `spec-creator-tasks`
- `executor-implement`
- `spec-refiner-impact`
- `spec-refine-patch`

This skill defines stage transitions, approval gates, and traceability expectations.

---

## Stage Model

```text
draft_requirements
  -> approved_requirements
  -> draft_design
  -> approved_design
  -> draft_tasks
  -> approved_tasks
  -> executing
  -> blocked | done
```

Rules:
- never skip stages
- never execute before `approved_tasks`
- major change during execution returns stage to draft

---

## Source of Truth Files

```text
{{IDE_CONFIG_DIR}}specs/[feature-name]/
  requirements.md  (MUST contain FR/UC source references + Evidence summary)
  design.md
  tasks.md
  spec-state.json
```

Required contracts:
- `requirements.md`: user stories + EARS ACs + **Source: FR-XXX, UC-XXX** for each requirement + **Evidence References** section
- `design.md`: architecture + interfaces + test strategy + properties + **AC Coverage** (every AC must be covered)
- `tasks.md`: registry + checklist + dependency matrix + traceability matrix
- `spec-state.json`: current stage and mode

---

## Approval and Execution Policy

- require explicit user approval after each spec file
- default stop after tasks approval
- execute only on explicit user intent
- for autopilot execution, stop on first blocker or phase gate failure

---

## Traceability Contract

Maintain full chain:

```text
FR/UC -> Requirement -> Acceptance Criteria -> Design -> Task -> Code/Test
```

**Upstream traceability (REQUIRED):**
- Each requirement MUST have **Source** field linking to FR-XXX and UC-XXX IDs
- Each AC traces back to source FR via requirement's Source field
- Evidence References section MUST cite PRD Evidence Table data

**Design traceability (REQUIRED):**
- Every AC from requirements.md MUST be referenced in design.md (Section 1, 7, or 9)
- Each design feature section MUST have **ACs Implemented** field listing specific ACs
- Each correctness property MUST have **Validates AC** column referencing specific AC
- **Design Approval Gate MUST validate AC coverage before approval**

**Task traceability:**
- Every task MUST reference AC(s) and Design section number(s)
- Task `Refs AC` column references AC-XXX.Y IDs
- Task `Refs Design` column references section numbers (e.g., `7.1`, `7.2`)

Before completion:

```bash
python {{IDE_CONFIG_DIR}}scripts/validate_traceability.py [feature-name]
```

---

## Non-Negotiable Rules

- do not proceed to next stage without required approvals
- do not leave tasks without AC and design references
- do not bypass build/traceability gates at checkpoints
- keep outputs deterministic and machine-checkable
- **do not approve requirements.md without FR/UC source references**
- **do not approve requirements.md without Evidence References section**
- **every AC must be traceable back to source FR via requirement's Source field**
- **do not approve design.md if ANY AC from requirements is missing coverage**
- **every design feature section must have ACs Implemented field**
- **task design_ref must match exact design section number**
