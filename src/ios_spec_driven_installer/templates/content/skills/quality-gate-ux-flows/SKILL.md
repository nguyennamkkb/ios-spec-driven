---
name: quality-gate-ux-flows
description:
  Quality contract for UX_Flows.md. Use when creating or reviewing user journey flows to ensure complete path coverage, recovery behavior, and navigation consistency with wireframes and requirements.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# UX Flows Quality Contract

## Purpose
Use this skill to ensure `UX_Flows.md` captures realistic user journeys for implementation and QA.

---

## 1) Required Output

```text
{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md
```

Must be based on:
- `Project_Overview.md`
- `Use_Cases.md`
- `Functional_Requirements.md`
- `Wireframes.md`

---

## 2) Core Content (Required)

1. High-level user journeys (new/returning)
2. Authentication and onboarding flows
3. Core feature flows
4. Error and recovery flows
5. Loading and empty-state transitions
6. Navigation patterns and decision points
7. Traceability references to screens/requirements

---

## 3) Flow Standard

Each critical flow should define:
- start trigger
- key decision points
- success path
- failure/recovery path
- end state

Mermaid diagrams should stay readable and consistent with named screens in `Wireframes.md`.

---

## 4) Quality Gate

Pass only if:
- every core screen appears in at least one flow
- every critical user goal has a success and recovery path
- decision branches are explicit
- flow naming is consistent with upstream docs
- placeholders are removed

Gate summary format:

```markdown
## UX Flows Quality Gate
- Journey Coverage: Pass/Fail
- Error Recovery Coverage: Pass/Fail
- Navigation Consistency: Pass/Fail
- Traceability Readiness: Pass/Fail

## Required Fixes
1. ...
2. ...
```

---

## 5) Non-Negotiable Rules

- Never write file outside target specs directory.
- Never deliver only happy paths for critical journeys.
- Never introduce screen names not defined or agreed upstream.
- Keep flows understandable for product, design, and engineering.
