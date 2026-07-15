---
name: project-docs-lifecycle
description:
  Common lifecycle pattern for creating project documentation. Every per-doc skill references this for directory creation, file safety, user confirmation, and quality gate invocation. Use as the shared step-by-step process for PRD, Overview, Use Cases, Functional Requirements, Wireframes, and UX Flows.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

- (no hard dependencies — this skill is invoked by per-doc skills, not directly)

## Non-Negotiable Rules

- MUST write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- MUST NOT overwrite an existing file without explicit user confirmation
- MUST NOT skip the quality gate
- MUST NOT fabricate prerequisite content
- MUST keep section IDs and naming stable across documents
- MUST display a delivery summary before asking for approval
- MUST record progress on pause so the next session can resume
- MUST use the `project-docs-quality-gates` skill with the current doc-type gate ID:
  - PRD → `gate-prd`
  - Overview → `gate-overview`
  - Use Cases → `gate-uc`
  - Functional Requirements → `gate-fr`
  - Wireframes → `gate-wireframes`
  - UX Flows → `gate-flows`
  - Roadmap → `gate-roadmap`

# Project Docs Lifecycle

## When to Use

- Any per-doc skill (`project-docs-prd`, `project-docs-overview`, `project-docs-uc`, `project-docs-fr`, `project-docs-wireframes`, `project-docs-flows`, `project-docs-roadmap`) invokes this for shared lifecycle
- Standalone use is rare — the lifecycle is meant to be a contract per-doc skills follow

## Objective

Common lifecycle pattern: every per-doc skill follows the same 4-phase process (Read Context → Create Directory → Write Document → Validate and Confirm). Per-doc skills supply the doc-type-specific content; this skill supplies the process.

## Prerequisites

- The invoking per-doc skill has loaded its required context (FR IDs, UC IDs, WF IDs as applicable)
- The user is available to confirm at Phase 4

---

## Workflow

### Phase 1: Read Context

- Read prerequisite documents listed by the per-doc skill
- If a prerequisite file does not exist, report the gap and pause
- Never fabricate content to fill missing prerequisites
- Cross-reference upstream docs for traceability IDs

### Phase 2: Create Directory

- Ensure `{{IDE_CONFIG_DIR}}specs/[project-name]/` exists
- If the directory is missing, create it
- If the target file already exists:
  - Display the existing file path and size
  - Ask the user: overwrite / merge / skip
  - Never overwrite without explicit user approval

### Phase 3: Write Document

- Use the template and structure defined by the per-doc skill
- Insert content generated from context gathered in Phase 1
- Preserve section IDs and heading anchors for cross-document links
- Invoke the `project-docs-quality-gates` skill with the gate ID for the current doc type (see Non-Negotiable Rules for the mapping)
- If the quality gate reports failures, fix them before proceeding

### Phase 4: Validate and Confirm

1. Run the quality gate one final time
2. Display a delivery summary to the user:
   - **File created**: `{{IDE_CONFIG_DIR}}specs/[project-name]/[DocType].md`
   - **Sections**: count and list of top-level sections
   - **Coverage**: key stats (user stories, requirements, screens, etc.)
   - **Traceability**: upstream document IDs referenced
3. Ask the user to choose:
   - **Approve**: document accepted, move to next step
   - **Modify**: describe changes, loop back to Phase 3
   - **Pause**: stop here, resume later

---

## Quality Gates

| Trigger | Skill | Gate ID |
|---------|-------|---------|
| After Phase 3 Write Document | `project-docs-quality-gates` | depends on doc type — see Non-Negotiable Rules |
| After Phase 4 re-validate | `project-docs-quality-gates` | same gate as Phase 3 |

A failing gate blocks progression. Fix and re-run before declaring the document ready.

---

## Error Handling

- **Prerequisite file missing**: report the gap, pause. Do NOT fabricate content.
- **Target file already exists**: ask user (overwrite / merge / skip). Default to skip.
- **Quality gate failure**: list concrete fix requests, loop back to Phase 3. Do NOT mark ready.
- **User pauses mid-flow**: record progress (current phase, partial output) so the next session can resume.
- **Invalid doc-type identifier for gate**: stop and check the mapping in Non-Negotiable Rules.

---

## Output Contract

Per invocation, the lifecycle produces:
- File: `{{IDE_CONFIG_DIR}}specs/[project-name]/[DocType].md`
- Stable section IDs and heading anchors for cross-document links
- Delivery summary displayed to user before approval
- Progress recorded on pause

This skill does NOT produce content on its own. The per-doc skill supplies the doc-type-specific content; this skill supplies the process.
