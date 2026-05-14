---
name: project-docs-uc
description: Create Use_Cases.md with user stories, screen-context use cases, UC-to-screen mapping, and task flows. Use when defining user interactions, writing user stories, documenting scenarios, mapping UCs to screens for wireframe design.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
skills:
  - project-docs-lifecycle
  - project-docs-contract
  - project-docs-quality-gates
---

# Create Use_Cases.md

## Objective

Create `Use_Cases.md` at `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md`, documenting:
1. **User Stories (§2)**: What users want to accomplish (UC-XXX)
2. **UC → Screen Mapping (§3)**: Which UCs touch which screens — the bridge to wireframe design
3. **Screen-Context Use Cases (§4)**: What users want ON each screen — drives wireframe layout
4. **Task Flows (§5)**: Step-by-step user journeys across screens — drives UX flows

Source of truth is PRD.md. Screen inventory comes from PRD §8 Screen Inventory.

---

## Step 1: Read Context

Read `PRD.md` and extract:

- **Persona count** determines persona-based scenario sections
- **Feature count** determines user story sections (one section per feature group)
- **MVP scope** determines which UCs appear in Must-Have vs. Should-Have vs. Nice-to-Have
- **Business goals** drive prioritization
- **Screen Inventory (§8)** determines which screens exist and their purposes — REQUIRED for §3, §4, §5

If PRD.md does not exist, stop and report the gap. Never fabricate context.

---

## Step 1.5: Extract Screen Inventory

From PRD §8 Screen Inventory, list all screens with their IDs and descriptions.

If PRD does not have a Screen Inventory section, derive screens from:
- Features listed in PRD §5 (each feature typically needs 1-2 screens)
- Standard mandatory screens (Splash, Onboarding, IAP/Paywall)
- User personas and their goals

Assign WF-XXX IDs to screens. This list feeds into:
- §3 (UC → Screen Mapping)
- §4 (Screen-Context Use Cases)
- §5 (Task Flows)

These WF-XXX IDs will be finalized when Wireframes.md is created. For now, use provisional IDs based on the screen inventory order.

---

## Step 2: Create Directory

Follow `project-docs-lifecycle` Phase 2. Ensure `{{IDE_CONFIG_DIR}}specs/[project-name]/` exists before writing.

---

## Step 3: Write Use_Cases.md

Reference the template structure from `doc-templates/Use_Cases.md` for section layout.

### ID Format

- `UC-XXX` for use case stories (sequential: UC-001, UC-002)
- `AF-XXX.Y` for alternative flows (AF-001.1, AF-001.2)
- `AC-XXX.Y` for acceptance criteria (AC-001.1, AC-001.2)
- `WF-XXX` for wireframe screen references (provisional until Wireframes.md is created)
- `TF-XXX` for task flows (sequential: TF-001, TF-002)

Once assigned, IDs never change. New items get new IDs, no renumbering.

### Document Structure

1. **Introduction** (Purpose, Scope, Document Conventions)
2. **User Stories by Feature Group** (sections driven by PRD feature groups)
3. **UC → Screen Mapping** (matrix: UC → screens, and coverage: screen → UCs)
4. **Screen-Context Use Cases** (one subsection per screen: intent, primary/secondary actions, entry/exit)
5. **Task Flows** (step-by-step journeys across screens with decision points)
6. **Scenarios** (Happy Path, Edge Cases, Persona-Based)
7. **Use Case Priorities** (Must-Have / Should-Have / Nice-to-Have tables with Primary Screen column)
8. **User Journey Map** (one diagram per persona, with WF-XXX screen references)
9. **Screen-Intent Summary** (quick-reference table for wireframe designers)

### Each UC Entry Must Have

Actor (from PRD personas), goal, preconditions, main flow steps, alternative flows with AF-IDs, postconditions, acceptance criteria with AC-IDs.

**NEW — Required fields that bridge to wireframes:**
- **Screens Involved**: List of WF-XXX screens this UC touches
- **Primary Screen**: The WF-XXX screen where the main action happens
- **Entry Point**: How user reaches this UC (screen name or trigger)
- **Exit Point**: Where user goes after completing this UC

### §3: UC → Screen Mapping Rules

- Every UC must map to at least 1 screen in the **Primary Screen** column
- Primary Screen = the screen where the user performs the UC's main action
- Screens Involved = all screens the user passes through in this UC's flow
- The **Screen → UC Coverage** table (§3.2) must show every screen covering at least 1 UC
- Orphan screens (no UC) = quality gate failure
- Orphan UCs (no screen) = quality gate failure

### §4: Screen-Context Use Case Rules

For each screen, define:
- **User Intent**: First-person statement of why the user is on this screen (e.g., "I want to see what's relevant to me")
- **Primary Action**: The ONE main thing the user wants to do on this screen (becomes the CTA in wireframes)
- **Secondary Actions**: Additional actions available (1-5 per screen, become supporting UI elements)
- **Entry Points**: How users arrive at this screen (from which screens, notifications, deep links)
- **Exit Points**: Where users go from this screen
- **State Variations**: How the screen differs based on context (first visit, returning, offline, error)

### §5: Task Flow Rules

For each important user task:
- Reference specific screens (WF-XXX) and use cases (UC-XXX) in each step
- Every decision point must have an explicit recovery/alternative path
- Include **Recovery Paths** and **Alternative Paths** as separate subsections
- Every High-priority UC must be covered by at least one task flow

### Scaling

| Project Size | Features | UC Sections | Screen-Context | Task Flows | Scenarios |
|-------------|----------|-------------|-----------------|------------|-----------|
| Small | < 5 | 1-2 | 3-5 screens | 3-5 | 3-5 |
| Medium | 5-10 | 3-4 | 8-15 screens | 5-8 | 8-12 |
| Large | 10+ | 5+ | 15+ screens | 8+ | 15+ |

---

## Step 4: Quality Gate and Confirmation

1. Invoke `project-docs-quality-gates` with gate `gate-uc`
2. Fix any issues the gate raises
3. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Non-Negotiable Rules

- **Read PRD first.** No UC creation without PRD context.
- **Extract Screen Inventory early.** §3, §4, §5 all depend on knowing which screens exist.
- **No placeholders.** `[Feature]`, `[Description]`, TBD fail the quality gate.
- **Stable IDs.** UC-XXX, AF-XXX.Y, AC-XXX.Y, TF-XXX, sequential, never renumbered.
- **Every MVP feature gets at least one UC.** Check against PRD scope.
- **EARS notation for ACs.** WHEN/IF/THEN wording, concrete and testable.
- **Every UC maps to at least one screen.** Orphan UCs fail quality gate.
- **Every screen covers at least one UC.** Orphan screens fail quality gate.
- **Each screen has a Primary Action.** This drives wireframe CTA placement.
- **Task flows reference specific WF-XXX and UC-XXX IDs.** No vague "user goes somewhere" language.
- **File safety.** Write only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.