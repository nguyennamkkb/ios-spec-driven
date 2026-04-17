---
description: Create feature specification (requirements, design, tasks)
allowed-tools: Read, Write, Edit, Grep, Glob, Task
---

Load skill `spec-workflow` and follow its instructions.

Create spec for $ARGUMENTS feature.

This will create:
1. requirements.md - User stories and acceptance criteria (traced to FR/UC)
2. design.md - Technical architecture and decisions
3. tasks.md - Implementation checklist with dependencies
4. spec-state.json - Workflow state tracking

Output directory: `{{IDE_CONFIG_DIR}}specs/$ARGUMENTS/`

The workflow will read project docs to extract relevant FR/UC IDs for traceability.

## Options

- `--refine` - Modify existing specs (minor/medium/major impact routing)
- `--mode strict` - Full quality gate checks on every step
- `--mode fast` - Streamlined gates, reduced section depth