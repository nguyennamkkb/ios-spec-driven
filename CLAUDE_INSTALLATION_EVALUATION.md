# Claude Code CLI - Subagents & Skills Installation Evaluation

## Overview

This document evaluates the `.claude/` directory structure in the project-test repository against the official Claude Code subagent and skill specifications.

**Reference:** https://code.claude.com/docs/en/sub-agents

---

## 1. Directory Structure Evaluation

### Current Structure

```
.claude/
├── agents/                    # ✅ Correct location for project subagents
│   ├── spec-orchestrator.md
│   ├── spec-creator-design.md
│   ├── spec-creator-requirements.md
│   ├── spec-creator-tasks.md
│   ├── spec-uiux-analyzer.md
│   ├── spec-refiner-impact.md
│   ├── spec-refiner-patch.md
│   ├── executor-implement.md
│   ├── executor-verify.md
│   ├── executor-quick.md
│   ├── execution-orchestrator.md
│   ├── project-docs-orchestrator.md
│   ├── project-docs-prd-creator.md
│   ├── project-docs-overview-creator.md
│   ├── project-docs-uc-creator.md
│   ├── project-docs-fr-creator.md
│   ├── project-docs-wireframes-creator.md
│   ├── project-docs-flows-creator.md
│   └── project-docs-review.md
├── skills/                    # ✅ Correct location for project skills
│   ├── ios-components/
│   ├── ios-architecture/
│   ├── ios-ui-ux/
│   ├── ios-debug/
│   ├── mcp-xcode/
│   ├── mcp-figma/
│   ├── spec-creation-contract/
│   ├── dev-spec-driven/
│   ├── execution-contract/
│   ├── project-docs-contract/
│   ├── quality-gate-prd/
│   ├── quality-gate-overview/
│   ├── quality-gate-use-cases/
│   ├── quality-gate-functional-requirements/
│   ├── quality-gate-wireframes/
│   ├── quality-gate-ux-flows/
│   └── uiux-analysis-contract/
├── settings.json              # ✅ Configuration file
├── settings.local.json        # ✅ Local overrides
├── hooks/                    # ✅ Custom hooks
│   └── update_task_status.py
├── scripts/                  # ✅ Validation scripts
│   ├── validate_traceability.py
│   └── validate_agent_compatibility.py
└── shared/                  # ✅ Shared resources
    ├── AGENT_COMPATIBILITY_CHECKLIST.md
    ├── PARALLEL_EXECUTION_GUIDE.md
    ├── PBT_GUIDE.md
    ├── COMPONENT_FORMAT.md
    ├── SPEC_WORKFLOW_GUIDE.md
    └── Styles/
```

### Structure Assessment: ✅ PASS

- Agents correctly located in `.claude/agents/`
- Skills correctly located in `.claude/skills/`
- Configuration in `settings.json`
- Proper separation of concerns

---

## 2. Agent Configuration Issues

### Issue 1: Skills Format - Comma-Separated vs YAML Array ❌

**Problem:** Skills are specified as comma-separated strings instead of YAML arrays.

**Incorrect (Current):**
```yaml
skills: spec-flow, ios-architecture
```

**Correct Format:**
```yaml
skills:
  - spec-flow
  - ios-architecture
```

**Files Affected:**

| File | Current Value | Correct Value |
|---|---|---|
| `spec-creator-design.md` | `skills: spec-flow, ios-architecture` | `skills:\n  - spec-creation-contract\n  - ios-architecture` |
| `project-docs-uc-creator.md` | `skills: project-docs-flow, project-docs-use-cases` | `skills:\n  - project-docs-contract\n  - quality-gate-use-cases` |
| `project-docs-overview-creator.md` | `skills: project-docs-flow, ios-architecture, project-docs-overview` | `skills:\n  - project-docs-contract\n  - ios-architecture` |
| `spec-refiner-patch.md` | `skills: spec-flow` | `skills:\n  - spec-creation-contract` |
| `spec-refiner-impact.md` | `skills: spec-flow` | `skills:\n  - spec-creation-contract` |
| `project-docs-prd-creator.md` | `skills: project-docs-prd-quality` | `skills:\n  - project-docs-contract\n  - quality-gate-prd` |
| `spec-creator-tasks.md` | `skills: spec-flow` | `skills:\n  - spec-creation-contract` |
| `spec-creator-requirements.md` | `skills: spec-flow` | `skills:\n  - spec-creation-contract` |
| `executor-quick.md` | `skills: spec-flow, ios-architecture, ios-components, ios-ui-ux, mcp-xcode, mcp-figma` | `skills:\n  - spec-creation-contract\n  - ios-architecture\n  - ios-components\n  - ios-ui-ux\n  - mcp-xcode\n  - mcp-figma` |
| `project-docs-fr-creator.md` | `skills: project-docs-flow, ios-architecture, project-docs-functional-requirements` | `skills:\n  - project-docs-contract\n  - ios-architecture\n  - quality-gate-functional-requirements` |
| `project-docs-wireframes-creator.md` | `skills: project-docs-flow, ios-ui-ux, ios-components, project-docs-wireframes` | `skills:\n  - project-docs-contract\n  - ios-ui-ux\n  - ios-components\n  - quality-gate-wireframes` |
| `executor-implement.md` | `skills: spec-flow, ios-architecture, ios-components, ios-ui-ux, mcp-xcode, mcp-figma` | `skills:\n  - spec-creation-contract\n  - ios-architecture\n  - ios-components\n  - ios-ui-ux\n  - mcp-xcode\n  - mcp-figma` |
| `project-docs-orchestrator.md` | `skills: project-docs-flow, project-docs-prd-quality` | `skills:\n  - project-docs-contract\n  - quality-gate-prd` |
| `project-docs-review.md` | `skills: project-docs-flow` | `skills:\n  - project-docs-contract` |
| `project-docs-flows-creator.md` | `skills: project-docs-flow, ios-ui-ux, project-docs-ux-flows` | `skills:\n  - project-docs-contract\n  - ios-ui-ux\n  - quality-gate-ux-flows` |

