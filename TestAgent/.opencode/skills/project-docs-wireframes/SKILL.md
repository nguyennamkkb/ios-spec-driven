---
name: project-docs-wireframes
description: Create Wireframes.md with UI mockups and screen layouts. Use when designing screens, creating wireframes, defining UI components.
allowed-tools: Read, Write, Edit, Grep, Glob
skills: [project-docs-lifecycle, project-docs-contract, project-docs-quality-gates, ios-components, ios-ui-ux]
---

# Project Docs: Wireframes

## Objective

Create `Wireframes.md` that maps every functional requirement to a screen with layouts, component references, and state definitions. This document is the visual blueprint connecting FRs to UI.

## Step 1: Read Context

Gather all source documents before writing:

- **PRD** for product goals and scope
- **Use Cases (UC)** for user interactions and actors
- **Functional Requirements (FR)** for specific features each screen must satisfy
- Note every FR ID, every screen mentioned, every requirement

List all FRs and map each one to at least one screen. No FR left without a screen.

## Step 2: Create Directory

Follow `project-docs-lifecycle` to create the project docs directory structure if it doesn't exist. Ensure the directory is ready before writing.

## Step 3: Write Wireframes.md

Use the template at `doc-templates/Wireframes.md` as the structural foundation. Fill it with project-specific content.

### Mandatory Screens

Regardless of app type, always include these screens:

- **Splash** (WF-001): App launch, branding, initialization check
- **Onboarding** (WF-002): First-run experience, permissions, feature introduction
- **IAP / Paywall** (WF-003): In-app purchase flow, subscription options, restore purchases

These three screens exist in every app. Add them even if the PRD doesn't explicitly mention them.

### Screen ID Format

Every screen gets an ID: `WF-XXX` (e.g., WF-001, WF-002, WF-010). Sequential numbering.

### Each Screen Section Must Have

1. **UX Enhancements**: Bulleted list of enhancements for this screen (e.g., skeleton loading, pull-to-refresh, haptic feedback). These feed into the UX_Flows document.
2. **Layout**: ASCII art mockup showing the visual arrangement of components
3. **Components**: Reference components from the `ios-components` skill. Name the component type and variant, don't reinvent. Examples: `Navigation → NavStandard`, `Buttons → BtnPrimary`, `Lists → ListStandard`.
4. **States**: Define four states for every screen:
   - **Loading**: Skeleton or spinner state
   - **Empty**: What the user sees with no data
   - **Error**: Error message with recovery action
   - **Success**: Happy path, data populated
5. **User Flow**: Reference to the flow ID this screen belongs to (links to UX_Flows.md)

### Common Components Section

Add a section listing common components used across screens. **Do NOT reproduce the full component catalog.** Reference the `ios-components` skill for detailed specs on:

- Navigation (NavStandard, NavSearch, NavLargeTitle, etc.)
- Buttons (BtnPrimary, BtnSecondary, BtnDestructive, etc.)
- Text Fields (TFField, TFSearch, TFSecure, etc.)
- Cards (CardStandard, CardFeatured, CardCompact, etc.)
- Lists (ListStandard, ListToggle, ListSwipe, etc.)
- Alerts (AlertSingle, AlertMulti, AlertDestructive, etc.)
- Dialogs (DialogStandard, DialogForm, DialogAction, etc.)
- Bottom Sheets (SheetStandard, SheetAction, SheetForm, etc.)
- Snackbars (SnackbarInfo, SnackbarSuccess, SnackbarError, etc.)

### Design System Section

Reference the `ios-ui-ux` skill for:

- Color palette and theming rules
- Typography scale (headers, body, captions)
- Spacing and padding standards
- Icon guidelines

**Do NOT hardcode iOS colors or font sizes here.** Point to the skill.

### Scaling Guidelines

- **Small apps (<10 screens)**: 5-8 essential screens, cover all MVP FRs
- **Medium apps (10-20 screens)**: 10-20 screens, include secondary flows
- **Large apps (20+ screens)**: Exhaustive coverage of every screen, every state, every edge case

## Step 4: Quality Gate

Run the `project-docs-quality-gates` skill with gate `gate-wireframes`. Fix any failures.

Then follow `project-docs-lifecycle` for user confirmation before marking complete.

## Non-Negotiable Rules

1. **Every MVP FR maps to at least one screen.** If an FR exists, a screen must represent it.
2. **Every screen has an FR reference.** No screens without purpose.
3. **No placeholder screens.** Every screen has real layout, real components, real states.
4. **Mandatory screens** (Splash, Onboarding, IAP) always included.
5. **Components reference ios-components skill.** Never define component specs inline.