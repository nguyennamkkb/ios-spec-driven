---
description: Execute feature implementation (implement, verify, refine)
---

Use the execution-workflow skill to implement the `$ARGUMENTS` feature.

This will:
1. Load spec artifacts (requirements.md, design.md, tasks.md)
2. Execute tasks in dependency order using execution-implement skill
3. Run phase gates (build, test, traceability, AC coverage, integration) using execution-quality-gates skill
4. Handle any refinement loops using spec-refine skill
5. Verify implementation against specs using execution-verify skill

Prerequisites:
- Spec must be complete (requirements + design + tasks approved)
- spec-state.json must show stage = approved_tasks

Execution mode: autopilot (continuous execution by default)

Output directory: {{IDE_CONFIG_DIR}}specs/$ARGUMENTS/