---
name: quality-gate-functional-requirements
description:
  Quality contract for Functional_Requirements.md. Use when creating or reviewing detailed system behavior to ensure complete functional/non-functional requirements and strict traceability from use cases.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Functional Requirements Quality Contract

## Purpose
Use this skill to ensure `Functional_Requirements.md` is specific enough for implementation and QA.

---

## 1) Required Output

```text
{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md
```

Must be based on:
- `Project_Overview.md`
- `Use_Cases.md`

---

## 2) Core Content (Required)

1. Functional requirements by domain/module
2. Non-functional requirements (performance, security, usability, reliability)
3. Input/output and validation behavior
4. Error handling behavior
5. Priority and implementation status framing
6. Traceability mapping to use cases/stories

---

## 3) Requirement Writing Standard

Each requirement should include:
- unique identifier (`FR-xxx` preferred)
- concise statement of behavior
- trigger/condition/result (testable wording)
- acceptance criteria references
- priority and rationale

Avoid vague requirements such as "fast" or "easy" without measurable criteria.

---

## 4) Quality Gate

Pass only if:
- every critical use case is mapped to at least one FR
- non-functional targets are measurable
- error states are explicitly defined
- dependency assumptions are documented
- placeholders are removed

Gate summary format:

```markdown
## Functional Requirements Quality Gate
- Functional Coverage: Pass/Fail
- NFR Clarity: Pass/Fail
- Error Handling Completeness: Pass/Fail
- Traceability Readiness: Pass/Fail

## Required Fixes
1. ...
2. ...
```

---

## 5) Non-Negotiable Rules

- Never write file outside target specs directory.
- Never ship FR set without NFR section.
- Never leave critical user flow behavior unspecified.
- Keep language implementation-ready for engineers and QA.
