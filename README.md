<a id="readme-top"></a>

[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]

<div align="center">
  <h1 align="center">iOS Spec-Driven Development Toolkit</h1>
  <p align="center">
    English | <a href="README.vi.md">Tiếng Việt</a>
    <br />
    <br />
    A production-oriented workflow kit for Claude Code and OpenCode.
    <br />
    Move from idea to implementation with clear artifacts: requirements -> design -> tasks -> code.
    <br />
    <br />
    <a href="https://github.com/nguyennamkkb/ios-spec-driven"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="https://github.com/nguyennamkkb/ios-spec-driven/issues">Report Bug</a>
    ·
    <a href="https://github.com/nguyennamkkb/ios-spec-driven/issues">Request Feature</a>
  </p>
</div>

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li><a href="#about">About</a></li>
    <li><a href="#why-it-works">Why It Works</a></li>
    <li><a href="#three-orchestrator-architecture">3-Orchestrator Architecture</a></li>
    <li><a href="#workflow-modes">Workflow Modes</a></li>
    <li><a href="#what-you-get">What You Get</a></li>
    <li><a href="#getting-started">Getting Started</a></li>
    <li><a href="#delivery-artifacts">Delivery Artifacts</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contact">Contact</a></li>
  </ol>
</details>

## About

Many AI coding sessions lose quality at handoff: requirements are vague, design decisions are scattered, and implementation is hard to validate.

This toolkit introduces a disciplined execution model for iOS teams:

- define outcomes before coding
- convert outcomes into structured specs
- map implementation tasks to acceptance criteria
- execute with consistent standards and review checkpoints

It supports both new product definition and feature-by-feature delivery in existing codebases.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Why It Works

- **3-Orchestrator architecture** provides clear handoff points between project definition, spec creation, and execution
- **Traceable specs** that connect requirements, design, and tasks
- **Reusable standards** for architecture, UI components, testing, and execution flow
- **Dual-IDE support** with automatic template transformation for Claude Code and OpenCode
- **Agentized workflow** that keeps progress predictable across team members

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## 3-Orchestrator Architecture

The toolkit is organized around **3 Primary Orchestrators** that manage distinct phases of the development lifecycle:

```
┌─────────────────────────────────────────────────────────────────┐
│                    3-ORCHESTRATOR WORKFLOW                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐    ┌──────────────────┐    ┌─────────────┐│
│  │ Project Docs      │───>│ Spec Creation    │───>│ Execution   ││
│  │ Orchestrator      │    │ Orchestrator     │    │ Orchestrator││
│  └──────────────────┘    └──────────────────┘    └─────────────┘│
│           │                       │                      │       │
│           ▼                       ▼                      ▼       │
│    PRD → Overview          requirements          implementation │
│    Use Cases → FR          design.md               verification  │
│    Wireframes → UX Flows   tasks.md                  archive     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Orchestrator Responsibilities

| Orchestrator | Phase | Output | Invokes |
|--------------|-------|--------|---------|
| `project-docs-orchestrator` | Project Definition | PRD + 5 project docs | `project-docs-*-creator` agents |
| `spec-orchestrator` | Feature Specification | requirements + design + tasks | `spec-creator-*` agents |
| `execution-orchestrator` | Implementation | Working code + tests | `executor-*` agents |

### Orchestrator Handoff

Orchestrators explicitly hand off to each other at completion:

1. **Project Docs → Spec**: After PRD + 5 docs complete, offers to create first feature spec
2. **Spec → Execution**: After requirements + design + tasks approved, offers to start implementation
3. **Execution → Archive**: After implementation verified, offers to archive or start next feature

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Workflow Modes

### Mode 1: Full Project Documentation (new products)

Use when starting from an idea and you need market-backed documentation before implementation.

```text
@project-docs-orchestrator Create complete documentation for [project name]
```

Example:

```text
@project-docs-orchestrator Create complete documentation for fitness tracking app
```

**Workflow:**
1. PRD (market research, competitors, MVP scope)
2. Project_Overview.md (vision, architecture)
3. Use_Cases.md (user stories)
4. Functional_Requirements.md (feature specs)
5. Wireframes.md (UI mockups)
6. UX_Flows.md (user journeys)

### Mode 2: Feature Specification (existing products)

Use to create executable specs for a feature before implementation.

```text
@spec-orchestrator Create spec for [feature name]
```

Example:

```text
@spec-orchestrator Create spec for user-authentication feature
```

**Workflow:**
1. requirements.md (user stories, acceptance criteria)
2. design.md (architecture, components)
3. tasks.md (implementation checklist)

### Mode 3: Feature Implementation

Use when spec is complete and ready to implement.

```text
@execution-orchestrator Implement [feature name]
```

Example:

```text
@execution-orchestrator Implement user-authentication in autopilot mode
```

**Workflow:**
1. Validate spec readiness
2. Execute tasks (autopilot or manual mode)
3. Run phase gates (build, test, traceability)
4. Verify implementation
5. Archive or continue to next feature

### Mode 4: Quick Implementation (small changes)

Fast path for small features without full spec workflow.

```text
@executor-quick Implement [small feature description]
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## What You Get

