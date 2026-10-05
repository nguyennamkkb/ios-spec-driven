---
name: spec-workflow
description:
  Orchestrate the creation of complete feature specifications (requirements → design → tasks) with approval gates and state tracking. Primary entry point for feature-level spec workflow. Use when creating a complete feature specification with approval gates and state tracking.
---

# PREREQUISITES (read in order before starting)

Before executing this workflow, you MUST load these prerequisites in order:

1. `{{IDE_CONFIG_DIR}}doc-templates/spec-requirements.md` — Requirements template
2. `{{IDE_CONFIG_DIR}}doc-templates/spec-design.md` — Design template
3. `{{IDE_CONFIG_DIR}}doc-templates/spec-tasks.md` — Tasks template
4. Invoke the `spec-requirements` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-requirements/SKILL.md` instead) — Requirements creation skill
5. Invoke the `spec-design` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-design/SKILL.md` instead) — Design creation skill
6. Invoke the `spec-tasks` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-tasks/SKILL.md` instead) — Tasks creation skill
7. Invoke the `spec-quality-gates` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-quality-gates/SKILL.md` instead) — Quality gate skill

Only after loading all 7 prerequisites above, proceed with the workflow below.

## Non-Negotiable Rules

- MUST write files only under `specs/[feature-name]/`
- MUST NOT skip a stage without user approval
- MUST NOT proceed past a failing quality gate
- MUST NOT overwrite an existing file without user confirmation
- MUST NOT fabricate FR/UC source references — extract them from actual project docs
- MUST invoke per-spec skills for spec creation, never inline the content here
- MUST invoke `spec-quality-gates` for validation, never inline the checks here
- MUST pause for user confirmation between stages
- MUST maintain `spec-state.json` accuracy at all times
- MUST ensure every AC is traceable back to source FR/UC

# Spec Workflow

## When to Use

- User invokes the `ios-spec` skill with `[feature-name]` to start a new feature spec
- User invokes the `ios-spec` skill with `[feature-name] --refine` to update an existing spec
- All three spec files (requirements, design, tasks) need to be created with approval gates

## Objective

Orchestrate the creation of complete feature specifications (requirements → design → tasks) with approval gates and state tracking. Delegate spec creation to per-spec skills.

## Prerequisites

- Project docs exist at `specs/[project-name]/`:
  - `PRD.md` (for evidence citations + UC-XXX IDs from §5 Product Truth)
  - `Functional_Requirements.md` (for FR-XXX IDs)
- `specs/[feature-name]/` does not exist yet OR only contains files for the current stage

---

## Spec Chain

Each step produces one file. Steps must run in order because downstream specs depend on upstream ones.

| Step | Document | Per-spec skill | Quality gate | Depends on | Template |
|------|----------|---------------|--------------|-----------|----------|
| 1 | requirements.md | spec-requirements | gate-requirements | project docs (FR, UC) | spec-requirements.md |
| 2 | design.md | spec-design | gate-design | requirements.md | spec-design.md |
| 3 | tasks.md | spec-tasks | gate-tasks | requirements.md, design.md | spec-tasks.md |

Templates live in `{{IDE_CONFIG_DIR}}doc-templates/`.

All output files go to `specs/[feature-name]/`.

---

## State Machine

```text
draft_requirements
  → approved_requirements
  → draft_design
  → approved_design
  → draft_tasks
  → approved_tasks
  → executing
  → blocked | done
```

Rules:
- Never skip stages
- Never execute before `approved_tasks`
- Major change during execution returns stage to `draft`
- Track state in `spec-state.json`

---

## Workflow

### Step 1: Requirements

Read project documentation:
- `specs/[project-name]/PRD.md` (for evidence + UC-XXX IDs from §5)
- `specs/[project-name]/Functional_Requirements.md` (for FR-XXX IDs)

Extract FR-XXX and UC-XXX IDs relevant to [feature-name].

Invoke `spec-requirements` skill to create `requirements.md`.

### Step 2: Design (after requirements approved)

Verify `spec-state.json` has `stage = approved_requirements`.

Invoke `spec-design` skill to create `design.md` from approved requirements.

### Step 3: Tasks (after design approved)

Verify `spec-state.json` has `stage = approved_design`.

Invoke `spec-tasks` skill to create `tasks.md` from approved design.

### Step 4: Per-Step Execution Protocol

For each step in the chain:

1. **Check prerequisites**: verify upstream spec files exist and are approved
2. **Read project context**: extract FR-XXX and UC-XXX IDs relevant to this feature from project docs
3. **Invoke per-spec skill**: use the skill listed in the chain table
4. **Run quality gate**: use `spec-quality-gates` with the gate for this step
5. **Gate decision**:
   - Pass: ask user to confirm before proceeding
   - Fail: report blockers, require fixes, loop back
6. **User confirmation**: pause after each spec and ask:
   - **Approve**: proceed to next step
   - **Modify**: revise current spec, re-run quality gate
   - **Pause**: stop workflow, record progress

---

## Quality Gates

| Step | Gate | Skill | Pass Criteria |
|------|------|-------|---------------|
| Requirements | `gate-requirements` | `spec-quality-gates` | All ACs traceable to source FR/UC, Evidence References present |
| Design | `gate-design` | `spec-quality-gates` | AC Coverage = 100% of requirements ACs |
| Tasks | `gate-tasks` | `spec-quality-gates` | Every task references AC and design section |

A failing gate MUST block progression to the next step.

---

## Error Handling / Resume Protocol

### Resume (re-entering an interrupted workflow)

1. Read `spec-state.json` to determine current stage
2. Check which spec files already exist
3. Re-enter at the first incomplete stage
4. Verify existing files pass quality gates before skipping
5. If a file fails quality gate: offer to fix or recreate

### Spec Refinement (mid-run changes)

When the user requests changes to an existing spec:
- **Minor changes** (wording, AC clarifications): invoke `spec-refine` skill with `impact = minor`
- **Medium changes** (flow adjustments, component updates): invoke `spec-refine` skill with `impact = medium`
- **Major changes** (requirement scope changes, MVP reshuffle): invoke `spec-refine` skill with `impact = major`

### Blockers

A failing quality gate, missing upstream spec, or ambiguous user reply pauses autopilot. Surface the blocker with rationale; never guess.

---

## Output Contract

After all three specs are approved, present completion summary:

```text
✅ Feature spec complete for [feature-name]:

1. ✅ requirements.md
   - User stories: N
   - Acceptance criteria: M

2. ✅ design.md
   - Architecture decisions: X
   - Components: Y

3. ✅ tasks.md
   - Total tasks: Z
   - Dependencies mapped

Ready for implementation!

Options:
1. Start implementation → the `ios-execute` skill with `[feature-name]`
2. Make changes → the `ios-spec` skill with `[feature-name] --refine`
3. Switch to autopilot mode for execution
```

Update `spec-state.json`: `stage = approved_tasks`.
