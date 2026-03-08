---
name: project-docs-contract
description:
  Workflow contract for project documentation chain. Use for PRD-first orchestration, document approval gates, dependency order, and cross-document traceability.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Project Docs Flow Contract

## Purpose
Use this skill to keep project documentation generation deterministic and reviewable across:
- PRD
- Project Overview
- Use Cases
- Functional Requirements
- Wireframes
- UX Flows

---

## Required Order

```text
PRD.md
  -> Project_Overview.md
  -> Use_Cases.md
  -> Functional_Requirements.md
  -> Wireframes.md
  -> UX_Flows.md
  -> Cross-Review
```

Rules:
- PRD-first by default
- skip PRD only with explicit user confirmation
- never skip downstream file creation when full workflow is requested

---

## Approval Gates

- require user confirmation after each document
- revisions stay in current step until approved
- stop safely when user requests pause

---

## Boundary Contract

- PRD owns market and competitor depth
- Project Overview references PRD and focuses on architecture/roadmap
- downstream docs should refine, not duplicate upstream analysis

---

## Traceability Contract

Keep chain consistent:

```text
PRD -> Overview -> Use Cases -> Functional Requirements -> Wireframes -> UX Flows
```

Cross-review must flag:
- contradictions
- missing downstream coverage
- duplicated market analysis outside PRD

---

## Non-Negotiable Rules

- write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- avoid unresolved placeholders
- keep section IDs/naming stable across documents
- provide concise completion summary with what was generated and reviewed