### 18 Specialized Skills

| Skill | Purpose |
|---|---|
| `project-docs-contract` | PRD-first project documentation workflow contract |
| `spec-creation-contract` | Feature-spec workflow contract (requirements → design → tasks) |
| `execution-contract` | Implementation workflow with phase gates |
| `quality-gate-prd` | PRD quality gate (Core-8 + evidence + mobile constraints) |
| `quality-gate-overview` | Project overview quality boundary |
| `quality-gate-use-cases` | Use case quality and scenario coverage |
| `quality-gate-functional-requirements` | Functional requirement clarity |
| `quality-gate-wireframes` | Wireframe quality standards |
| `quality-gate-ux-flows` | UX flow completeness |
| `uiux-analysis-contract` | UI/UX analysis output contract (strict output format) |
| `quality-gate-ux-flows` | UX flow completeness |
| `ios-architecture` | MVVM, Clean Architecture, SwiftUI patterns |
| `ios-components` | Reusable UI component standards |
| `ios-ui-ux` | UX patterns and accessibility |
| `ios-debug` | Debugging and performance optimization |
| `mcp-xcode` | Build, test, simulator, analysis |
| `mcp-figma` | Figma extraction and design handoff |
| `dev-spec-driven` | Legacy skill for backward compatibility |

### 17 Workflow Agents

#### Primary Orchestrators (3)

| Agent | Mode | Purpose |
|---|---|---|
| `project-docs-orchestrator` | primary | Orchestrates PRD + 5-document project flow |
| `spec-orchestrator` | primary | Orchestrates requirements → design → tasks |
| `execution-orchestrator` | primary | Orchestrates implementation → verification → archive |

#### Project Documentation Agents (7)

| Agent | Output |
|---|---|
| `project-docs-prd-creator` | `PRD.md` |
| `project-docs-overview-creator` | `Project_Overview.md` |
| `project-docs-uc-creator` | `Use_Cases.md` |
| `project-docs-fr-creator` | `Functional_Requirements.md` |
| `project-docs-wireframes-creator` | `Wireframes.md` |
| `project-docs-flows-creator` | `UX_Flows.md` |
| `project-docs-review` | Cross-document review |

#### Spec Creation Agents (3)

| Agent | Output |
|---|---|
| `spec-creator-requirements` | `requirements.md` |
| `spec-creator-design` | `design.md` |
| `spec-creator-tasks` | `tasks.md` |

#### Execution Agents (3)

| Agent | Purpose |
|---|---|
| `executor-implement` | Execute tasks with build verification |
| `executor-verify` | Verify implementation against specs |
| `executor-quick` | Quick implementation for small scope |

#### Refinement Agents (2)

| Agent | Purpose |
|---|---|
| `spec-refiner-impact` | Route spec refinement by impact |
| `spec-refiner-patch` | Apply minor spec patches |

