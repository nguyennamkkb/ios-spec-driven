---
name: project-docs-lifecycle
description: Follow the common lifecycle pattern for creating project documentation. Every per-doc skill references this for directory creation, file safety, and user confirmation. Use as the shared step-by-step process for PRD, Overview, Design Direction, Feature Screens, Functional Requirements, Wireframes, UX Flows, and Roadmap. Use when running the shared 4-phase process (Read Context, Create Directory, Write Document, Validate and Confirm) from any per-doc skill.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

- (no hard dependencies — this skill is invoked by per-doc skills, not directly)

## Non-Negotiable Rules

- MUST write files only under `specs/[project-name]/`
- MUST NOT overwrite an existing file without explicit user confirmation
- MUST NOT skip the Checklist
- MUST NOT fabricate prerequisite content
- MUST keep section IDs and naming stable across documents
- MUST display a delivery summary before asking for approval
- MUST record progress on pause so the next session can resume
- MUST run the `## Checklist` section at the end of each template file with the current doc-type:
  - PRD → check `doc-templates/PRD.md` §Checklist
  - Overview → check `doc-templates/Overview.md` §Checklist
  - Design Direction → check `doc-templates/Design_Direction.md` §Checklist
  - Feature Screens → check `doc-templates/Feature_Screen.md` §Checklist
  - Functional Requirements → check `doc-templates/Functional_Requirements.md` + `functional-requirements/_fr-skeleton.md` + `functional-requirements/_fr-uc-traceability.md` §Checklist
  - Wireframes → check `doc-templates/Wireframes.md` §Checklist (covers per-domain Checklist; per-domain §A-G defined inline in `project-docs-wireframes/SKILL.md §5.2`)
  - UX Flows → check `doc-templates/UX_Flows.md` + `ux-flows/_ux-flows-skeleton.md` + `ux-flows/_cross-cutting-flows.md` §Checklist
  - Roadmap → check `doc-templates/Project_Implementation_Roadmap.md` + `roadmap/_roadmap-skeleton.md` + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md` §Checklist

# Project Docs Lifecycle

## When to Use

- Any per-doc skill (`project-docs-prd`, `project-docs-fr`, `project-docs-wireframes`, `project-docs-flows`, `project-docs-roadmap`) invokes this for shared lifecycle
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

- Ensure `specs/[project-name]/` exists
- If the directory is missing, create it
- If the target file already exists:
  - Display the existing file path and size
  - Ask the user: overwrite / merge / skip
  - Never overwrite without explicit user approval

### Phase 3: Write Document

- Use the template and structure defined by the per-doc skill
- Insert content generated from context gathered in Phase 1
- Preserve section IDs and heading anchors for cross-document links
- Run the `## Checklist` section at the end of the corresponding template file (see Non-Negotiable Rules for the mapping)
- If the Checklist reports unchecked **[REQUIRED]** items, resolve them with the user before proceeding

### Phase 4: Validate and Confirm

1. Run the `## Checklist` section at the end of the template file one final time — every item must be self-verified (unchecked = ask user, never invent)
2. Display a delivery summary to the user:
   - **File created**: `specs/[project-name]/[DocType].md`
   - **Sections**: count and list of top-level sections
   - **Coverage**: key stats (user stories, requirements, screens, etc.)
   - **Traceability**: upstream document IDs referenced
3. Ask the user to choose:
   - **Approve**: document accepted, move to next step
   - **Modify**: describe changes, loop back to Phase 3
   - **Pause**: stop here, resume later

---

## Validation

| Trigger | Validation Source |
|---------|-------------------|
| After Phase 3 Write Document | `## Checklist` section at end of corresponding template (see Non-Negotiable Rules) |
| After Phase 4 re-validate | Same `## Checklist` section |

An incomplete Checklist holds progression. Resolve unchecked items and re-run before declaring the document ready.

---

## Error Handling

- **Prerequisite file missing**: report the gap, pause. Do NOT fabricate content.
- **Target file already exists**: ask user (overwrite / merge / skip). Default to skip.
- **Checklist incomplete**: list concrete resolve requests, loop back to Phase 3. Do NOT mark ready.
- **User pauses mid-flow**: record progress (current phase, partial output) so the next session can resume.
- **Invalid doc-type identifier**: stop and check the mapping in Non-Negotiable Rules.

---

## Output Contract

Per invocation, the lifecycle produces:
- File: `specs/[project-name]/[DocType].md`
- Stable section IDs and heading anchors for cross-document links
- Delivery summary displayed to user before approval
- Progress recorded on pause

This skill does NOT produce content on its own. The per-doc skill supplies the doc-type-specific content; this skill supplies the process.
