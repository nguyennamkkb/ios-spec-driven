---
description: Execute the architectural blueprint under `/q-plan/` and deliver production-ready code that follows it strictly.
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# COMMAND: Quick Implementation

Implement `$ARGUMENTS` by executing the architectural blueprint previously written under `/q-plan/`.

## Prerequisites
- A blueprint file exists under `/q-plan/`. If not → tell the user to run `/quick-plan <feature>` first.

## Options
- `[yyyy-MM-dd]-[short-feature-name]-plan.md` (or absolute path): target a specific blueprint
- `--all`: execute every approved blueprint in `/q-plan/` in lexical order
- `--mode autopilot` (default): continuous execution, pause only on hard blockers
- `--mode step-by-step`: pause after each file for user confirmation

## Workflow
1. Resolve the target blueprint from `$ARGUMENTS` or pick the newest under `/q-plan/`.
2. Invoke skill `quick-implement` — it loads the blueprint, implements every file in scope end-to-end, and self-verifies.
3. List created/modified files and offer next step: `/quick-plan <next-feature>`.

## Rules
- Follow the blueprint's "Scope of Impact" to the letter — do not improvise.
- Every function, class, and component must be 100% complete.
- Stop and report (do not silently change course) if the blueprint conflicts with the live codebase.

## Usage
```
/quick-implement
/quick-implement 2026-08-09-login-plan.md
/quick-implement /q-plan/2026-08-09-login-plan.md --mode step-by-step
/quick-implement --all
```