---

### Issue 2: Non-Existent Skill References ❌

**Problem:** Agents reference skills that do not exist in the `.claude/skills/` directory.

**Non-Existent Skills:**

| Referenced Skill | Status | Recommended Fix |
|---|---|---|
| `spec-flow` | ❌ Not found | Replace with `spec-creation-contract` |
| `project-docs-flow` | ❌ Not found | Replace with `project-docs-contract` |
| `project-docs-use-cases` | ❌ Not found | Replace with `quality-gate-use-cases` |
| `project-docs-overview` | ❌ Not found | Remove reference |
| `project-docs-prd-quality` | ❌ Not found | Replace with `quality-gate-prd` |
| `project-docs-functional-requirements` | ❌ Not found | Replace with `quality-gate-functional-requirements` |
| `project-docs-wireframes` | ❌ Not found | Replace with `quality-gate-wireframes` |
| `project-docs-ux-flows` | ❌ Not found | Replace with `quality-gate-ux-flows` |

---

### Issue 3: Non-Standard Frontmatter Fields ⚠️

**Problem:** One agent uses a non-standard field.

| File | Field | Issue |
|---|---|---|
| `execution-orchestrator.md` | `mode: primary` | Not a valid subagent field per documentation |

**Valid Fields:**
- `name` (required)
- `description` (required)
- `tools`
- `disallowedTools`
- `model`
- `permissionMode`
- `maxTurns`
- `skills`
- `mcpServers`
- `hooks`
- `memory`
- `background`
- `isolation`

---

## 3. Skills Format Evaluation

### Skills: ✅ CORRECT

Skills do NOT require YAML frontmatter. They are defined as plain Markdown files with `SKILL.md` naming convention.

**Correct Structure:**
```
.claude/skills/<skill-name>/SKILL.md
```

All skills in the project follow this pattern correctly.

---

## 4. Settings.json Evaluation

### Current Configuration: ⚠️ PARTIAL

```json
{
  "hooks": {
    "PostToolUse": [...],
    "Stop": [...]
  }
}
```

**Observations:**
- Hooks are properly configured
- No explicit agent definitions (agents are auto-loaded from `.claude/agents/`)
- No custom permission rules defined

---

## 5. Resolution Guide

### Fix 1: Update Skills Format (YAML Array)

```bash
# For each affected agent file, change:
# FROM:
skills: spec-flow, ios-architecture

# TO:
skills:
  - spec-creation-contract
  - ios-architecture
```

### Fix 2: Update Non-Existent Skill References

Create a mapping table and update all references:

| Old Reference | New Reference |
|---|---|
| `spec-flow` | `spec-creation-contract` |
| `project-docs-flow` | `project-docs-contract` |
| `project-docs-use-cases` | `quality-gate-use-cases` |
| `project-docs-prd-quality` | `quality-gate-prd` |
| `project-docs-functional-requirements` | `quality-gate-functional-requirements` |
| `project-docs-wireframes` | `quality-gate-wireframes` |
| `project-docs-ux-flows` | `quality-gate-ux-flows` |

### Fix 3: Remove Non-Standard Fields

Remove `mode: primary` from `execution-orchestrator.md`.

---

## 6. Summary

| Category | Status | Count |
|---|---|---|
| Directory Structure | ✅ PASS | - |
| Agent YAML Format | ❌ FAIL | 15 files |
| Non-existent Skills | ❌ FAIL | 8 skills |
| Non-standard Fields | ⚠️ WARNING | 1 file |
| Skills Format | ✅ PASS | All correct |
| Settings.json | ✅ PASS | Valid |

---

## 7. Next Steps

1. **Fix skills format** in 15 agent files
2. **Update skill references** to use existing skills
3. **Remove non-standard field** from execution-orchestrator.md
4. **Verify** using the validation script at `.claude/scripts/validate_agent_compatibility.py`

---

*Generated: 2026-03-08*
*Reference: https://code.claude.com/docs/en/sub-agents*
