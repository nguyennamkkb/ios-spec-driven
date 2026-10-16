---
name: project-docs-lifecycle
description: Follow the common lifecycle pattern for creating project documentation. Every per-doc skill references this for directory creation, file safety, and user confirmation. Use as the shared step-by-step process for PRD, Overview, Design Direction, Feature Screens, Functional Requirements, Wireframes, UX Flows, and Roadmap. Use when running the shared 4-phase process (Read Context, Create Directory, Write Document, Validate and Confirm) from any per-doc skill.
---

# Project Docs Lifecycle

Shared 4-phase process for every per-doc skill. Per-doc skills link here; no process detail is restated in per-doc skills.

## When to Use

- Any per-doc skill (`project-docs-prd`, `project-docs-design-direction`, `project-docs-feature-screens`, `project-docs-wireframes`, `project-docs-fr`, `project-docs-flows`, `project-docs-roadmap`) invokes this for its shared lifecycle.
- Standalone use is rare — this skill is a process contract, not a content producer.

## Objective

Run the common pattern every per-doc skill follows: Read Context → Create Directory → Write Document → Validate and Confirm. The invoking per-doc skill supplies the doc-type-specific content; this skill supplies the process.

## Prerequisites

- Invoking per-doc skill has loaded its required context — see that skill's Prerequisites.
- User is available to confirm at Phase 4.

## Non-Negotiable Rules

- MUST write files only under `specs/[project-name]/`
- MUST NOT overwrite an existing file without explicit user confirmation
- MUST NOT skip the Checklist
- MUST NOT fabricate prerequisite content
- MUST keep section IDs and naming stable across documents
- MUST display a delivery summary before asking for approval
- MUST record progress on pause so the next session can resume
- MUST run the `## Checklist` section at the end of each template file with the current doc-type:
  - PRD → check `skills/project-docs-prd/references/PRD.md` §Checklist
  - Overview → check `skills/project-docs-prd/references/Overview.md` §Checklist
  - Design Direction → check `skills/project-docs-design-direction/references/Design_Direction.md` §Checklist
  - Feature Screens → check `skills/project-docs-feature-screens/references/Feature_Screen.md` §Checklist
  - Functional Requirements → check `skills/project-docs-fr/references/Functional_Requirements.md` + `functional-requirements/_fr-skeleton.md` + `functional-requirements/_fr-uc-traceability.md` §Checklist
  - Wireframes → check `skills/project-docs-wireframes/references/Wireframes.md` §Checklist (covers per-domain Checklist; per-domain §A-G defined inline in `project-docs-wireframes/SKILL.md §5.2`)
  - UX Flows → check `skills/project-docs-flows/references/UX_Flows.md` + `ux-flows/_ux-flows-skeleton.md` + `ux-flows/_cross-cutting-flows.md` §Checklist
  - Roadmap → check `skills/project-docs-roadmap/references/Project_Implementation_Roadmap.md` + `roadmap/_roadmap-skeleton.md` + `roadmap/_dependency-graph.md` + `roadmap/_phase-summary.md` §Checklist
- Shared ID, traceability, and artifact rules live in `project-docs-contract` — this skill does not restate them.

## Workflow

### P1 — Read Context

- Read prerequisite documents listed by the per-doc skill.
- Missing prerequisite file → report the gap and pause; never fabricate content.
- Cross-reference upstream docs for traceability IDs.

### P2 — Create Directory

- Ensure `specs/[project-name]/` exists; create it when missing.
- Target file already exists → show path and size, ask overwrite / merge / skip. Never overwrite without explicit approval.

### P3 — Write Document

- Use the template and structure defined by the per-doc skill; preserve section IDs and heading anchors.
- Run the mapped `## Checklist` (see Non-Negotiable Rules); unchecked **[REQUIRED]** items → resolve with the user before proceeding.

### P4 — Validate and Confirm

1. Re-run the template `## Checklist` one final time — every item self-verified (unchecked = ask user, never invent).
2. Display the delivery summary: file created at `specs/[project-name]/[DocType].md`, section count and list, coverage stats, upstream IDs referenced.
3. Ask the user: **Approve** (accepted, move on) / **Modify** (describe changes, loop back to P3) / **Pause** (stop here, progress recorded for resume).
4. **On Approve — strip the self-verify Checklist block from the output file.** The Checklist is authoring material: it lives in the template and must not travel into the approved spec. Delete that block — the section whose heading contains `Checklist`, from that heading to the end of the file or to the next `##` heading (keep whatever follows it) — and replace it with one line carrying the approval date:

   `Verified: <YYYY-MM-DD> — self-checklist passed, stripped on approval`

   **Only an approved output is stripped.** Approval is the user's, recorded in the state: `design_direction.status` / `featurescreen.status = "approved"` **with `confirmed_at` set** for those two doc types (the two-key protocol — `checklists.<doc> = "complete"` alone is the skill's self-verify, not the user's approval), and `checklists.<doc> = "complete"` for the doc types that have no status key (`prd`, `overview`, `fr`, `wireframes`, `flows`, `roadmap`) — see `project-docs-workflow` §State writes. A document still `pending` in the state keeps its Checklist, even when its own `checklists.<doc>` is already complete; strip it at the approval that follows.

   Applies to every per-doc output under `specs/[project-name]/`: the master files (`PRD.md`, `Overview.md`, `Design_Direction.md`, `Feature_Screen.md`, `Wireframes.md`, `Functional_Requirements.md`, `UX_Flows.md`, `Project_Implementation_Roadmap.md`) and every per-domain file in `feature-screens/`, `wireframes/`, `functional-requirements/`, `ux-flows/`, `roadmap/`. The template keeps its Checklist — only the approved output drops it. Nothing else in the file changes: the strip deletes that one block and adds that one line.

## State writes

This skill owns no state keys. Pause progress is recorded through the orchestrator-owned fields — see `ios-project-docs` §State File and `project-docs-workflow` §State writes.

## Checklist

Pointer — run the `## Checklist` at the end of the current doc-type template (mapping in Non-Negotiable Rules above). Unchecked **[REQUIRED]** blocks P4 approval; resolve and re-run before declaring the document ready.

## Error Handling

- **Prerequisite file missing**: report the gap, pause. Do NOT fabricate content.
- **Target file already exists**: ask user (overwrite / merge / skip). Default to skip.
- **Checklist incomplete**: list concrete resolve requests, loop back to P3. Do NOT mark ready.
- **User pauses mid-flow**: record progress (current phase, partial output) so the next session can resume.
- **Invalid doc-type identifier**: stop and check the mapping in Non-Negotiable Rules.

## Output Contract

Per invocation, the lifecycle produces:

- File: `specs/[project-name]/[DocType].md`
- Stable section IDs and heading anchors for cross-document links
- Delivery summary displayed to user before approval
- Progress recorded on pause

This skill does NOT produce content on its own. The per-doc skill supplies the doc-type-specific content; this skill supplies the process.
