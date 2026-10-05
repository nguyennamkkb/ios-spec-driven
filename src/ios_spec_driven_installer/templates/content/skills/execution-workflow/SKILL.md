---
name: execution-workflow
description: Orchestrate implementation of approved feature specs. Primary entry point for execution workflow including implementation, verification, and refinement. Use when implementing an approved feature spec with phase gates and refinement loops.
---

# PREREQUISITES (read in order before starting)

Before executing this workflow, invoke these skills and read these files in order:

1. Invoke the `execution-implement` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/execution-implement/SKILL.md` instead) — Task implementation skill
2. Invoke the `execution-quality-gates` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/execution-quality-gates/SKILL.md` instead) — Phase gate checks
3. Invoke the `execution-verify` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/execution-verify/SKILL.md` instead) — Final verification
4. Invoke the `spec-refine` skill (if your harness has no skill invocation, read `{{IDE_CONFIG_DIR}}skills/spec-refine/SKILL.md` instead) — Error recovery / refinement
5. `specs/[feature-name]/requirements.md` — Feature requirements
6. `specs/[feature-name]/design.md` — Technical design
7. `specs/[feature-name]/tasks.md` — Task registry

Only after loading all 7 prerequisites above, proceed with the workflow below.

## Non-Negotiable Rules

- MUST validate `spec-state.json` (`stage = approved_tasks`) before starting
- MUST run phase gates at every checkpoint
- MUST invoke `execution-verify` after all tasks complete — never skip verification
- MUST update task status in `tasks.md` after every task
- MUST handle spec refinement via `spec-refine` skill — never inline fixes
- MUST NOT auto-start execution from ambiguous user replies
- MUST NOT bypass build, test, or traceability gates at checkpoints
- MUST NOT skip a task in `tasks.md` or reorder based on architectural preference
- MUST stop autopilot on first blocker, phase gate failure, or declaration collision
- MUST track every refinement cycle in `spec-state.json` for audit trail

# Execution Workflow

## When to Use

- `requirements.md`, `design.md`, and `tasks.md` are all approved (`stage = approved_tasks`)
- Ready to implement the feature
- User wants structured execution with checkpoints (autopilot or manual)

## Objective

Orchestrate the implementation of approved feature specifications with support for autopilot/manual modes, phase gates, and refinement loops.

## Prerequisites

- `specs/[feature-name]/spec-state.json` shows `stage = approved_tasks`
- `requirements.md`, `design.md`, `tasks.md` all exist and pass quality gates
- Project structure exists per `Project_Implementation_Roadmap.md`
- XcodeBuildMCP preflight passes (`discover_projs`, `list_schemes`)

---

## Workflow

### Step 1: Validation

Load and validate spec readiness:
1. Read `specs/[feature-name]/spec-state.json`
2. Verify `stage = approved_tasks`
3. Confirm `requirements.md`, `design.md`, `tasks.md` all exist
4. If any check fails, stop and direct user to the `ios-spec` skill

### Step 2: Load Context

Read all spec artifacts:
- `requirements.md` — source of truth for ACs
- `design.md` — technical approach and architecture
- `tasks.md` — task registry, dependency matrix, phase gates

### Step 3: Determine Execution Mode

Ask user (if not already set in spec-state):
```
Execution mode:
1. **Autopilot** — Execute continuously until completion or blocker
2. **Manual** — Stop after each task for review
```
Update spec-state with selected mode.

### Step 4: Execute Tasks

For each task in dependency order:

1. Invoke `execution-implement` skill for the task
2. Update task status to `done` or `blocked`
3. Check for phase gate after each completed phase
4. In manual mode: pause after each task for user confirmation
5. In autopilot mode: continue until phase gate or blocker

**Phase Gate Protocol** (after completing all tasks in a phase):
1. Build gate: Xcode build passes with no errors
2. Test gate: Unit tests pass
3. Traceability gate: All ACs have implementation
4. AC Coverage gate: All ACs from requirements appear in design
5. Integration gate: Feature integrates with existing code

If any gate fails: stop autopilot, report issues, offer fix options.

### Step 5: Handle Refinement (if needed)

If implementation reveals spec issues:
1. Pause execution
2. Offer options:
   - Refine spec now (use `spec-refine` skill)
   - Continue with workaround
   - Pause and review
3. If refining: invoke `spec-refine` skill, reload updated artifacts
4. Resume from first impacted checkpoint

### Step 6: Verification

After all tasks complete, invoke `execution-verify` skill:
- Completeness: All requirements/tasks implemented
- Correctness: Build passes, tests pass, ACs satisfied
- Coherence: Architecture matches design, naming consistent

### Step 7: Finalize

Update `spec-state.json`: `stage = done`

### Step 8: Integration with Other Workflows

```
the `ios-spec` skill completes spec creation →
  Handoff to execution-workflow →
    User confirms mode → execution begins
```

```
the `ios-project-docs` skill creates roadmap →
  the `ios-spec` skill creates spec for a feature →
    the `ios-execute` skill implements the feature
```

---

## Quality Gates

| Phase | Gate | Skill | Pass Criteria |
|-------|------|-------|---------------|
| Per-task | task-scoped checks | `execution-quality-gates` | build pass, declaration check pass, DSS tokens referenced (UI tasks) |
| Per-phase | phase gate | `execution-quality-gates` | build, test, traceability, AC coverage, integration |
| Final | verification | `execution-verify` | completeness, correctness, coherence |

A failing gate stops autopilot and offers fix options. Manual mode requires explicit continue.

---

## Error Handling

### Build failures
- Up to 3 direct fix attempts
- After attempt 3 fails: mark task `blocked`, request user decision

### Spec mismatches
- Stop execution
- Offer refinement workflow via `spec-refine` skill
- Never inline spec changes

### Blocked tasks
- Escalate to user with full context (build log, declaration check, references)
- Pause autopilot; wait for user decision

### Mid-run spec changes
1. Pause autopilot immediately
2. Update `spec-state.json` to appropriate draft stage
3. Regenerate affected docs/tasks
4. Resume from first impacted checkpoint

### State Management
- Maintain accurate `spec-state.json` throughout
- Track which tasks are `done`/`in-progress`/`blocked`
- Record refinement cycles for audit trail

---

## Output Contract

After all tasks complete, present summary:

```
✅ Feature implementation complete: [feature-name]

### Implementation Summary
- Tasks completed: N/M
- Phase gates passed: X
- Refinement cycles: Y
- Verification: ✅ PASSED

### Artifacts
- Code changes: [list key files]
- Tests added: [list test files]
- Spec updates: [if any refinement occurred]

### Options:
1. Start next feature → the `ios-spec` skill
2. Review changes → the `ios-execute` skill with `verify [feature-name]`
```

Update `spec-state.json`: `stage = done`.
