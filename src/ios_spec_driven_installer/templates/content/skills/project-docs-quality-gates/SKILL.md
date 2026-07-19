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

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` (master index ≤200 dòng) **PLUS** `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/` folder (one file per PRD feature group + 3 cross-cutting files)

##### Split Format Structure (mandatory)

- Master `Use_Cases.md` exists and is ≤200 lines
- `use-cases/` folder contains:
  - `_actions-catalog.md` (canonical reactions, copied from template)
  - `_screen-uc-coverage.md` (cross-cutting matrices populated)
  - `_domain-skeleton.md` (reference, copied from template)
  - One `0N-[slug].md` per PRD feature group
- Per-domain files have sections A→G populated
- Slug 1:1 with PRD feature-group order

##### Core Content (split across master + per-domain)

In **master `Use_Cases.md`**:
- §0 Document Conventions (UC-XXX, AF-XXX.Y, AC-XXX.Y, WF-XXX, TF-XXX, SF-XXX)
- §1 Project Meta (size, counts)
- §2 Creative Decomposition Summary (compact)
- §3 Domain Map (auto-fill from per-domain filenames)
- §4 Reading Order
- §5 Quality Gates
- §6 Document Version

In **per-domain `use-cases/0N-[slug].md`**:
- §A Domain Overview (IN/OUT scope)
- §B Use Cases (with Main Flow table citing `_actions-catalog.md §X.Y`)
- §C Screen-Context Use Cases (per screen: archetype, density, layers, zones, entry/exit, state variations)
- §D Task Flows
- §E Sub-Flows & Micro-Interactions
- §F Scenarios
- §G Cross-Domain References

In **cross-cutting `use-cases/_screen-uc-coverage.md`**:
- §1 UC → Screen Matrix
- §2 Screen → UC Coverage
- §3 Screen-Intent Summary
- §4 Use Case Priorities (consolidated)

##### Story and Scenario Standard

Each major use case: actor, goal, preconditions, main flow (with `_actions-catalog.md §X.Y` citations per step), alternative/error flows (each subsection cites catalog), expected outcome, AC references. Use explicit IDs (UC-xxx, AC-xxx.y). Each UC must include Screens Involved, Primary Screen, Entry Point, and Exit Point.

##### UC → Screen Mapping Standard

- Every UC must map to at least 1 screen in `_screen-uc-coverage.md §1` Primary Screen column. Orphan UCs = Fail.
- Every screen must cover at least 1 UC in `_screen-uc-coverage.md §2`. Orphan screens = Fail.
- Primary Screen must be a valid WF-XXX ID (or provisional screen name if Wireframes not yet created).

##### Screen-Context Standard

For each screen in per-domain `§C`:
- **User Intent**: first-person statement present. Missing = Fail.
- **Primary Action**: exactly 1 primary action per screen. Missing or >1 = Fail.
- **Secondary Actions by Layer**: 4 layers declared (Primary / Contextual / Discovery / Personal). Some can be empty but must be declared.
- **Entry Points**: at least 1. Missing = Fail for non-splash screens.
- **Exit Points**: at least 1. Missing = Fail.
- **State Variations**: ≥3 states with context (First Visit + Returning + Error minimum).

##### Reaction Citation Standard (new)

- Every Main Flow step has Haptic (§3), Visual (§4), Recovery (§5) cite OR `—` if N/A
- Every Alternative Flow cites ≥1 reaction from `_actions-catalog.md §X.Y`
- Every Sub-Flow cites §3 Haptic + §4 Visual + §5 Recovery
- **No invented reaction patterns.** Invented = Fail.

##### Task Flow Standard

For each task flow in per-domain `§D`:
- Every step references a specific screen (WF-XXX) and use case (UC-XXX).
- Every decision point has explicit recovery/alternative path (cite `_actions-catalog.md §5.X` for recovery pattern).
- Every High-priority UC is covered by ≥1 task flow.
- TF-XXX IDs are sequential and unique.

##### Slug 1:1 Alignment (cross-doc invariant)

- For each `use-cases/0N-[slug].md`, a matching `functional-requirements/0N-[slug].md` MUST exist with the same slug (or be queued for creation in the next step). Mismatched = Fail.

##### Sub-Spec Splitting Rule

- Any per-domain file with >5 High-priority UCs OR >15 total UCs OR >500 lines MUST be split into a sub-folder `use-cases/0N-[slug]/` with `00-index.md + 0M-[sub].md`.
- Sub-spec IDs globally unique.

##### Gate Decision

```markdown
## Use Cases Quality Gate (split format)
- Split Format: Pass/Fail (master ≤200 lines + per-domain files + cross-cutting)
- Slug Alignment: Pass/Fail (1:1 with PRD feature groups + ready for FR step)
- Creative Decomposition: Pass/Fail (master §2 compact summary present)
- Feature Explosion Depth: Pass/Fail (each PRD feature → ≥3 UC candidates across per-domain files)
- Context Storming: Pass/Fail (each UC has ≥2 context variations in per-domain §B)
- Screen Count Minimum: Pass/Fail (Small ≥12, Medium ≥25, Large ≥40 screens, incl. modals/overlays)
- Coverage: Pass/Fail (every MVP feature has use case across per-domain files)
- Reaction Citations: Pass/Fail (every Main Flow + AF + Sub-Flow cites catalog §X.Y — no invented patterns)
- UC→Screen Mapping: Pass/Fail (every UC maps to ≥1 screen, every screen has ≥1 UC, in _screen-uc-coverage.md)
- Screen-Context: Pass/Fail (every screen in per-domain §C has archetype, density, user intent, 4 action layers, content zones, entry/exit, ≥3 state variations)
- Task Flows: Pass/Fail (reference WF+UC IDs, recovery paths present, high-priority UCs covered)
- Sub-Flows: Pass/Fail (every screen with density ≥Medium has ≥1 sub-flow with full citation)
- Screen-Intent Summary: Pass/Fail (in _screen-uc-coverage.md §3, complete with archetype, density, intent, primary action, key UCs per screen)
- Sub-Spec Splitting: Pass/Fail (applied where triggered, or N/A if not triggered)
## Required Fixes: 1. ...
```

---

#### gate-fr — Functional Requirements

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` (master index ≤200 dòng) **PLUS** `{{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/` folder (one file per PRD feature group + 3 cross-cutting files)

