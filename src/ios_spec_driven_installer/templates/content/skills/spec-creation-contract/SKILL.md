---
name: spec-creation-contract
description:
  Spec workflow contract for feature-level delivery. Use when creating requirements, design, tasks, refinement, and execution with stage gates and traceability.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Spec Flow Contract

## Purpose
Use this skill as the workflow contract for feature-spec agents:
- `spec-write-requirements`
- `spec-write-design`
- `spec-write-tasks`
- `spec-execute-tasks`
- `spec-refine-orchestrator`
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
  requirements.md
  design.md
  tasks.md
  spec-state.json
```

Required contracts:
- `requirements.md`: user stories + EARS ACs
- `design.md`: architecture + interfaces + test strategy + properties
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
User Story -> Acceptance Criteria -> Design -> Task -> Code/Test
```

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
