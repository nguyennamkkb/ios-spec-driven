---
name: project-docs-roadmap
description: Create Project_Implementation_Roadmap.md with spec breakdown, dependency analysis, and phase planning. Use when planning implementation phases, breaking features into specs, ordering dependencies.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Project_Implementation_Roadmap.md` — Roadmap template
2. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
3. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (scaling, sub-spec rules)
4. `{{IDE_CONFIG_DIR}}skills/project-docs-quality-gates/SKILL.md` — Quality gate skill

## Non-Negotiable Rules

- `project-structure` section: directories and filenames ONLY. Zero code.
- Sub-spec splitting: MANDATORY at >5 FRs per section. No exceptions.
- Phase count: follow `project-docs-contract` scaling guidance (1-2 small, 2-4 medium, 4+ large).
- Traceability matrix MUST be complete: every FR, UC, and WF mapped to a spec.
- Every FR/UC/WF MUST be covered by at least one file in the File Breakdown. Zero orphans.
- File Breakdown MUST use real project paths and real function/component names. No placeholders like "function1()".
- Functions/components in each file MUST be meaningful — not "function1()" but "validateEmail(), loginUser()".
- MUST NOT include Python pseudocode — use declarative dependency rules only.
- Write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.

# Project Implementation Roadmap Creator

## When to Use

- All seven upstream project docs are approved (PRD → UX Flows)
- Need to break features into implementation specs and assign to phases
- Need topological ordering of specs based on dependencies

## Objective

Create `Project_Implementation_Roadmap.md` that breaks features into specs, analyzes dependencies, and assigns specs to implementation phases with topological ordering.

## Prerequisites

All previous project docs must exist in `{{IDE_CONFIG_DIR}}specs/[project-name]/`:
- `PRD.md`
- `Project_Overview.md`
- `Use_Cases.md`
- `Functional_Requirements.md`
- `Wireframes.md`
- `UX_Flows.md`

---

## Workflow

### Step 1: Read Context

Read all previous project docs in order:

- `PRD.md` — product vision, goals, target market
- `Project_Overview.md` — architecture, tech stack, design system
- `Use_Cases.md` — user scenarios and flows
- `Functional_Requirements.md` — FR sections and acceptance criteria
- `Wireframes.md` — screen layouts and component inventory
- `UX_Flows.md` — navigation and interaction patterns

### Step 2: Create Directory

Ensure the project docs directory exists: `{{IDE_CONFIG_DIR}}specs/[project-name]/`. Create it with `mkdir -p` if missing.

### Step 3: Build Spec List with Sub-Spec Splitting

Map FR sections to specs. Apply these rules:

- **FR sections with >5 requirements MUST be split into sub-specs.**
- Sub-spec naming: `[FeatureGroup]-[Subtopic]` (e.g., `Auth-SignIn`, `Auth-SignUp`).
- Always include shared infrastructure specs: `Networking`, `DataLayer`, `Navigation`.
- **Max 3 specs per phase.**
- Phase count follows `project-docs-contract` scaling guidance: 1-2 (small), 2-4 (medium), 4+ (large). Scale by domain complexity, not just feature count.

### Step 3b: File-Level Breakdown per Spec

For every spec in the list, enumerate every file that will be created. Each file entry MUST include:

- **File path** — relative to project root (e.g., `Features/Auth/Models/User.swift`)
- **Key functions/classes** — what public symbols will exist in that file
- **Covers** — which FR-XXX, UC-XXX, WF-XXX this file satisfies

Rules:
- Every FR must appear in at least one file's "Covers".
- Every UC must appear in at least one file's "Covers".
- Every WF must appear in at least one file's "Covers".
- A file can cover multiple FRs/UCs/WFs if they are related.
- If a FR/UC/WF has zero files assigned → flag as **GAP** in the roadmap.
- File paths MUST use the actual project directory structure from `Project_Overview.md`.

Format for each spec:
```
Spec: [spec-id]
Files:
  [file-path-1]
    Functions: [function1(), function2(), ...]
    Covers: FR-XXX, UC-XXX
  [file-path-2]
    Components: [ComponentName1, ComponentName2]
    Covers: WF-XXX, UC-XXX
```

### Step 4: Dependency Analysis

Apply these six dependency rules in order:

1. **Infrastructure before features** — `shared/` directory and core modules must exist before feature code.
2. **Module before screen** — data layer before UI layer for any given feature.
3. **API contract before consumer** — backend models/interfaces before frontend consumers.
4. **Shared components before feature screens** — reusable UI components before feature-specific screens.
5. **Parent flow before child** — main navigation and list screens before detail screens.
6. **Cross-feature dependencies** — auth must precede any protected screen; session tokens before API calls.

### Step 5: Phase Assignment

- Assign specs to phases using topological order derived from the dependency graph.
- Each phase = **1 to 3 days** of work.
- No phase may contain more than 3 specs.

### Step 6: Write the Roadmap

Use the template at `doc-templates/Project_Implementation_Roadmap.md`. Include all sections:

- **Phase Timeline** — phases with specs, duration estimates, dependencies.
- **Spec Registry** — every spec with source FR section and assigned phase.
- **JSON Dependencies block** — machine-readable for `/spec` workflow consumption.
- **Dependency Graph** — Mermaid diagram showing spec ordering.
- **Traceability Matrix** — three mappings:
  - FR → Spec → File — each FR mapped to a spec and the specific file implementing it
  - UC → Spec → Screen (WF) — each UC mapped to a spec and its corresponding WF screen
  - WF → Spec → Component — each WF mapped to a spec and its specific component/view
  - GAP Report — list of FR/UC/WF with no file covering them
- **File Breakdown** — table listing all files with their FR/UC/WF references
- **GAP Analysis** — FR/UC/WF with no file assigned
- **Next Spec Recommendation** — which spec to start first.

**CRITICAL: The project-structure section must list directories and files ONLY. No code, no implementations, no class bodies. File paths and names only.**

**CRITICAL: File paths in the File Breakdown MUST use the actual project directory structure from Project_Overview.md (e.g., `Features/Auth/ViewModels/LoginViewModel.swift`), not generic names.**

### Step 7: Quality Gate and Confirmation

1. Run the `project-docs-quality-gates` skill with gate name `gate-roadmap`.
2. Per `project-docs-lifecycle`, get user confirmation before marking the roadmap as complete.

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-roadmap` | `project-docs-quality-gates` | Every FR/UC/WF → spec → file; no orphans; project-structure has no code; sub-spec split applied at >5 FRs |

---

## Error Handling

- **Missing upstream doc**: stop. Direct user to complete the missing step before roadmap.
- **Orphan FR/UC/WF in traceability matrix**: add to file breakdown or flag as GAP.
- **Phase with >3 specs**: split into multiple phases.
- **Code in project-structure section**: strip code, keep paths only.
- **Quality gate failure**: revise, re-run gate.

---

## Output Contract

- File: `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Implementation_Roadmap.md`
- Sections: Phase Timeline, Spec Registry, JSON Dependencies, Dependency Graph, Traceability Matrix (6 mappings), File Breakdown, GAP Analysis, Next Spec Recommendation
- All FR/UC/WF covered by at least one file
- File Breakdown uses real project paths from Project_Overview.md
