---
name: project-docs-roadmap
description: Create Project_Implementation_Roadmap.md with spec breakdown, dependency analysis, and phase planning. Use when planning implementation phases, breaking features into specs, ordering dependencies.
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

# Project Implementation Roadmap Creator

## Objective

Create `Project_Implementation_Roadmap.md` that breaks features into specs, analyzes dependencies, and assigns specs to implementation phases with topological ordering.

## Step 1: Read Context

Read all previous project docs in order:

- `PRD.md` — product vision, goals, target market
- `Project_Overview.md` — architecture, tech stack, design system
- `Use_Cases.md` — user scenarios and flows
- `Functional_Requirements.md` — FR sections and acceptance criteria
- `Wireframes.md` — screen layouts and component inventory
- `UX_Flows.md` — navigation and interaction patterns

## Step 2: Create Directory

Use the `project-docs-lifecycle` skill to create the project docs directory if it does not exist.

## Step 3: Build Spec List with Sub-Spec Splitting

Map FR sections to specs. Apply these rules:

- **FR sections with >5 requirements MUST be split into sub-specs.**
- Sub-spec naming: `[FeatureGroup]-[Subtopic]` (e.g., `Auth-SignIn`, `Auth-SignUp`).
- Always include shared infrastructure specs: `Networking`, `DataLayer`, `Navigation`.
- **Max 3 specs per phase.**
- **Minimum 10 phases total** for medium-sized projects; scale up for larger projects.

## Step 4: Dependency Analysis

Apply these six dependency rules in order:

1. **Infrastructure before features** — `shared/` directory and core modules must exist before feature code.
2. **Module before screen** — data layer before UI layer for any given feature.
3. **API contract before consumer** — backend models/interfaces before frontend consumers.
4. **Shared components before feature screens** — reusable UI components before feature-specific screens.
5. **Parent flow before child** — main navigation and list screens before detail screens.
6. **Cross-feature dependencies** — auth must precede any protected screen; session tokens before API calls.

## Step 5: Phase Assignment

- Assign specs to phases using topological order derived from the dependency graph.
- Each phase = **1 to 3 days** of work.
- No phase may contain more than 3 specs.

## Step 6: Write the Roadmap

Use the template at `doc-templates/Project_Implementation_Roadmap.md`. Include all sections:

- **Phase Timeline** — phases with specs, duration estimates, dependencies.
- **Spec Registry** — every spec with source FR section and assigned phase.
- **JSON Dependencies block** — machine-readable for `/spec` workflow consumption.
- **Dependency Graph** — Mermaid diagram showing spec ordering.
- **Traceability Matrix** — three mappings:
  - FR → Spec
  - UC → Spec
  - WF → Spec
- **Next Spec Recommendation** — which spec to start first.

**CRITICAL: The project-structure section must list directories and files ONLY. No code, no implementations, no class bodies. File paths and names only.**

## Step 7: Quality Gate and Confirmation

1. Run the `project-docs-quality-gates` skill with gate name `gate-roadmap`.
2. Per `project-docs-lifecycle`, get user confirmation before marking the roadmap as complete.

## Non-Negotiable Rules

- **project-structure** section: directories and filenames only. Zero code.
- **Sub-spec splitting**: mandatory at >5 FRs per section. No exceptions.
- **Minimum 10 phases** for medium projects.
- **Traceability matrix** must be complete: every FR, UC, and WF mapped to a spec.
- **No Python pseudocode** — use declarative dependency rules only.