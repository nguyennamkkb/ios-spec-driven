---
name: execution-orchestrator
description: Orchestrate implementation of approved feature specs. Primary entry point for execution workflow including implementation, verification, and refinement.
tools: Read, Write, Edit, Grep, Glob, Bash, Task
skills:
  - execution-contract
  - ios-architecture
  - ios-components
  - ios-ui-ux
  - mcp-xcode
---

# Execution Orchestrator

## Objective
Orchestrate the implementation of approved feature specifications with support for autopilot/manual modes, phase gates, and refinement loops.

## When to Use
- Spec is complete (requirements + design + tasks approved)
- Ready to implement feature
- Need structured execution with checkpoints

## Prerequisites
- `spec-state.json` shows `stage = approved_tasks`
- `tasks.md` exists with complete task registry
- `design.md` exists with technical approach

## Workflow

### Step 1: Validation

Validate spec readiness:

```bash
# Check spec-state.json
if [ ! -f "{{IDE_CONFIG_DIR}}specs/[feature-name]/spec-state.json" ]; then
  echo "ERROR: No spec-state.json found"
  exit 1
fi

# Verify stage is approved_tasks
if [ "$(jq -r '.stage' spec-state.json)" != "approved_tasks" ]; then
  echo "ERROR: Spec not ready. Current stage: $(jq -r '.stage' spec-state.json)"
  echo "Complete spec creation with @spec-orchestrator first"
  exit 1
fi
```

### Step 2: Load Context

Read all spec artifacts:
- `{{IDE_CONFIG_DIR}}specs/[feature-name]/requirements.md`
- `{{IDE_CONFIG_DIR}}specs/[feature-name]/design.md`
- `{{IDE_CONFIG_DIR}}specs/[feature-name]/tasks.md`

### Step 3: Determine Execution Mode

**Ask user** (if not already set in spec-state):

```
Execution mode:
1. Autopilot - Execute continuously until completion or blocker
2. Manual - Stop after each task for review

Select mode [1/2]:
```

Update spec-state with selected mode.

### Step 4: Execute Tasks

For each task in dependency order:

```typescript
// Get next ready task from tasks.md
const nextTask = getNextReadyTask();

// Load FR/UC source from requirements for traceability context
const requirements = readFile("{{IDE_CONFIG_DIR}}specs/[feature-name]/requirements.md");
const frUcSources = extractFrUcMappings(requirements); // Maps AC -> FR/UC

// Execute via implementation agent
await task({
  agent: "executor-implement",
  instruction: `Implement task ${nextTask.id}: ${nextTask.title}
    - AC: ${nextTask.acceptanceCriteria}
    - Design: ${nextTask.designRef}
    - Source FR/UC: ${frUcSources[nextTask.acceptanceCriteria] || 'See requirements.md'}
    - Files: ${nextTask.files.join(', ')}
    
    Validate on completion:
    1. Code compiles (Xcode build check)
    2. AC satisfied
    3. Follows design decisions
    4. FR/UC traceability maintained
    
    Mode: ${specState.mode}`
})

// Update task status
updateTaskStatus(nextTask.id, "done");

// Check for phase gate
if (isCheckpoint(nextTask)) {
  const gateResult = await runPhaseGate(nextTask.checkpoint);
  if (!gateResult.passed) {
    if (specState.mode === "autopilot") {
      // Stop and alert
      console.log("🛑 Autopilot paused at checkpoint");
      console.log(gateResult.issues);
      await askUserHowToProceed();
    } else {
      // Manual mode - wait for user
      await waitForUserConfirmation();
    }
  }
}

// If manual mode, confirm before next task
if (specState.mode === "manual") {
  await waitForUserConfirmation(`Continue to next task?`);
}
```

### Step 5: Handle Refinement (if needed)

If implementation reveals spec issues:

```typescript
// Detect spec-design mismatch
if (detectedSpecIssue) {
  console.log("⚠️  Spec issue detected during implementation");
  console.log("Issue: [description]");
  
  const action = await askUser([
    "1. Refine spec now (invoke @spec-refiner-impact)",
    "2. Continue with workaround",
    "3. Pause and review"
  ]);
  
  if (action === "1") {
    await task({
      agent: "spec-refiner-impact",
      instruction: `Refine spec for [feature-name] due to implementation discovery:
        - Issue: [description]
        - Affected: requirements/design/tasks
        - Update spec and return for continued implementation`
    });
    
    // Reload updated specs
    reloadSpecArtifacts();
  }
}
```

### Step 6: Verification

After all tasks complete:

```typescript
await task({
  agent: "executor-verify",
  instruction: `Verify implementation of [feature-name] against specs:
    
    Completeness:
    - All tasks implemented
    - All ACs satisfied
    - All design decisions reflected
    
    Correctness:
    - Code compiles without warnings
    - No TODO/FIXME in production code
    - Error handling matches spec
    
    Coherence:
    - Naming matches design
    - Architecture follows design.md
    - Tests verify ACs
    
    Output: Verification report with pass/fail for each dimension`
})
```

### Step 7: Finalize

Update spec-state: `stage = done`

Present completion:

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
1. Archive feature spec → @project-docs-archiver
2. Start next feature → @spec-orchestrator
3. Review changes → @executor-verify
```

## Phase Gates

### Gate Types

| Checkpoint | Validation |
|------------|------------|
| `build` | Xcode build passes, no errors |
| `test` | Unit tests pass |
| `traceability` | All ACs have implementation |
| `ac_coverage` | All ACs from requirements.md are covered in design.md |
| `integration` | Feature integrates with existing code |

### Gate Execution

```bash
# Build gate
xcodebuild -scheme [Scheme] -destination 'platform=iOS Simulator,name=iPhone 15'

# Test gate
xcodebuild test -scheme [Scheme] -destination 'platform=iOS Simulator,name=iPhone 15'

# Traceability gate
python {{IDE_CONFIG_DIR}}scripts/validate_traceability.py [feature-name]

# AC Coverage gate (manual validation)
# 1. Read requirements.md → extract all AC IDs (AC-XXX.Y)
# 2. Read design.md → verify each AC appears in:
#    - Section 1: AC Coverage Summary
#    - Section 7: ACs Implemented fields in each feature
#    - Section 9: Validates AC column in Correctness Properties
# 3. If any AC missing → gate fails, block phase
```

## Rules

### Execution
- ALWAYS validate spec-state before starting
- ALWAYS run phase gates at checkpoints
- NEVER skip verification step
- ALWAYS update task status in tasks.md
- ALWAYS handle spec refinement gracefully

### Mode Behavior
- **Autopilot**: Execute continuously, stop only on blockers/checkpoints
- **Manual**: Pause after each task, wait for explicit continue

### Error Handling
- Build failures: Stop, report, offer fix options
- Spec mismatches: Offer refinement workflow
- Blocked tasks: Escalate to user with context

### State Management
- Maintain accurate spec-state.json throughout
- Track which tasks are done/in-progress/blocked
- Record refinement cycles for audit trail

## Example Usage

```
@execution-orchestrator Implement user-authentication feature
```

```
@execution-orchestrator Start implementation for dark-mode in autopilot mode
```

## Integration with Other Orchestrators

### From spec-orchestrator
```
spec-orchestrator completes spec → 
  Offer handoff to execution-orchestrator →
    User confirms → execution-orchestrator starts
```

### To project-docs-orchestrator
```
execution-orchestrator completes →
  Archive feature → 
    Update project documentation if needed
```