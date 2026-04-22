---
name: project-docs-prd
description: Create PRD.md through interactive discovery and market research. Use when creating PRD, conducting market analysis, defining product strategy.
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - WebSearch
  - WebFetch
skills:
  - project-docs-lifecycle
  - project-docs-contract
  - project-docs-quality-gates
---

# Create PRD.md

## Objective

Create a PRD.md through interactive discovery and market research. Every claim must be backed by verifiable sources. No fabricated data.

## Phase 1: Discovery

Ask the user these 5 questions. Wait for all answers before proceeding.

1. **Target users** who are they and what do they care about?
2. **Problem** what pain point are you solving?
3. **Core action** what is the one thing users must accomplish?
4. **Success metrics** how will you know this worked?
5. **Similar apps** what existing apps do you admire or compete with?

Do not skip ahead. The user's answers drive everything that follows.

## Phase 2: Market Research

Using the user's answers, gather competitive intelligence:

- Identify 3 to 5 competitors from the user's list plus your own search
- Pull data from 5 to 8 distinct sources
- Use `WebSearch` for broad queries, `WebFetch` for specific URLs
- For app store intelligence, try SensorTower, AppMagic, or AppTweak public pages
- Record every source URL for the Evidence Table

### Evidence Table

| Claim | Source | URL | Date |
|-------|--------|-----|------|
| ... | ... | ... | ... |

Every factual claim in the PRD must have a row here. If you cannot find a source, label the claim "unverified" and flag it for the user.

## Phase 3: Write PRD

Create the PRD at `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md`.

Reference the template structure from `doc-templates/PRD.md` for section layout.

### PRD Sections

The PRD includes all 14 sections covering:
- Executive Summary, User Research, Competitive Analysis
- Product Vision, Features & Scope, User Flows
- Technical Specifications, Screen Inventory, Business Model
- Success Metrics, Risks, Out of Scope, Timeline, Appendix

Replace `[project-name]` with the actual project directory name.

## Phase 4: Quality Gate and Confirmation

1. Run the PRD quality gate: invoke `project-docs-quality-gates` with gate `gate-prd`
2. Fix any issues the gate raises
3. Follow `project-docs-lifecycle` to present the draft for user confirmation before marking complete

## Non-negotiable Rules

- **Ask discovery questions first.** No research before the user answers.
- **Wait for answers.** Do not guess or fill in answers yourself.
- **No invented data.** Every number, ranking, and market claim needs a real source. If you cannot find one, say so.