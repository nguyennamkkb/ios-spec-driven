---
name: spec-refine
description: Apply changes to existing specs by impact level. Routes minor updates to patch path and medium/major updates to partial or full regeneration. Use when modifying existing requirements, design, or tasks.
---

# Required Skills & Files

Before executing this skill, invoke the required skill below:

1. Invoke the `spec-creation-contract` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-creation-contract/SKILL.md` instead) — Spec workflow contract (stage model, refinement routing)

## Non-Negotiable Rules

- MUST classify impact (minor/medium/major) BEFORE applying any change.
- MUST present routing decision + rationale to user before proceeding.
- MUST obtain explicit user confirmation before any path is executed.
- MUST NOT apply direct file edits in the routing phase.
- MUST keep existing heading hierarchy when applying patches.
- MUST keep existing ID conventions (US-*, AC-*, task IDs) — never renumber.
- MUST NOT remove task registry, dependency matrix, or traceability matrix sections.
- MUST NOT introduce placeholders in final output.
- MUST re-check references (AC/design/task IDs) for consistency after patching.
- When regenerating, MUST preserve IDs from the current spec that remain valid.
- When regenerating, MUST update `spec-state.json` to the appropriate draft stage.
- When regenerating, MUST follow per-spec skill quality gates for regenerated files.
- Write files only under `specs/[feature-name]/`.

# Refine Spec

## When to Use

- User invokes the `ios-spec` skill with `[feature-name] --refine`
- Existing feature spec has approved `requirements.md`, `design.md`, `tasks.md`
- User requests a change to one or more of those files

## Objective

Receive change requests for existing feature specs, classify impact, and route to the correct refinement path.

## Prerequisites

Feature folder: `specs/[feature-name]/`

Required files:
- `requirements.md`
- `design.md`
- `tasks.md`

If any required file is missing, stop and instruct user to create missing specs first.

---

## Workflow

### Step 1: Read all three spec files

Read `requirements.md`, `design.md`, `tasks.md` to understand current state.

### Step 2: Classify impact

Apply the routing table below to determine the change scope.

### Step 3: Present routing decision + rationale

Show the user the impact level, the selected path, the rationale, and the list of files expected to change. NEVER apply edits in this phase.

### Step 4: Ask explicit confirmation

Use the Confirmation Prompt (below) and wait for explicit user response.

### Step 5: Run selected path

- **Minor**: apply minimal edits directly. Preserve format, IDs, heading hierarchy.
- **Medium**: regenerate `design.md` and `tasks.md` via `spec-design` and `spec-tasks` skills.
- **Major**: regenerate all three via `spec-requirements`, `spec-design`, `spec-tasks` skills.

### Step 6: Summarize what changed and what remains

After completion, present: impact level, path taken, files modified, whether execution was started or stopped, next steps.

---

## Impact Classification

### Minor (Patch Path)
Use when ALL are true:
- Wording or acceptance-criteria clarifications
- No architecture/module boundary changes
- No major checkpoint/dependency reshaping

Action: Apply minimal edits directly, preserving format, IDs, and heading hierarchy.

### Medium (Partial Regenerate Path)
Use when design or task structure changes materially:
- Feature flow adjustments
- Component/interface updates
- Checkpoint/dependency updates

Action: Confirm plan with user, then regenerate `design.md` and `tasks.md`.

### Major (Full Regenerate Path)
Use when requirement scope changes:
- New/removed requirement families
- MVP priority reshuffle
- Broad behavior changes across docs

Action: Confirm plan with user, then regenerate all three: `requirements.md`, `design.md`, `tasks.md`.

---

## Confirmation Prompt

```text
Refinement impact: [minor|medium|major]

Recommended path:
- minor: Apply patch directly
- medium: Regenerate design.md + tasks.md
- major: Regenerate all specs (requirements + design + tasks)

Proceed with this path?
1) Yes, proceed
2) Choose different path
3) Stop
```

---

## Minor Patch Rules

When applying minor changes:
- Keep existing heading hierarchy
- Keep existing ID conventions (US-*, AC-*, task IDs)
- Do not remove task registry, dependency matrix, or traceability matrix sections
- Do not introduce placeholders in final output
- Re-check references (AC/design/task IDs) for consistency after patching

---

## Partial/Major Regeneration Rules

When regenerating specs:
1. Preserve IDs from the current spec that remain valid
2. Update `spec-state.json` to the appropriate draft stage
3. Follow the per-spec skill quality gates for regenerated files
4. Present delivery summary after regeneration

---

## Quality Gates

Per-regenerated-file gate (Medium/Major paths):
| File | Gate | Skill |
|------|------|-------|
| `requirements.md` | `gate-requirements` | `spec-quality-gates` |
| `design.md` | `gate-design` | `spec-quality-gates` |
| `tasks.md` | `gate-tasks` | `spec-quality-gates` |

Minor path: no gate re-run unless the patch touched IDs or AC coverage.

---

## Error Handling

- **Missing spec files**: stop. Direct user to create missing specs first.
- **Ambiguous impact**: ask the user. Do not guess between minor/medium/major.
- **User declines confirmation**: stop cleanly. Do not modify files.
- **Patch breaks ID references** (e.g., AC-XXX.Y no longer exists): revert and ask user to refine.
- **Regeneration fails gate**: revise via the per-spec skill, re-run gate.

---

## Output Contract

Always provide:
- Impact level classified (minor/medium/major)
- Selected path and rationale
- Files expected to change
- Whether execution was started or stopped
- Updated `spec-state.json` if regeneration occurred (reset to appropriate draft stage)

`spec-state.json` stage updates by path:
- **Minor**: stage unchanged
- **Medium**: stage → `draft_design` then `approved_design` → `draft_tasks` then `approved_tasks`
- **Major**: stage → `draft_requirements` then through full chain to `approved_tasks`
