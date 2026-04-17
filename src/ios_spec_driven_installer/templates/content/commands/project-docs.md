---
description: Create project documentation (PRD, Overview, Use Cases, FR, Wireframes, UX Flows, Roadmap)
allowed-tools: Read, Write, Edit, Grep, Glob, WebSearch, WebFetch
---

Load skill `project-docs-workflow` and follow its instructions.

Create full project documentation for $ARGUMENTS.

## Documents Created

1. **PRD.md** - Market research, competitors, product strategy, MVP scope
2. **Project_Overview.md** - High-level vision and architecture
3. **Use_Cases.md** - User stories and scenarios
4. **Functional_Requirements.md** - Detailed feature specifications
5. **Wireframes.md** - UI mockups and screen layouts
6. **UX_Flows.md** - User journey diagrams
7. **Project_Implementation_Roadmap.md** - Spec breakdown, phases, dependencies

Output directory: `{{IDE_CONFIG_DIR}}specs/$ARGUMENTS/`

## Modes

- **fast** (default) - Lite PRD, streamlined docs
- **strict** - Full PRD, comprehensive docs with approval gates

## Usage

```
/project-docs MyProjectName
/project-docs MyProjectName --mode strict
```