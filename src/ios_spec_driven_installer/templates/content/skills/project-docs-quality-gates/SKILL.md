---
name: project-docs-quality-gates
description: Unified quality gates for all project documentation types (PRD, Overview, Use Cases, Functional Requirements, Wireframes, UX Flows, Roadmap). Use when creating or reviewing any project spec to enforce completeness, traceability, and actionability before handoff.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# Project Documentation Quality Gates

Enforce minimum quality standards for each project document type. Each gate is a pass/fail check, not a style preference.

---

## General Principles (All Gates)

1. **No unresolved placeholders.** Any `[Feature]`, `[Description]`, or TBD marks the document as incomplete.
2. **Stable IDs across documents.** Use consistent identifiers (UC-xxx, FR-xxx, SCR-xxx) that chain through the full document set.
3. **Traceability chain.** PRD → Overview → UC → FR → Wireframes → UX Flows → Roadmap must link forward and backward.
4. **File safety.** Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/`. Never write outside this directory.
5. **Measurable language.** Reject "fast", "user-friendly", "secure". Require quantified alternatives.
6. **Evidence-backed claims.** High-impact assertions need real sources, not invented data.

---

## Gate: PRD

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md`

### Core-8 Baseline (all required, any missing = Fail)

1. Goal and Context (what, why now, business alignment)
2. User Problem and Target Audience (segments, pain points)
3. Scope and Out of Scope (explicit exclusion list)
4. Requirements and Features (acceptance criteria detail)
5. Assumptions, Dependencies, Risks (mitigation intent)
6. Success Metrics (measurable KPI targets)
7. Open Questions (owners assigned)
8. Delivery Coordination (owner, stakeholders, status, release window)

### Evidence Standard

| Claim | Source URL | Date | Confidence |
|-------|-----------|------|------------|

- Every high-impact claim must have a real URL from WebSearch/WebFetch
- No fabricated data. Mark unverifiable claims as "Assumption - needs verification"
- Approved sources: SensorTower, AppMagic, App Store, Statista, 42matters

### Mobile-Specific Completeness

Must address: platform matrix, performance targets, offline/sync, push notifications, accessibility (VoiceOver/Dynamic Type), privacy baseline, app release readiness.

### Scope Quality

Each MVP feature needs user story, acceptance criteria, and priority (P0/P1/P2). Out-of-scope items stated explicitly.

### Metrics Standard

Define: acquisition, engagement, retention (D1/D7/D30), revenue/conversion, quality (crash/error). Include event tracking table.

### Gate Decision

```markdown
## PRD Quality Gate
- Core-8 Completeness: Pass/Fail
- Evidence Quality: Pass/Fail
- Evidence Authenticity: Pass/Fail
- Mobile-Specific Coverage: Pass/Fail
- Scope Clarity: Pass/Fail
- Metrics Readiness: Pass/Fail
## Blockers: [list or None]
## Required Fixes: 1. ...
```

### Handoff Footer

```markdown
## Delivery Summary
- Created: {{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md
- Competitors analyzed: N | Sources reviewed: N | Open assumptions: N
- Next: project-docs-orchestrator
```

---

## Gate: Overview

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md`

### Core Sections (11 required)

PRD Reference, Introduction, Target Users, High-Level Architecture, Core Features Overview, Development Roadmap, Success Metrics, Constraints and Assumptions, Risks and Mitigation, Stakeholders, References.

### PRD Boundary Rules

- PRD is source of truth for market context, competitors, product strategy
- Overview summarizes only what architecture and planning need
- Do not copy competitor deep-dives or market sizing from PRD

### Standards

- Architecture section must define platform, stack, component boundaries, key decisions/trade-offs
- Roadmap and metrics must be specific and measurable
- Traceability links to UC, FR, Wireframes, UX Flows

### Gate Decision

```markdown
## Overview Quality Gate
- PRD Boundary: Pass/Fail
- Architecture Clarity: Pass/Fail
- Execution Readiness: Pass/Fail
- Traceability: Pass/Fail
## Required Fixes: 1. ...
```

---

## Gate: Use Cases

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md`

### Core Content (7 required)

Introduction/Scope, User stories by persona, Main scenarios, Alternative/edge scenarios, Priority grouping, Non-functional scenarios (error, accessibility, reliability), Traceability references.

### Story and Scenario Standard