##### Split Format Structure (mandatory)

- Master `Functional_Requirements.md` exists and is ≤200 lines
- `functional-requirements/` folder contains:
  - `_nfr-catalog.md` (canonical NFR vocabulary, copied from template)
  - `_fr-skeleton.md` (reference, copied from template)
  - `_fr-uc-traceability.md` (cross-cutting matrices populated)
  - One `0N-[slug].md` per PRD feature group
- Per-domain files have sections A→G populated
- **Slug 1:1 with `use-cases/`** (mandatory invariant)

##### Core Content (split across master + per-domain)

In **master `Functional_Requirements.md`**:
- §0 Document Conventions (FR-XXX, NFR, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y)
- §1 Project Meta (counts: FRs, BRs, VRs, ERRs, ACs, NFRs)
- §2 Domain Map (1:1 with use-cases/)
- §3 Reading Order
- §4 Cross-Cutting Files index
- §5 Quality Gates
- §6 NFR Summary (per-app selection from `_nfr-catalog.md`)
- §7 Sub-Spec Rule
- §8 Document Version

In **per-domain `functional-requirements/0N-[slug].md`**:
- §A Domain Overview (IN/OUT scope, input/output contract, NFRs this domain satisfies)
- §B Functional Requirements (each FR: Source UC, Description, Input, Processing, Output, BR, VR, ERR with cites, AC verbatim, NFRs Satisfied)
- §B bis Component Behavior Matrix
- §B ter Context-Dependent Behaviors
- §C Validation & Business Rules Index
- §D Error Scenarios Index
- §E Acceptance Criteria Index
- §F NFR Mapping
- §G Cross-Domain References

