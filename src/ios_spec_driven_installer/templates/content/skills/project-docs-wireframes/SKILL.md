---
name: project-docs-wireframes
description:
  Quality contract for Wireframes.md. Use when creating or reviewing screen designs to ensure complete screen coverage, UI state definition, component consistency, and traceability to requirements.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Wireframes Quality Contract

## Purpose
Use this skill to ensure `Wireframes.md` is actionable for design and implementation teams.

---

## 1) Required Output

```text
{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md
```

Must be based on:
- `Project_Overview.md`
- `Use_Cases.md`
- `Functional_Requirements.md`

---

## 2) Core Content (Required)

1. Screen inventory with priorities
2. Main screen wireframes (ASCII or equivalent textual layouts)
3. Key component definitions and reuse guidance
4. State variants per important screen (loading, empty, error, success)
5. Navigation affordances and entry/exit points
6. Accessibility and responsive notes
7. Requirement linkage per screen

---

## 3) Screen Definition Standard

Each critical screen should include:
- screen ID/name
- purpose and primary actions
- related requirements/use cases
- layout structure
- component list
- state behavior

---

## 4) Quality Gate

Pass only if:
- each MVP requirement is represented by at least one screen
- all critical screens define failure/empty/loading states
- component reuse is consistent
- accessibility basics are documented
- placeholders are removed

Gate summary format:

```markdown
## Wireframes Quality Gate
- Screen Coverage: Pass/Fail
- State Completeness: Pass/Fail
- Component Consistency: Pass/Fail
- Accessibility Readiness: Pass/Fail

## Required Fixes
1. ...
2. ...
```

---

## 5) Non-Negotiable Rules

- Never write file outside target specs directory.
- Never omit state handling for core screens.
- Never leave requirement linkage ambiguous for MVP screens.
- Keep layouts concise and implementation-friendly.
