---
description: Execute feature implementation (implement, verify, refine)
agent: execution-orchestrator
---

@execution-orchestrator

Implement $ARGUMENTS feature.

This will:
1. Load spec artifacts (requirements.md, design.md, tasks.md)
2. Execute tasks in dependency order
3. Run phase gates (build, test, traceability)
4. Handle any refinement loops
5. Verify implementation against specs

Execution mode: autopilot (continuous execution)

Prerequisites:
- Spec must be complete (requirements + design + tasks approved)
- spec-state.json must show stage = approved_tasks

Output directory: {{IDE_CONFIG_DIR}}specs/$ARGUMENTS/
