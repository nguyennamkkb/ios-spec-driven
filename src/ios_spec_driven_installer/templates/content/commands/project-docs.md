---
description: Create project documentation (PRD, Overview, Use Cases, FR, Wireframes, UX Flows)
agent: project-docs-orchestrator
---

@project-docs-orchestrator

Create full project documentation for $ARGUMENTS.

This will create:
1. PRD.md - Market research, competitors, product strategy, MVP scope
2. Project_Overview.md - High-level vision and architecture
3. Use_Cases.md - User stories and scenarios
4. Functional_Requirements.md - Detailed feature specifications
5. Wireframes.md - UI mockups and screen layouts
6. UX_Flows.md - User journey diagrams

Output directory: {{IDE_CONFIG_DIR}}specs/$ARGUMENTS/

Mode: fast (default)
