---
name: quality-gate-overview
description:
  Quality contract for Project_Overview.md. Use when creating or reviewing project overview to keep it architecture-focused, traceable, and non-duplicative with PRD.
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Project Overview Quality Contract

## Purpose
Use this skill to produce a high-value `Project_Overview.md` that:
- references PRD as product source of truth
- focuses on architecture, delivery context, and execution framing
- avoids duplicating deep market and competitor analysis from PRD

---

## 1) Required Output

File path:

```text
{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md
```

---

## 2) Core Sections (Required)

1. PRD Reference
2. Introduction (problem and solution summary)
3. Target Users (concise, linked to PRD personas)
4. High-Level Architecture
5. Core Features Overview (MVP and phases)
6. Development Roadmap
7. Success Metrics
8. Constraints and Assumptions
9. Risks and Mitigation
10. Stakeholders
11. References

---

## 3) PRD Boundary Rules (Required)

If PRD exists:
- treat PRD as source of truth for market context, competitor analysis, and product strategy
- summarize only what is needed for architecture and planning
- include explicit PRD references instead of rewriting research content

Do not:
- copy large competitor sections from PRD
- repeat detailed market sizing narratives already in PRD

---

## 4) Architecture and Execution Standard

Project Overview must clearly define:
- target platform and technical stack
- high-level component boundaries
- major architectural decisions and trade-offs
- MVP feature framing for downstream docs
- phased roadmap and delivery constraints

Use measurable language for goals and metrics.

---

## 5) Traceability Contract

Project Overview should make downstream mapping easy:
- personas and goals used by `Use_Cases.md`
- feature framing used by `Functional_Requirements.md`
- constraints reflected in `Wireframes.md` and `UX_Flows.md`

---

## 6) Quality Gate

Before marking complete, verify:
- PRD reference section exists
- no duplicated market/competitor deep-dive from PRD
- architecture section is concrete and actionable
- roadmap and metrics are specific
- placeholders are removed

Gate output format:

```markdown
## Project Overview Quality Gate
- PRD Boundary: Pass/Fail
- Architecture Clarity: Pass/Fail
- Execution Readiness: Pass/Fail
- Traceability Readiness: Pass/Fail

## Required Fixes
1. ...
2. ...
```

---

## 7) Non-Negotiable Rules

- Never write this file outside `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
- Never proceed with unresolved placeholders.
- Never duplicate detailed PRD market/competitor analysis.
- Keep the document concise and implementation-oriented.
