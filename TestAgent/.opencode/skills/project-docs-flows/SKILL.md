---
name: project-docs-flows
description: Create UX_Flows.md with user journey diagrams and interaction flows. Use when mapping user journeys, documenting flows, creating navigation diagrams.
allowed-tools: Read, Write, Edit, Grep, Glob
skills: [project-docs-lifecycle, project-docs-contract, project-docs-quality-gates, ios-ui-ux]
---

# Project Docs: UX Flows

## Objective

Create `UX_Flows.md` that maps how users navigate between screens, documenting every journey, state transition, and recovery path. This document connects Wireframes screens into coherent user journeys.

## Step 1: Read Context

Gather all source documents before writing:

- **PRD** for product goals and user personas
- **Use Cases (UC)** for actor interactions and steps
- **Functional Requirements (FR)** for feature scope
- **Wireframes.md** for screen IDs (WF-XXX), layouts, and UX enhancements listed per screen

List all WF-XXX screen IDs from Wireframes. Each one must appear in at least one flow.

## Step 2: Create Directory

Follow `project-docs-lifecycle` to create the project docs directory structure if it doesn't exist.

## Step 3: Write UX_Flows.md

Use the template at `doc-templates/UX_Flows.md` as the structural foundation.

### Document Sections

1. **Introduction**: Purpose, scope, how to read flows
2. **High-Level Journeys**: Main user goals as end-to-end paths (3-5 sentence summaries)
3. **Screen Navigation Flows**: Mermaid diagrams for screen-to-screen navigation
4. **UX Enhancement Flows**: Flows for every UX enhancement listed in Wireframes.md. Reference the `ios-ui-ux` skill for detailed interaction specs on Pull-to-refresh, Skeleton loading, Empty State, Error+Retry, Haptic, Swipe, Onboarding, IAP, Alert, Dialog, Bottom Sheet, and Snackbar patterns. **Do NOT reproduce all 12 pattern specs here.** Point to the skill.
5. **Navigation Patterns**: Tab bar, modal, push, sheet patterns
6. **Error Handling**: Error recovery flows per screen
7. **Loading States**: Skeleton and spinner patterns per flow
8. **Offline Support**: Offline detection, queue, sync flows
9. **Accessibility**: VoiceOver navigation, Dynamic Type, reduced motion
10. **Flow Summary**: Table mapping every WF-XXX to its flows

### UX Enhancement Flows

For each UX Enhancement listed in Wireframes.md screens, create a dedicated flow section. Reference `ios-ui-ux` skill for the full pattern specification:

- Pull-to-refresh flow
- Skeleton loading flow
- Empty state flow
- Error + retry flow
- Haptic feedback flow
- Swipe action flow
- Onboarding enhancement flow
- IAP enhancement flow
- Alert flow
- Dialog flow
- Bottom sheet flow
- Snackbar flow

Each flow: trigger → action → feedback → resolution. Defer the detailed component-level specs to `ios-ui-ux`.

### Mermaid Diagrams

Use Mermaid flowchart syntax with color-coded nodes:

- **Green `#90EE90`**: Success / happy path
- **Red `#FFB6C1`**: Error / failure states
- **Blue `#87CEEB`**: Normal navigation
- **Yellow `#FFE4B5`**: Warning / confirmation

Example:
```mermaid
flowchart TD
    WF-001[Splash] -->|normal| WF-002[Onboarding]
    WF-002 -->|success| WF-004[Home]
    WF-004 -->|error| WF-004-ERR[Error State]
    style WF-004 fill:#90EE90
    style WF-004-ERR fill:#FFB6C1
```

### Flow ID Format

Reference screens by their Wireframes IDs (`WF-XXX`). Flow steps use the same IDs so Wireframes and Flows stay linked.

### Scaling Guidelines

- **Small apps (<10 screens)**: 2-3 high-level journeys, essential flows only
- **Medium apps (10-20 screens)**: 3-5 journeys, include secondary and error flows
- **Large apps (20+ screens)**: 5+ journeys grouped by user type, exhaustive flow coverage

## Step 4: Quality Gate

Run the `project-docs-quality-gates` skill with gate `gate-flows`. Fix any failures.

Then follow `project-docs-lifecycle` for user confirmation before marking complete.

## Non-Negotiable Rules

1. **Every WF-XXX from Wireframes appears in at least one flow.** No orphaned screens.
2. **Every critical user goal has a success path AND a recovery path.** No dead ends.
3. **Consistent Mermaid syntax.** All diagrams use the same format and color coding.
4. **UX Enhancement Flows cover every enhancement listed in Wireframes.** If a screen lists "skeleton loading" as an enhancement, there's a flow for it.
5. **No placeholder flows.** Every flow has real screens, real transitions, real outcomes.