Each major use case: actor, goal, preconditions, main flow, alternative/error flows, expected outcome, AC references. Use explicit IDs (UC-xxx, AC-xxx.y).

### Gate Decision

```markdown
## Use Cases Quality Gate
- Coverage: Pass/Fail (every MVP feature has use case)
- Scenario Depth: Pass/Fail (AC references present)
- Traceability: Pass/Fail
- Testability: Pass/Fail (concrete, testable wording)
## Required Fixes: 1. ...
```

---

## Gate: Functional Requirements

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`

### Core Content (6 required)

Functional requirements by domain/module, Non-functional requirements (performance, security, usability, reliability), Input/output and validation, Error handling behavior, Priority and status framing, Traceability mapping to use cases.

### Requirement Writing Standard

Each FR: unique ID (FR-xxx), concise behavior statement, trigger/condition/result (testable), AC references, priority with rationale. No vague wording without measurable criteria.

### Gate Decision

```markdown
## FR Quality Gate
- Functional Coverage: Pass/Fail (every UC mapped)
- NFR Clarity: Pass/Fail (measurable targets)
- Error Handling: Pass/Fail (error states explicit)
- Traceability: Pass/Fail
## Required Fixes: 1. ...
```

---

## Gate: Wireframes

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md`

### Core Content (7 required)

Screen inventory with priorities, Main screen wireframes (ASCII/text layouts), Component definitions and reuse, State variants (loading/empty/error/success), Navigation affordances, Accessibility and responsive notes, Requirement linkage per screen.

### Screen Definition Standard

Each critical screen: ID/name, purpose, primary actions, related requirements/UCs, layout structure, component list, state behavior.

### Gate Decision

```markdown
## Wireframes Quality Gate
- Screen Coverage: Pass/Fail (every MVP requirement has screen)
- State Completeness: Pass/Fail (failure/empty/loading states)
- Component Consistency: Pass/Fail
- Accessibility: Pass/Fail
## Required Fixes: 1. ...
```

---

## Gate: UX Flows

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md`

### Core Content (7 required)

High-level journeys, Auth/onboarding flows, Core feature flows, Error/recovery flows, Loading/empty-state transitions, Navigation patterns and decision points, Traceability to screens/requirements.

### Flow Standard

Each critical flow: start trigger, key decision points, success path, failure/recovery path, end state. Mermaid diagrams consistent with Wireframes screen names.

### Gate Decision

```markdown
## UX Flows Quality Gate
- Journey Coverage: Pass/Fail (every core screen in a flow)
- Error Recovery: Pass/Fail (failure paths defined)
- Navigation Consistency: Pass/Fail (consistent with Wireframes)
- Traceability: Pass/Fail
## Required Fixes: 1. ...
```

---

## Gate: Roadmap

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Roadmap.md`

### Core Content (6 required)

Phase Timeline with ordering rationale, Spec Registry (all sub-specs and their status), JSON Dependencies (explicit spec-to-spec dependency edges), Dependency Graph (visual), Traceability Matrix (FR → phase → spec mapping), Next Spec Recommendation.

### Roadmap Standards

- **project-structure = directories and files only.** Never include code in roadmap deliverables.
- **Sub-spec splitting:** Any spec with more than 5 FRs must be split into focused sub-specs.
- **Phase constraints:** Minimum 10 phases. Maximum 3 specs per phase.
- Each phase must state: entry criteria, deliverables, exit criteria.
- Dependencies must be explicit edges (spec A depends on spec B), not implicit.

### Gate Decision

```markdown
## Roadmap Quality Gate
- Completeness: Pass/Fail (6 core areas present)
- Dependency Validity: Pass/Fail (no circular deps, all edges resolve)
- Phase Ordering: Pass/Fail (min 10 phases, max 3 specs/phase)
- Traceability: Pass/Fail (FR → phase → spec chain complete)
## Required Fixes: 1. ...
```

---

## Universal Fail Conditions

Any gate fails if:
- Unresolved placeholders remain
- Required sections are missing
- Traceability links are broken or missing
- Vague wording replaces measurable criteria on critical items
- Claims lack evidence sources (PRD gate specifically)
- File is written outside `{{IDE_CONFIG_DIR}}specs/[project-name]/`

On failure: document concrete fix requests. Do not mark any document ready until all categories pass.