In **cross-cutting `_fr-uc-traceability.md`**:
- §1 UC → FR Coverage (every UC has ≥1 FR)
- §2 FR → UC Trace (every FR has Source UC)
- §3 Domain Map (FR ↔ UC alignment)
- §4 NFR Coverage Map
- §5 FR Priorities (consolidated)
- §6 AC Carry-Forward Verification (UC AC verbatim in FR)
- §7 Sub-Spec Splitting record

##### Requirement Writing Standard

Each FR: unique ID (FR-xxx), concise behavior statement, trigger/condition/result (testable), Source UC field pointing to a valid UC-XXX, AC references carried forward VERBATIM from UC, priority with rationale. No vague wording without measurable criteria.

##### NFR Citation Standard (new)

- Every FR's "NFRs Satisfied" cites ≥1 `_nfr-catalog.md §X.Y`
- Every FR's user-facing Error Handling cites `use-cases/_actions-catalog.md §X.Y`
- Every FR's system Error Handling cites `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy)
- **No invented NFR patterns.** Invented = Fail.

##### Slug 1:1 Alignment (cross-doc invariant)

- For each `functional-requirements/0N-[slug].md`, a matching `use-cases/0N-[slug].md` MUST exist with the same slug. Mismatched = Fail.

##### AC Carry-Forward Verification

- Per `_fr-uc-traceability.md §6`: every UC AC-XXX.Y appears character-identical (including WHEN/IF/THEN) in the matching FR's Acceptance Criteria
- Mismatches = Fail

##### Sub-Spec Splitting Rule

- Any per-domain file with >5 High-priority FRs OR >15 total FRs MUST be split into a sub-folder `functional-requirements/0N-[slug]/` with `00-index.md + 0M-[sub].md`.
- Sub-spec IDs globally unique.

##### Gate Decision

```markdown
## FR Quality Gate (split format)
- Split Format: Pass/Fail (master ≤200 lines + per-domain files + cross-cutting)
- Slug Alignment: Pass/Fail (1:1 with use-cases/)
- Functional Coverage: Pass/Fail (every UC in `_fr-uc-traceability.md §1` has ≥1 FR; every FR in §2 has Source UC)
- AC Carry-Forward: Pass/Fail (every UC AC appears verbatim in FR — verified via §6)
- Component Behavior Matrix: Pass/Fail (every multi-screen FR has a row in per-domain §B bis)
- Context-Dependent Behaviors: Pass/Fail (every High-priority FR has ≥2 rows in per-domain §B ter)
- NFR Clarity: Pass/Fail (measurable targets cited from _nfr-catalog.md §X.Y for every FR)
- Error Handling Citations: Pass/Fail (every ERR cites either NFR or reaction catalog)
- NFR Catalog Coverage: Pass/Fail (NFR Summary in master §6 lists per-app selection)
- Sub-Spec Splitting: Pass/Fail (applied where triggered, or N/A)
- Traceability: Pass/Fail (bidirectional UC ↔ FR verified via _fr-uc-traceability.md)
## Required Fixes: 1. ...
```

---

