# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.0] - 2026-09-29

### Added — 8-Stage Project Docs Pipeline (baseline)

- **Stage 1 PRD** (`project-docs-prd`): `PRD.md` incl. Product Truth §5 + project state init (`.project-docs-state.json`, v5 schema)
- **Stage 2 overview** (`project-docs-prd`): `Overview.md` (standalone; skipped iff size=small + user confirm)
- **Stage 3 design-direction** (`project-docs-design-direction` → `project-docs-ui`): `Design_Direction.md` §§1–7 (concept collection + Identity Statement + rejected archive + UI direction + VD annex + Checklist)
- **Stage 4 screenFeature** (`project-docs-wireframes`): `Feature_Screen.md` per screen (`FS-XXX`)
- **Stage 5 function** (`project-docs-fr`): `Functional_Requirements.md` + `functional-requirements/` (`FR-XXX`; Layout Leakage Test + live batch-audit tool)
- **Stage 6 wireframe** (`project-docs-wireframes`): `Wireframes.md` + `wireframes/` (Low-Fi concepts + Functional Prototype Sprint + UX Direction Gate + `WF-XXX` allocation)
- **Stage 7 UX FLOW** (`project-docs-flows`): `UX_Flows.md` + `ux-flows/` (`TF-XXX`/`SF-XXX` allocated here only)
- **Stage 8 RoadMap** (`project-docs-roadmap`): `Project_Implementation_Roadmap.md` + `roadmap/` (UI-direction approval is a hard prerequisite)
- **State schema v5** (`project-docs-state-v5`): `design_direction.{concept_direction, status, confirmed_at}` + `featurescreen.{status, confirmed_at}` + `checklists.*` (8 docs) + `validator_runs`
- **Checklist validation**: every template carries a `## Checklist` section; unchecked REQUIRED holds progression