#### UI/UX Analysis Agent (1)

| Agent | Purpose |
|---|---|
| `spec-uiux-analyzer` | Deep wireframe analysis with WCAG 2.1, heuristics, micro-interactions |

### Shared Guides

- `COMPONENT_FORMAT.md` - UI component standards
- `PBT_GUIDE.md` - Property-based testing guide
- `PARALLEL_EXECUTION_GUIDE.md` - Parallel task execution
- `SPEC_WORKFLOW_GUIDE.md` - Complete workflow reference
- `AGENT_COMPATIBILITY_CHECKLIST.md` - Agent authoring guidelines

### Design Style System (DSS)

- DSS in this toolkit means shared UI style tokens and usage conventions, not overall system architecture design.
- Runtime style tokens are managed in `shared/Styles/` (for example: `AppColors.swift`, `AppFonts.swift`, `AppSpacing.swift`).
- `COMPONENT_FORMAT.md` defines style usage conventions and code patterns for consistent UI implementation.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Getting Started

### Prerequisite

- Install [uv](https://docs.astral.sh/uv/getting-started/installation/)

### Install for Claude Code

```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven ios-spec-driven install --ide claude
```

### Install for OpenCode

```bash
uvx --from git+https://github.com/nguyennamkkb/ios-spec-driven ios-spec-driven install --ide opencode
```

### Configure Figma Token (Framelink MCP)

After installation, replace `YOUR_FIGMA_TOKEN` with your own personal access token:

- Claude Code: `.mcp.json`
- OpenCode: `.opencode/opencode.json`

How to create a Figma token:

- Follow Figma guide: https://help.figma.com/hc/en-us/articles/8085703771159-Manage-personal-access-tokens
- Required permissions: **File content (read)** and **Dev resources (read)**

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Delivery Artifacts

### Full Project Documentation Output

```text
[.claude|.opencode]/specs/[project-name]/
  PRD.md
  Project_Overview.md
  Use_Cases.md
  Functional_Requirements.md
  Wireframes.md
  UX_Flows.md
```

### Feature Specification Output

```text
[.claude|.opencode]/specs/[feature-name]/
  requirements.md
  design.md
  tasks.md
  spec-state.json    # Workflow state tracking
```

### Implementation Output

```text
  Source files (Swift)
  Test files
  Updated spec-state.json (stage: done)
```

### Complete Delivery Sequence

```text
Idea
  -> @project-docs-orchestrator
       -> PRD + Project Docs
            -> @spec-orchestrator
                 -> requirements + design + tasks
                      -> @execution-orchestrator
                           -> implementation + verification
                                -> Archive / Next Feature
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Roadmap

- [x] 3-Orchestrator architecture (project-docs, spec, execution)
- [x] Standardized naming convention for agents and skills
- [x] Task permissions for orchestrator security
- [ ] Improve automated tests for installer and template transformations
- [ ] Introduce release channels (`stable` and `dev`)
- [ ] Expand docs for multilingual team onboarding
- [ ] Extend validation for full project-document workflows

See [open issues](https://github.com/nguyennamkkb/ios-spec-driven/issues) for ongoing discussions.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contact

Nguyen Nam - nguyennamkkb@gmail.com

Project Link: [https://github.com/nguyennamkkb/ios-spec-driven](https://github.com/nguyennamkkb/ios-spec-driven)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS -->
[contributors-shield]: https://img.shields.io/github/contributors/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[contributors-url]: https://github.com/nguyennamkkb/ios-spec-driven/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[forks-url]: https://github.com/nguyennamkkb/ios-spec-driven/network/members
[stars-shield]: https://img.shields.io/github/stars/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[stars-url]: https://github.com/nguyennamkkb/ios-spec-driven/stargazers
[issues-shield]: https://img.shields.io/github/issues/nguyennamkkb/ios-spec-driven.svg?style=for-the-badge
[issues-url]: https://github.com/nguyennamkkb/ios-spec-driven/issues