#### gate-wireframes — Wireframes

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` (master index ≤200 dòng) **PLUS** `{{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/` folder (one file per PRD feature group + 3 cross-cutting files)

##### Split Format Structure (mandatory)

- Master `Wireframes.md` exists and is ≤200 lines
- `wireframes/` folder contains:
  - `_wireframes-skeleton.md` (reference per-screen template, copied from template)
  - `_common-components.md` (cross-screen component catalog — Button, Card, Input, etc.)
  - `_app-wide-patterns.md` (Accessibility / Responsive / Dark Mode / Design Assets / Figma)
  - One `0N-[slug].md` per PRD feature group
- Per-domain files have sections A→G populated
- **Slug 1:1 with `use-cases/` and `functional-requirements/`** (mandatory invariant)

##### Core Content (split across master + per-domain + cross-cutting)

In **master `Wireframes.md`**:
- §0 Document Conventions (WF-XXX, archetype, density naming)
- §1 Project Meta (design system selected, device targets, screen count)
- §2 Domain Map (which domain owns which screen)
- §3 Screen Inventory Summary (compact table grouped by domain)
- §4 Reading Order
- §5 Quality Gates
- §6 Document Version

In **per-domain `wireframes/0N-[slug].md`**:
- §A Domain Overview (screens owned, archetype distribution, design system tokens used)
- §B Per-Screen Wireframes (each: archetype, density, visual hierarchy, content zones, ASCII layout, layout variants, components, states, user flow)
- §C Screen-Specific UX Enhancements (per-screen pull-to-refresh / skeleton / swipe etc.)
- §D Component Bindings (token paths used in this domain)
- §E Layout Variants Summary
- §F Cross-Domain References (handoffs in/out)
- §G Wireframe Implications from UC + FR (constraints from `use-cases/0N-[slug].md §C` + `functional-requirements/0N-[slug].md §B`)

In **cross-cutting `_common-components.md`**:
- Component catalog with token-based specs (Button, Card, Input, Sheet, Toast, etc.)
- Same visual treatment across all screens (cross-screen consistency audit)

In **cross-cutting `_app-wide-patterns.md`**:
- Accessibility standards (VoiceOver, Dynamic Type, color contrast, reduce motion)
- Responsive design rules (iPhone/iPad variants)
- Dark mode color mapping
- Design assets catalog (icons, illustrations, fonts)
- Figma integration notes

##### Screen Definition Standard

Each critical screen: ID/name, archetype, density, purpose, primary actions, related requirements/UCs/FRs (cite split paths), layout structure (ASCII), component list (cite `_common-components.md`), state behavior (7 states).

##### Slug 1:1 Alignment (cross-doc invariant)

- For each `wireframes/0N-[slug].md`, matching `use-cases/0N-[slug].md` AND `functional-requirements/0N-[slug].md` MUST exist with the same slug. Mismatched = Fail.

##### State Completeness

For each screen:
- **User-Context States** (inherited from owning domain's UC §C): First Visit + Returning + Error minimum
- **Data States**: Default + Loading + Empty + Error minimum
- Every screen MUST declare BOTH sets (7 states total minimum; 3 user-context + 4 data)

##### Sub-Spec Splitting Rule

- Any per-domain file with >5 High-priority FRs OR >15 total FRs OR >500 lines MUST be split into a sub-folder `wireframes/0N-[slug]/` with `00-index.md + 0M-[sub].md`.
- Sub-spec IDs globally unique (WF-XXX).

##### Gate Decision

```markdown
## Wireframes Quality Gate (split format)
- Split Format: Pass/Fail (master ≤200 lines + per-domain files + 3 cross-cutting)
- Slug Alignment: Pass/Fail (1:1 with use-cases/ and functional-requirements/)
- Screen Taxonomy: Pass/Fail (every screen assigned archetype in per-domain §B)
- Archetype Template Match: Pass/Fail (screen layout matches assigned archetype zone semantics)
- Content Zones Map: Pass/Fail (every screen has Zone A/B/C/D map matching owning UC §C and FR §B bis)
- Layout Variants: Pass/Fail (key screens with ≥Medium density have ≥1 layout variant)
- Screen Coverage: Pass/Fail (every FR has at least 1 screen)
- State Completeness: Pass/Fail (7 states per screen — 3 user-context + 4 data)
- Component Consistency: Pass/Fail (components reference `_common-components.md` not inline specs)
- Cross-Cutting Patterns: Pass/Fail (a11y / responsive / dark mode in `_app-wide-patterns.md`)
- Flow Traceability: Pass/Fail (entry/exit reference specific WF-XXX + TF-XXX from owning UC §D)
- Sub-Spec Splitting: Pass/Fail (applied where triggered, or N/A)
## Required Fixes: 1. ...
```

---

#### gate-flows — UX Flows

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/UX_Flows.md` (master index ≤200 dòng) **PLUS** `{{IDE_CONFIG_DIR}}specs/[project-name]/ux-flows/` folder (one file per PRD feature group + 3 cross-cutting files)

##### Split Format Structure (mandatory)

- Master `UX_Flows.md` exists and is ≤200 lines
- `ux-flows/` folder contains:
  - `_ux-flows-skeleton.md` (reference template, copied from template)
  - `_cross-cutting-flows.md` (multi-domain journeys — login → home → checkout)
  - `_app-wide-patterns.md` (Error / Loading / Offline / Accessibility flows — applied app-wide)
  - One `0N-[slug].md` per PRD feature group
- Per-domain files have sections A→G populated
- **Slug 1:1 with `wireframes/`** (mandatory invariant)

##### Core Content (split across master + per-domain + cross-cutting)

In **master `UX_Flows.md`**:
- §0 Document Conventions (Flow IDs, Mermaid color codes)
- §1 Project Meta (total flows, journey count, by-domain breakdown)
- §2 High-Level Journeys Summary (compact view across domains)
- §3 Domain Map (which flows touch which domain)
- §4 App-Wide Pattern Index (error/loading/offline/a11y)
- §5 Reading Order
- §6 Quality Gates
- §7 Document Version

In **per-domain `ux-flows/0N-[slug].md`**:
- §A Domain Overview (which screens participate in flows)
- §B Screen Navigation Flows (per-screen Mermaid diagrams)
- §C UX Enhancement Flows (per-screen enhancements for this domain)
- §D Cross-Domain Flows IN (flows coming into this domain from other domains)
- §E Cross-Domain Flows OUT (flows leaving this domain to other domains)
- §F Domain-Specific Error Paths
- §G Domain-Specific Recovery Paths

In **cross-cutting `_cross-cutting-flows.md`**:
- Multi-domain journeys (login → home → checkout, etc.)
- End-to-end user journeys that span 2+ domains

In **cross-cutting `_app-wide-patterns.md`**:
- Error handling flows (per screen state)
- Loading states (skeleton + spinner per flow type)
- Offline detection + queue + sync
- Accessibility flows (VoiceOver navigation, Dynamic Type, reduce motion)

##### Flow Standard

Each critical flow: start trigger, key decision points, success path, failure/recovery path, end state. Mermaid diagrams with consistent color coding.

##### Slug 1:1 Alignment (cross-doc invariant)

- For each `ux-flows/0N-[slug].md`, matching `wireframes/0N-[slug].md` MUST exist with the same slug. Mismatched = Fail.

##### Sub-Spec Splitting Rule

- Any per-domain file with >5 High-priority flows OR >15 total flows OR >500 lines MUST be split into a sub-folder `ux-flows/0N-[slug]/` with `00-index.md + 0M-[sub].md`.

##### Gate Decision

```markdown
## UX Flows Quality Gate (split format)
- Split Format: Pass/Fail (master ≤200 lines + per-domain files + 3 cross-cutting)
- Slug Alignment: Pass/Fail (1:1 with wireframes/)
- Journey Coverage: Pass/Fail (every WF-XXX screen appears in ≥1 flow — verified in master §3)
- Cross-Domain Flows: Pass/Fail (multi-domain journeys in _cross-cutting-flows.md; per-domain §D/§E cross-refs in/out)
- Error Recovery: Pass/Fail (failure paths defined per-domain §F + app-wide in _app-wide-patterns.md)
- Loading States: Pass/Fail (in _app-wide-patterns.md, applied per-domain as needed)
- Offline Support: Pass/Fail (in _app-wide-patterns.md if app supports offline)
- Accessibility Flows: Pass/Fail (in _app-wide-patterns.md, with VoiceOver / Dynamic Type / Reduce Motion)
- Navigation Consistency: Pass/Fail (per-domain flows reference screens from matching wireframes/0N-[slug].md)
- Mermaid Consistency: Pass/Fail (color coding: green=success, red=error, blue=normal, yellow=warning)
- Sub-Spec Splitting: Pass/Fail (applied where triggered, or N/A)
## Required Fixes: 1. ...
```

---

#### gate-roadmap — Implementation Roadmap

**Output:** `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md` (master index ≤200 dòng) **PLUS** `{{IDE_CONFIG_DIR}}specs/[project-name]/roadmap/` folder (one file per PRD feature group + 3 cross-cutting files)

##### Split Format Structure (mandatory)

- Master `Project_Implementation_Roadmap.md` exists and is ≤200 lines
- `roadmap/` folder contains:
  - `_roadmap-skeleton.md` (reference template, copied from template)
  - `_dependency-graph.md` (app-wide dependency graph — phases, spec → spec edges)
  - `_phase-summary.md` (consolidated phase view: phase → specs → deliverables)
  - One `0N-[slug].md` per PRD feature group
- Per-domain files have sections A→G populated
- **Slug 1:1 with `ux-flows/`** (mandatory invariant)

##### Core Content (split across master + per-domain + cross-cutting)

In **master `Project_Implementation_Roadmap.md`**:
- §0 Document Conventions (Phase, Spec, Feature IDs)
- §1 Project Meta (phase count, feature count, file count, total estimated effort)
- §2 Phase Timeline Overview (compact)
- §3 Domain Map (which feature per domain)
- §4 Dependency Graph Summary (compact, link to _dependency-graph.md for details)
- §5 Traceability Matrix Summary (compact FR/UC/WF → spec coverage)
- §6 GAP Analysis Summary (links to per-domain §G for details)
- §7 Next Spec Recommendation
- §8 Reading Order
- §9 Quality Gates
- §10 Document Version

In **per-domain `roadmap/0N-[slug].md`**:
- §A Domain Overview (which specs belong to this domain)
- §B Feature Spec Registry (per spec: screens, FRs, UCs, file count, phase)
- §C File Breakdown per Spec (per file: functions, covers FR/UC/WF)
- §D Screen→File Cross-Reference (WF → files implementing it)
- §E Phase Assignment (which phase this domain's specs land in)
- §F Cross-Domain Dependencies (this domain depends on / blocks other domains)
- §G Domain-Specific Risks + Mitigation

In **cross-cutting `_dependency-graph.md`**:
- App-wide dependency graph: phase → specs → spec-to-spec edges
- Infra specs (project-structure, shared-foundations) listed separately

In **cross-cutting `_phase-summary.md`**:
- Consolidated phase view: per phase — entry criteria, deliverables (spec list), exit criteria
- Phase count follows `project-docs-contract` scaling guidance

##### Roadmap Standards

- **project-structure = directories and files only.** Never include code in roadmap deliverables.
- **Sub-spec splitting:** Any spec with >5 FRs MUST be split into focused sub-specs. Split by sub-feature, not by layer. This rule now applies per-domain (any `roadmap/0N-[slug].md` with >5 spec-internal FRs triggers sub-spec folder structure consistent with the FR sub-spec rule).
- **Phase constraints:** Phase count follows `project-docs-contract` scaling guidance (1-2 small, 2-4 medium, 4+ large). Maximum 3 specs per phase.
- Each phase must state: entry criteria, deliverables, exit criteria (in `_phase-summary.md`).
- Dependencies must be explicit edges (spec A depends on spec B), in `_dependency-graph.md`.
- **Every feature spec must list its screens (WF-XXX).** No spec without screen mapping.
- **Every WF-XXX must map to exactly one feature spec.** No orphan screens.

##### Slug 1:1 Alignment (cross-doc invariant)

- For each `roadmap/0N-[slug].md`, matching `ux-flows/0N-[slug].md` AND `wireframes/0N-[slug].md` AND `use-cases/0N-[slug].md` AND `functional-requirements/0N-[slug].md` MUST exist with the same slug. Mismatched = Fail.

##### Traceability Chain

For every FR/UC/WF in the 5 split doc sets:
- `use-cases/0N-[slug].md §B` UC-XXX →
- `functional-requirements/0N-[slug].md §B` FR-XXX (Source UC field) →
- `wireframes/0N-[slug].md §B` WF-XXX (covered by FR) →
- `ux-flows/0N-[slug].md §B` Flow-XXX (using WF) →
- `roadmap/0N-[slug].md §B` Spec-XXX (implementing Flow + FR)

Broken chain = Fail.

##### Sub-Spec Splitting Rule

- Any per-domain file with >5 High-priority FRs OR >15 total FRs MUST be split into a sub-folder `roadmap/0N-[slug]/` with `00-index.md + 0M-[sub].md`. Sub-spec IDs globally unique (Spec-XXX).

##### Gate Decision

```markdown
## Roadmap Quality Gate (split format)
- Split Format: Pass/Fail (master ≤200 lines + per-domain files + 3 cross-cutting)
- Slug Alignment: Pass/Fail (1:1 with use-cases/, functional-requirements/, wireframes/, ux-flows/)
- Completeness: Pass/Fail (8 core areas present in master + per-domain §A→G)
- Dependency Validity: Pass/Fail (no circular deps, all edges resolve in _dependency-graph.md)
- Phase Ordering: Pass/Fail (phases follow contract scaling, max 3 specs/phase, in _phase-summary.md)
- Feature→Screen Mapping: Pass/Fail (every spec in per-domain §B lists screens)
- Screen Ownership: Pass/Fail (every WF-XXX → exactly one spec across all per-domain §B)
- File Breakdown: Pass/Fail (per-domain §C has file → functions + covers; §D has screen → files)
- Traceability Chain: Pass/Fail (FR/UC/WF → spec → file chain complete and unbroken across 5 doc sets)
- Sub-Spec Splitting: Pass/Fail (applied where triggered, or N/A; per-domain rule consistent with FR sub-spec rule)
- GAP Analysis: Pass/Fail (per-domain §G + master §6 covers all orphaned FR/UC/WF)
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

### Catalog Discipline Check (NEW — v2.0; applies to 5 catalogs)

For every `§X.Y` cited in any doc set, the citation MUST exist in the appropriate catalog:

| Doc set | Step | Catalog file |
|---------|------|--------------|
| UC | Step 3 | `use-cases/_actions-catalog.md` |
| FR | Step 4 | `functional-requirements/_nfr-catalog.md` |
| Wireframe | Step 5 | `wireframes/_app-wide-patterns.md` AND `wireframes/_common-components.md` |
| UX Flow | Step 6 | `ux-flows/_app-wide-patterns.md` |

For each citation, the cited entry MUST exist in EITHER:
- The base catalog (in `doc-templates/`), OR
- The project's local catalog Extension Log (in the project's copy of that catalog)

Run the Companion CLI to enforce per doc set:
```bash
python3 scripts/validate_project_docs.py check catalog-discipline --doc-set <uc|fr|wireframes|flows> --project <project-dir>
```

**Fail mode**: Hard fail. Cannot proceed to next step.

**Adding new entries**:
- DO NOT edit the base catalog (template).
- Add to project's local catalog Extension Log with: date, author, new entry ID, section, justification, project name.
- Validator will then accept citations to extended entries.

**Cross-catalog citation**: a UC citing `§3.7` of `_nfr-catalog.md` (wrong catalog) → fail. Each doc set has its own catalog; no cross-references allowed.

---

## Quality Gates (self-referential)

This skill has no upstream gate. It is invoked by per-doc skills and by `project-docs-review`. Its own correctness is verified by:

- Stable gate IDs (no renaming without coordinated update across all per-doc skills and `commands/ios-project-docs.md`)
- Output paths under `{{IDE_CONFIG_DIR}}specs/[project-name]/`
- Each gate's Required Fixes section is concrete (specific section + change), not vague
- Catalog Discipline Check (above) applied to all 5 doc sets that use catalogs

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
