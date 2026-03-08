---
name: quality-gate-use-cases
description:
  Quality contract for Use_Cases.md. Use when creating or reviewing use cases to ensure complete user stories, scenario coverage, priority clarity, and traceability from Project_Overview to Functional_Requirements.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Use Cases Quality Contract

## Purpose
Use this skill to produce a practical, testable `Use_Cases.md` that bridges product context to requirements.

---

## 1) Required Output

```text
{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md
```

Must be based on:
- `Project_Overview.md` (and PRD context via overview)

---

## 2) Core Content (Required)

1. Introduction and Scope
2. User stories for primary personas
3. Main scenarios (happy paths)
4. Alternative and edge scenarios
5. Priority grouping (MVP vs later)
6. Non-functional user-facing scenarios (error, accessibility, reliability)
7. Traceability references for downstream docs

---

## 3) Story and Scenario Standard

Each major use case should include:
- actor/persona
- goal
- preconditions
- main flow steps
- alternative/error flows
- expected outcome
- acceptance criteria references

Prefer explicit IDs when possible (`UC-xxx`, `AC-xxx.y`).

---

## 4) Quality Gate

Pass only if:
- every MVP feature from overview has at least one use case
- every use case has at least one acceptance criteria reference
- edge cases are present for critical journeys
- wording is concrete and testable
- no unresolved placeholders

Gate summary format:

```markdown
## Use Cases Quality Gate
- Coverage: Pass/Fail
- Scenario Depth: Pass/Fail
- Traceability Readiness: Pass/Fail
- Testability: Pass/Fail

## Required Fixes
1. ...
2. ...
```

---

## 5) Non-Negotiable Rules

- Never write file outside target specs directory.
- Never skip edge/error scenarios for critical flows.
- Never leave priorities ambiguous for MVP.
- Keep business language clear for product, design, and engineering readers.
