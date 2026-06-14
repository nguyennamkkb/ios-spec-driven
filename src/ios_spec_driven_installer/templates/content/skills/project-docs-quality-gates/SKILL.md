---
name: project-docs-quality-gates
description: Unified quality gates for all project documentation types (PRD, Overview, Use Cases, Functional Requirements, Wireframes, UX Flows, Roadmap). Use when creating or reviewing any project spec to enforce completeness, traceability, and actionability before declaring the document ready.
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

- `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (directory, file safety, confirmation, gate invocation)
- `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (scaling, sub-spec rules, document sequence)

## Non-Negotiable Rules

- Every gate MUST be a pass/fail check, not a style preference.
- Every gate failure MUST list concrete fix requests. Do NOT mark a document ready until all categories pass.
- Gate IDs are stable identifiers. They map 1:1 to per-doc skills:
  - PRD → `gate-prd`
  - Project Overview → `gate-overview`
  - Use Cases → `gate-uc`
  - Functional Requirements → `gate-fr`
  - Wireframes → `gate-wireframes`
  - UX Flows → `gate-flows`
  - Implementation Roadmap → `gate-roadmap`
  - Design System → `gate-design-system`
  - Screen Analysis → `gate-screen-analysis`
  - Micro-interactions → `gate-micro-interactions`
  - Accessibility Report → `gate-accessibility`
  - Consistency Report → `gate-consistency` (optional)
  - Analysis Summary → `gate-analysis-summary`
- Per-doc skills MUST invoke the corresponding gate ID after writing the document.
- File safety: every output path is under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

# Project Documentation Quality Gates

## When to Use

- After any per-doc skill writes a document (Phase 3 of `project-docs-lifecycle`)
- Before declaring any document ready
- During `project-docs-review` to audit existing documents
- When the user explicitly requests a quality check

## Objective

Enforce minimum quality standards for each project document type. Each gate is a pass/fail check, not a style preference. A failing gate lists concrete fix requests and blocks progression.

## Prerequisites

- The target document exists at the path specified by the gate
- For cross-doc gates, the prerequisite upstream documents exist and pass their own gates

---

## Workflow

### How to invoke a gate

For any per-doc skill:
1. Write the document at the path specified by the gate
2. Invoke this skill with the gate ID matching the document type
3. Read the gate's criteria below and check the document against each
4. Produce the gate decision block (Pass/Fail per category, plus Required Fixes)
5. If any category fails, the document is NOT ready. Loop back to fix.

### General Principles (apply to ALL gates)

1. **No unresolved placeholders.** Any `[Feature]`, `[Description]`, or TBD marks the document as incomplete.
2. **Stable IDs across documents.** Use consistent identifiers (UC-xxx, FR-xxx, SCR-xxx) that chain through the full document set.
3. **Traceability chain.** PRD → Overview → UC → FR → Wireframes → UX Flows → Roadmap must link forward and backward.
4. **File safety.** Write only to `{{IDE_CONFIG_DIR}}specs/[project-name]/`. Never write outside this directory.
5. **Measurable language.** Reject "fast", "user-friendly", "secure". Require quantified alternatives.
6. **Evidence-backed claims.** High-impact assertions need real sources, not invented data.

### Gate Catalog

The 13 gates are listed below. Each gate's body defines its specific criteria, output path, and gate decision template.

