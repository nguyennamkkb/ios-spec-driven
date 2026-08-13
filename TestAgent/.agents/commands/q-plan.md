---
description: Generate an architectural blueprint inside `/q-plan/` for the requested feature without writing any production code.
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# COMMAND: Quick Architectural Plan

Produce a definitive architectural blueprint for `$ARGUMENTS` and write it under `/q-plan/`.

## Workflow
1. Invoke skill `quick-plan` — it researches the codebase, maps reusable assets, creates `/q-plan/` if missing, and writes the blueprint.
2. Print the blueprint path and offer next step: `/quick-implement [blueprint-path]`.

## Rules
- Write blueprint files only under `/q-plan/`.
- Never produce working code or modify files outside `/q-plan/`.

## Usage
```
/quick-plan login
/quick-plan "offline-first sync"
/quick-plan payment-flow --reuse-existing=CardListView
```
