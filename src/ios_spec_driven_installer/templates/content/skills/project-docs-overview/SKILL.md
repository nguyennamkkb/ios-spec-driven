---
name: project-docs-overview
description: Create Project_Overview.md with high-level vision, architecture, and roadmap. Use after PRD is approved.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - WebSearch
  - WebFetch
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Project_Overview.md` — Project Overview template
2. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
3. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract
4. `{{IDE_CONFIG_DIR}}skills/project-docs-quality-gates/SKILL.md` — Quality gate skill
5. `{{IDE_CONFIG_DIR}}skills/ios-architecture/SKILL.md` — iOS architecture guidance (when iOS)

## Non-Negotiable Rules

- **PRD first.** If no PRD exists, flag this. The overview should not be the first spec written.
- **No duplication.** Don't copy market or competitor content from the PRD. Reference it.
- **Write only to specs directory.** Never write project docs outside `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
- **Size-aware skip.** If `.project-docs-state.json` has `"size": "small"`, **skip this step entirely** — small projects go straight from PRD to UC. Confirm with user before skipping.

# Create Project_Overview.md

## When to Use

- PRD has been approved by the user
- Project size is **medium or large** (read `.project-docs-state.json` — if `size == "small"`, skip this skill and go directly to UC)
- Ready to define architecture, tech stack, timeline, and execution plan
- This document does NOT duplicate the PRD — it focuses on technical direction

## Objective

Create a `Project_Overview.md` that captures high-level vision, architecture direction, and roadmap. The PRD is the product source of truth. This document does not duplicate it.

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved
- (For iOS apps) `ios-architecture` skill loaded for platform constraints

---

## Workflow

### Step 1: Gather Information

Check whether `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists.

- **PRD exists**: read it. Use it as the product authority. Ask clarifying questions only for gaps.
- **PRD missing**: ask the user for project context directly (target users, core problem, key features, technical constraints).

Never invent product details. If the PRD covers it, reference it rather than restating it.

### Step 2: Create Directory

Follow `project-docs-lifecycle` to set up the specs directory structure for this project. Ensure `{{IDE_CONFIG_DIR}}specs/[project-name]/` exists before writing.

### Step 3: Write Project_Overview

Write to `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md`.

Reference `doc-templates/Project_Overview.md` for section structure. Use the `ios-architecture` skill for iOS-specific architecture guidance.

#### PRD Boundary Rules

The PRD owns market analysis, competitor breakdowns, and feature prioritization. This document does not repeat that content. Instead:

- Reference the PRD for product scope and positioning
- Focus this document on architecture, tech stack, timeline, and execution plan
- If the PRD already describes a feature, link to it rather than summarizing it here

### Step 4: Quality Gate and Confirmation

1. Run the overview quality gate: invoke `project-docs-quality-gates` with gate `gate-overview`
2. Address any issues found
3. Follow `project-docs-lifecycle` to present the draft for user confirmation

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-overview` | `project-docs-quality-gates` | Architecture + tech stack defined; no duplication of PRD; timeline + execution plan present |

---

## Error Handling

- **PRD missing**: stop. Direct user to `/ios-project-docs` step 1.
- **Quality gate failure**: revise document, re-run gate. Do NOT proceed to next step with failing gate.
- **Architecture ambiguity**: ask the user before writing. Do not invent platform choices.

---

## Output Contract

- File: `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md`
- Sections (per template): high-level vision, architecture, tech stack, timeline, execution plan
- No duplication of PRD market/competitor content — reference PRD instead