#### gate-prd — PRD

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md`

##### Core-8 Baseline (all required, any missing = Fail)

1. Goal and Context (what, why now, business alignment)
2. User Problem and Target Audience (segments, pain points)
3. Scope and Out of Scope (explicit exclusion list)
4. Requirements and Features (acceptance criteria detail)
5. Assumptions, Dependencies, Risks (mitigation intent)
6. Success Metrics (measurable KPI targets)
7. Open Questions (owners assigned)
8. Delivery Coordination (owner, stakeholders, status, release window)

##### Evidence Standard

| Claim | Source URL | Date | Confidence |
|-------|-----------|------|------------|

- Every high-impact claim must have a real URL from WebSearch/WebFetch
- No fabricated data. Mark unverifiable claims as "Assumption - needs verification"
- Approved sources: SensorTower, AppMagic, App Store, Statista, 42matters

##### Mobile-Specific Completeness

Must address: platform matrix, performance targets, offline/sync, push notifications, accessibility (VoiceOver/Dynamic Type), privacy baseline, app release readiness.

##### Scope Quality

Each MVP feature needs user story, acceptance criteria, and priority (P0/P1/P2). Out-of-scope items stated explicitly.

##### Metrics Standard

Define: acquisition, engagement, retention (D1/D7/D30), revenue/conversion, quality (crash/error). Include event tracking table.

##### Gate Decision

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

##### Delivery Footer

```markdown
## Delivery Summary
- Created: {{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md
- Competitors analyzed: N | Sources reviewed: N | Open assumptions: N
- Next: project-docs-orchestrator
```

---

#### gate-overview — Project Overview

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md`

##### Core Sections (11 required)

PRD Reference, Introduction, Target Users, High-Level Architecture, Core Features Overview, Development Roadmap, Success Metrics, Constraints and Assumptions, Risks and Mitigation, Stakeholders, References.

##### PRD Boundary Rules

- PRD is source of truth for market context, competitors, product strategy
- Overview summarizes only what architecture and planning need
- Do not copy competitor deep-dives or market sizing from PRD

##### Standards

- Architecture section must define platform, stack, component boundaries, key decisions/trade-offs
- Roadmap and metrics must be specific and measurable
- Traceability links to UC, FR, Wireframes, UX Flows

##### Gate Decision

```markdown
## Overview Quality Gate
- PRD Boundary: Pass/Fail
- Architecture Clarity: Pass/Fail
- Execution Readiness: Pass/Fail
- Traceability: Pass/Fail
## Required Fixes: 1. ...
```

---

#### gate-uc — Use Cases

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md`

##### Core Content (11 required)

1. Introduction/Scope/Document Conventions
2. User stories by feature group (UC-xxx, actor, goal, preconditions, main flow, alt flows, AC)
3. **UC → Screen Mapping** (§3.1: every UC maps to screens, §3.2: every screen covers UCs)
4. **Screen-Context Use Cases** (§4: user intent, primary action, secondary actions, entry/exit per screen)
5. **Task Flows** (§5: step-by-step journeys across screens with decision points and recovery paths)
6. Happy path scenarios
7. Alternative/edge case scenarios
8. Persona-based scenarios
9. Priority grouping (Must-Have / Should-Have / Nice-to-Have with Primary Screen column)
10. User journey maps (with WF-XXX screen references)
11. **Screen-Intent Summary** (quick-reference table: screen → intent → primary action → UCs)

##### Story and Scenario Standard

Each major use case: actor, goal, preconditions, main flow, alternative/error flows, expected outcome, AC references. Use explicit IDs (UC-xxx, AC-xxx.y). **NEW: each UC must include Screens Involved, Primary Screen, Entry Point, and Exit Point.**

##### UC → Screen Mapping Standard

- Every UC must map to at least 1 screen in the Primary Screen column (§3.1). Orphan UCs = Fail.
- Every screen must cover at least 1 UC in the Screen → UC Coverage table (§3.2). Orphan screens = Fail.
- Primary Screen must be a valid WF-XXX ID (or provisional screen name if Wireframes not yet created).
- The Screen → UC Coverage table must include a Screen Purpose column.

##### Screen-Context Standard

For each screen in §4:
- **User Intent**: first-person statement present (e.g., "I want to..."). Missing = Fail.
- **Primary Action**: exactly 1 primary action per screen. Missing or >1 = Fail.
- **Secondary Actions**: listed (0-5 per screen). Acceptable to have none.
- **Entry Points**: at least 1 way to reach the screen. Missing = Fail for non-splash screens.
- **Exit Points**: at least 1 way to leave the screen. Missing = Fail.
- **State Variations**: at least 2 states defined (e.g., first visit vs returning). Missing = Fail.

##### Task Flow Standard

For each task flow in §5:
- Every step references a specific screen (WF-XXX) and use case (UC-XXX).
- Every decision point has an explicit recovery/alternative path.
- Every High-priority UC is covered by at least one task flow.
- TF-XXX IDs are sequential and unique.

##### Gate Decision

```markdown
## Use Cases Quality Gate
- Creative Decomposition: Pass/Fail (§0 present: Feature Explosion, Repetition Audit, Screen Canvas)
- Feature Explosion Depth: Pass/Fail (each PRD feature → ≥3 UC candidates)
- Context Storming: Pass/Fail (each UC has ≥2 context variations: first-time, returning, edge case)
- Repetition Audit: Pass/Fail (key actions appear in ≥2 locations unless justified)
- Screen Count Minimum: Pass/Fail (Small ≥12, Medium ≥25, Large ≥40 screens, incl. modals/overlays)
- Coverage: Pass/Fail (every MVP feature has use case)
- Feature Expression: Pass/Fail (§2 bis: high-priority UCs have ≥2 expression rows)
- Scenario Depth: Pass/Fail (AC references present)
- Traceability: Pass/Fail
- Testability: Pass/Fail (concrete, testable wording)
- UC→Screen Mapping: Pass/Fail (every UC maps to ≥1 screen, every screen has ≥1 UC)
- Screen-Context: Pass/Fail (every screen has archetype, density, user intent, action layers, content zones, entry/exit)
- Screen Richness: Pass/Fail (every screen has ≥3 state variations with context: first visit, returning, error minimum)
- Task Flows: Pass/Fail (reference WF+UC IDs, recovery paths present, high-priority UCs covered)
- Sub-Flows: Pass/Fail (every screen with density ≥Medium has ≥1 sub-flow)
- Screen-Intent Summary: Pass/Fail (table complete with archetype, density, intent, primary action, key UCs per screen)
## Required Fixes: 1. ...
```

---

#### gate-fr — Functional Requirements

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md`

##### Core Content (6 required)

Functional requirements by domain/module, Non-functional requirements (performance, security, usability, reliability), Input/output and validation, Error handling behavior, Priority and status framing, Traceability mapping to use cases.

##### Requirement Writing Standard

Each FR: unique ID (FR-xxx), concise behavior statement, trigger/condition/result (testable), AC references, priority with rationale. No vague wording without measurable criteria.

##### Gate Decision

```markdown
## FR Quality Gate
- Functional Coverage: Pass/Fail (every UC mapped)
- Component Behavior Matrix: Pass/Fail (§2 bis: multi-screen FRs documented with behavior differences)
- Context-Dependent Behaviors: Pass/Fail (§2 ter: high-priority FRs have ≥2 context behavior rows)
- NFR Clarity: Pass/Fail (measurable targets)
- Error Handling: Pass/Fail (error states explicit)
- Traceability: Pass/Fail
## Required Fixes: 1. ...
```

---

#### gate-wireframes — Wireframes

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md`

##### Core Content (7 required)

Screen inventory with priorities, Main screen wireframes (ASCII/text layouts), Component definitions and reuse, State variants (loading/empty/error/success), Navigation affordances, Accessibility and responsive notes, Requirement linkage per screen.

##### Screen Definition Standard

Each critical screen: ID/name, purpose, primary actions, related requirements/UCs, layout structure, component list, state behavior.

##### Gate Decision

```markdown
## Wireframes Quality Gate
- Screen Taxonomy: Pass/Fail (every screen assigned archetype in §2 bis)
- Archetype Template Match: Pass/Fail (screen template matches assigned archetype: Discovery→A, Action→B, etc.)
- Content Zones Map: Pass/Fail (every screen has Zone A/B/C/D map matching Use_Cases.md §4)
- Layout Variants: Pass/Fail (key screens with ≥Medium density have ≥1 layout variant)
- Screen Coverage: Pass/Fail (every MVP requirement has screen)
- State Completeness: Pass/Fail
  - User-Context States (inherited from Use_Cases.md §4): First Visit + Returning + Error minimum
  - Data States: Default + Loading + Empty + Error minimum
  - Every screen MUST declare BOTH sets (7 states total minimum; 3 user-context + 4 data)
- Component Consistency: Pass/Fail (components reference ios-components skill, not inline specs)
- Accessibility: Pass/Fail
- Flow Traceability: Pass/Fail (entry/exit reference specific WF-XXX + TF-XXX)
## Required Fixes: 1. ...
```

---

#### gate-flows — UX Flows

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md`

##### Core Content (7 required)

High-level journeys, Auth/onboarding flows, Core feature flows, Error/recovery flows, Loading/empty-state transitions, Navigation patterns and decision points, Traceability to screens/requirements.

##### Flow Standard

Each critical flow: start trigger, key decision points, success path, failure/recovery path, end state. Mermaid diagrams consistent with Wireframes screen names.

##### Gate Decision

```markdown
## UX Flows Quality Gate
- Journey Coverage: Pass/Fail (every WF-XXX screen appears in at least one flow)
- Error Recovery: Pass/Fail (failure paths defined)
- Navigation Consistency: Pass/Fail (consistent with Wireframes)
- Traceability: Pass/Fail
## Required Fixes: 1. ...
```

---

#### gate-roadmap — Implementation Roadmap

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md`

##### Core Content (8 required)

Phase Timeline with ordering rationale, Project Structure (directories and files only), Feature→Screen Mapping (every spec → WF-XXX), Spec Registry (all sub-specs and their status, each with screen list), JSON Dependencies (explicit spec-to-spec dependency edges), Dependency Graph (visual), Traceability Matrix (FR/UC/WF → spec → file, with screen mapping), Next Spec Recommendation.

##### Roadmap Standards

- **project-structure = directories and files only.** Never include code in roadmap deliverables.
- **Sub-spec splitting:** Any spec with more than 5 FRs must be split into focused sub-specs. Split by sub-feature, not by layer.
- **Phase constraints:** Phase count follows `project-docs-contract` scaling guidance (1-2 small, 2-4 medium, 4+ large). Maximum 3 specs per phase.
- Each phase must state: entry criteria, deliverables, exit criteria.
- Dependencies must be explicit edges (spec A depends on spec B), not implicit.
- **Every feature spec must list its screens (WF-XXX).** No spec without screen mapping.
- **Every WF-XXX must map to exactly one feature spec.** No orphan screens.

##### Gate Decision

```markdown
## Roadmap Quality Gate
- Completeness: Pass/Fail (8 core areas present)
- Dependency Validity: Pass/Fail (no circular deps, all edges resolve)
- Phase Ordering: Pass/Fail (phases follow contract scaling, max 3 specs/phase)
- Feature→Screen Mapping: Pass/Fail (every spec lists screens)
- Screen Ownership: Pass/Fail (every WF-XXX → exactly one spec)
- Traceability: Pass/Fail (FR/UC/WF → spec → file chain complete)
## Required Fixes: 1. ...
```

---

#### gate-design-system — Design System

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/design-ui/design-system.md`

##### Core Content (required)

Color System (Primary, Semantic, Neutral with hex codes), Typography (type scale table 8 styles), Spacing System (8pt grid tokens: xs=4, sm=8, md=16, lg=24, xl=32, xxl=48), Corner Radius tokens (sm=4, md=8, lg=12, xl=16, full=9999), Shadow tokens (sm/md/lg/xl), iOS-Specific (safe areas, nav bar 44pt/96pt, tab bar 49pt/83pt), Animation Specifications, Interaction Patterns (gestures, haptics).

##### Gate Decision

```markdown
## Design System Quality Gate
- Color System: Pass/Fail (all color types present with hex)
- Typography Scale: Pass/Fail (8 styles defined)
- Spacing System: Pass/Fail (8pt grid tokens present)
- iOS Specifics: Pass/Fail (safe areas, nav, tab bar)
- Interaction Patterns: Pass/Fail (gestures + haptics table)
## Required Fixes: 1. ...
```

---

#### gate-screen-analysis — Screen Analysis

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/design-ui/screens/screen-wf###-[name].md`

##### Core Content (required per screen)

Metadata (screen_id, screen_name, priority, related UC/FR), Purpose (primary goal, user goal, context), User Stories, Information Architecture (structure diagram, hierarchy, density), User Actions (actions table, navigation flow), Component Specifications (spec table per component), Interaction Details (micro-interactions table, transitions), Error States, Validation Rules, Accessibility (WCAG 2.1 checklist), Usability Checklist, Recommendations (High/Medium/Low), Cross-Screen Consistency.

##### Gate Decision

```markdown
## Screen Analysis Quality Gate
- Metadata: Pass/Fail
- Purpose: Pass/Fail (goal + context clear)
- Component Specs: Pass/Fail (all components detailed)
- Interaction Details: Pass/Fail (all states covered)
- Accessibility: Pass/Fail (WCAG 2.1 sections present)
- No Placeholders: Pass/Fail
## Required Fixes: 1. ...
```

---

#### gate-micro-interactions — Micro-interactions

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/design-ui/interactions/micro-interactions.md`

##### Core Content (required)

Interaction Categories table (Button, Input, List, Navigation, Feedback), Animation Specifications (timing/easing), Implementation Guidelines (SwiftUI + UIKit code).

##### Gate Decision

```markdown
## Micro-interactions Quality Gate
- Categories: Pass/Fail (all 5 categories present)
- Animation Specs: Pass/Fail (timing + easing table)
- Implementation: Pass/Fail (SwiftUI + UIKit snippets)
## Required Fixes: 1. ...
```

---

#### gate-accessibility — Accessibility Report

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/design-ui/accessibility/accessibility-report.md`

##### Core Content (required)

WCAG Summary table (Perceivable/Operable/Understandable/Robust counts), Failed Items list (criterion + fix), Screen-by-Screen table, Recommendations by priority.

##### Gate Decision

```markdown
## Accessibility Report Quality Gate
- WCAG Summary: Pass/Fail (4 categories with counts)
- Failed Items: Pass/Fail (item + fix pairs present)
- Screen Breakdown: Pass/Fail (all screens covered)
- Recommendations: Pass/Fail (prioritized)
## Required Fixes: 1. ...
```

---

#### gate-consistency — Consistency Report

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/design-ui/consistency/consistency-report.md`

##### Core Content (optional — create if analysis warrants)

Consistency Scores table (6 categories), Category Issues tables, Action Items (P0/P1/P2).

##### Gate Decision

```markdown
## Consistency Report Quality Gate
- Scores Table: Pass/Fail (6 categories)
- Issues: Pass/Fail (per category)
- Action Items: Pass/Fail (P0/P1/P2 prioritized)
## Required Fixes: 1. ...
```

---

#### gate-analysis-summary — Analysis Summary

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/design-ui/analysis-summary.md`

##### Core Content (required)

Executive Summary (metrics table: screens analyzed, heuristic compliance, accessibility score, critical issues, recommendations), Heuristic Evaluation table (Nielsen's 10), Critical Issues list, Top Recommendations (Must/Should/Nice), Design System Recommendations, Next Steps, Files Produced table.

##### Gate Decision

```markdown
## Analysis Summary Quality Gate
- Metrics Table: Pass/Fail (all metrics present)
- Heuristic Evaluation: Pass/Fail (10 heuristics scored)
- Critical Issues: Pass/Fail (issues + recommendations)
- Files Produced: Pass/Fail (all files listed)
## Required Fixes: 1. ...
```

---

### Universal Fail Conditions

Any gate fails if:
- Unresolved placeholders remain
- Required sections are missing
- Traceability links are broken or missing
- Vague wording replaces measurable criteria on critical items
- Claims lack evidence sources (PRD gate specifically)
- File is written outside `{{IDE_CONFIG_DIR}}specs/[project-name]/`

On failure: document concrete fix requests. Do not mark any document ready until all categories pass.

---

## Quality Gates (self-referential)

This skill has no upstream gate. It is invoked by per-doc skills and by `project-docs-review`. Its own correctness is verified by:

- Stable gate IDs (no renaming without coordinated update across all per-doc skills and `commands/ios-project-docs.md`)
- Output paths under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- Each gate's Required Fixes section is concrete (specific section + change), not vague

---

## Error Handling

- **Wrong gate ID for doc type**: stop. Cross-check the ID-to-skill mapping in Non-Negotiable Rules.
- **Document missing required sections**: list each missing section in Required Fixes. Do NOT mark ready.
- **Inconclusive evidence (PRD specifically)**: mark claim as "Assumption - needs verification" rather than inventing sources.
- **Cross-doc inconsistency** (e.g., a FR in Functional_Requirements.md that doesn't appear in any UC): surface the orphan in Required Fixes.

---

## Output Contract

Per gate invocation, the output is a **gate decision block**:

```markdown
## <DocType> Quality Gate
- <Category 1>: Pass/Fail
- <Category 2>: Pass/Fail
...
## Blockers: [list or None]
## Required Fixes: 1. ...
```

**Pass**: all categories Pass, Blockers is None or empty, no Required Fixes. Document is ready.
**Fail**: at least one category Fail, or any Blockers, or any Required Fixes. Document is NOT ready.
