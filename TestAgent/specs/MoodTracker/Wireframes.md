# MoodTracker — Wireframes
> **Master Index** — read first.
> Per-domain wireframes live in `./wireframes/`.
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns (a11y / responsive / dark mode / assets / Figma): `./wireframes/_app-wide-patterns.md`.
> Note on template mapping: per-domain files follow the owning skill's §A–G (A Domain+Sources, B Divergent Concepts, C Low-Fi Evidence, D Prototype Sprint, E Comparison, F Gate, G Approved Wireframes). Checklist §5 items naming §C/§D/§E/F/G verify against that same structure.
---
## §0. Document Conventions
| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `WF-XXX` | Wireframe Screen | Sequential, globally unique, never renumbered | WF-004 |
| **Archetype** | One of: Discovery / Action / Consumption / Management / Social | Defines zone semantics per `Archetype Zone Override Table` | Discovery |
| **Density** | Dense (6+ zones) / Medium (3-5) / Light (1-2) | Drives variant requirement | Medium |
| **VH** | Visual Hierarchy | #1 / #2 / #3 / #4 — eye-priority order | #1 = hero |
| **Zone** | Content zone | A (Hero) / B (Engagement) / C (Discovery) / D (Utility) — semantics depend on archetype | Zone A |
**Stable IDs**: once assigned, never change.
**Token paths**: all visual properties reference Stage-3 tokens (`${ink}`, `${paper-bg}`, `${primary}`, … from `Design_Direction.md` §5). Never hardcode hex/rgba.
---
## §1. Project Meta
| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Design System Selected | FUNCTIONAL_MINIMALISM (+MOTION_FIRST motion axis per Design_Direction §4 Blend) |
| Primary Device Target | iPhone 14, 390×844, iOS 17.0 |
| Secondary Device Targets | iPad (520pt centered column), SE (compact single column) |
| Total Screens (auto-count) | 25 (WF-001 → WF-025) |
| Screen Archetype Distribution | 7 Discovery, 6 Action, 5 Consumption, 6 Management, 1 Social |
| Screen Density Distribution | 0 Dense, 9 Medium, 16 Light |
| Last Updated | 2026-10-04 |
| Status | Approved (6 gates, §4) |
---
## §2. Domain Map
> One wireframe domain per PRD feature group. **Slug 1:1 with `functional-requirements/`, `ux-flows/`, `roadmap/`**.
| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|--------------------|-------|
| 01 | `wireframes/01-check-in-and-logging.md` | Check-In and Logging | §5 | 5 (WF-002 → WF-006) | Action | Designer |
| 02 | `wireframes/02-history-and-journal.md` | History and Journal | §5 | 4 (WF-007 → WF-010) | Management | Designer |
| 03 | `wireframes/03-insights-and-charts.md` | Insights and Charts | §5 | 5 (WF-011 → WF-015) | Discovery | Designer |
| 04 | `wireframes/04-ai-guidance.md` | AI Guidance | §5 | 4 (WF-016 → WF-019) | Discovery | Designer |
| 05 | `wireframes/05-engagement-and-habit.md` | Engagement and Habit | §5 | 3 (WF-020 → WF-022) | Management | Designer |
| 06 | `wireframes/06-account-and-growth.md` | Account and Growth | §5 | 4 (WF-001, WF-023 → WF-025) | Action | Designer |
**Reading order** = PRD feature-group order (PRD §5).
---
## §3. Screen Inventory Summary
> Compact table grouping all screens by domain. Full per-screen wireframes live in `wireframes/0N-[slug].md` §G.
| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner UC | Owner FR |
|------------------|-------------|-----------|---------|--------|----------|----------|
| WF-001 | Onboarding | Discovery | Light | `06-account-and-growth` | UC-022 | FR-022 |
| WF-002 | Check-In Home | Action | Medium | `01-check-in-and-logging` | UC-001 | FR-001 |
| WF-003 | Emotion Picker | Action | Light | `01-check-in-and-logging` | UC-001 | FR-001 |
| WF-004 | Energy Picker | Action | Light | `01-check-in-and-logging` | UC-002 | FR-002 |
| WF-005 | Tags and Note | Action | Medium | `01-check-in-and-logging` | UC-003 | FR-003 |
| WF-006 | Check-In Confirmation | Consumption | Light | `01-check-in-and-logging` | UC-001 | FR-001 |
| WF-007 | History Timeline | Management | Medium | `02-history-and-journal` | UC-006 | FR-006 |
| WF-008 | Calendar Heat | Management | Light | `02-history-and-journal` | UC-007 | FR-007 |
| WF-009 | Entry Detail | Consumption | Light | `02-history-and-journal` | UC-009 | FR-009 |
| WF-010 | Search and Filter | Management | Medium | `02-history-and-journal` | UC-008 | FR-008 |
| WF-011 | Trend Dashboard | Discovery | Medium | `03-insights-and-charts` | UC-010 | FR-010 |
| WF-012 | Emotion Distribution | Discovery | Light | `03-insights-and-charts` | UC-011 | FR-011 |
| WF-013 | Energy Correlation | Discovery | Medium | `03-insights-and-charts` | UC-012 | FR-012 |
| WF-014 | Tag Correlation | Discovery | Medium | `03-insights-and-charts` | UC-013 | FR-013 |
| WF-015 | Weekly Report | Consumption | Light | `03-insights-and-charts` | UC-014 | FR-014 |
| WF-016 | AI Insight Feed | Discovery | Medium | `04-ai-guidance` | UC-015 | FR-015 |
| WF-017 | Ask-AI Chat | Social | Medium | `04-ai-guidance` | UC-016 | FR-016 |
| WF-018 | Pattern Alert Detail | Consumption | Light | `04-ai-guidance` | UC-017 | FR-017 |
| WF-019 | Tips Library | Discovery | Light | `04-ai-guidance` | UC-018 | FR-018 |
| WF-020 | Reminder Settings | Management | Light | `05-engagement-and-habit` | UC-019 | FR-019 |
| WF-021 | Streaks and Milestones | Discovery | Light | `05-engagement-and-habit` | UC-020 | FR-020 |
| WF-022 | Widget Gallery | Consumption | Light | `05-engagement-and-habit` | UC-021 | FR-021 |
| WF-023 | Paywall | Action | Medium | `06-account-and-growth` | UC-023 | FR-023 |
| WF-024 | Settings and Data | Management | Light | `06-account-and-growth` | UC-024 | FR-024 |
| WF-025 | Health Sync | Management | Light | `06-account-and-growth` | UC-025 | FR-025 |
**Owner UC / Owner FR** columns cite split-format files:
- `PRD.md §5 UC-XXX`
- `functional-requirements/0N-[slug].md §B FR-XXX`
---
## §4. UX Direction Gate Results
| Domain | Prototype coverage | Evidence status | Winning concepts | Gate |
|--------|-------------------|-----------------|------------------|------|
| 01 | Core 3×2 candidates; supporting direct | §B 13 concepts, §C checked, §D 6 candidates | FS-002 A, FS-003 A, FS-004 A, FS-005 A, FS-006 A | Approve |
| 02 | Supporting 3×2 candidates; 1 commodity skipped | §B 6 concepts, §C checked, §D 6 candidates | FS-007 A, FS-009 A, FS-010 A | Approve |
| 03 | Core 1×2 + supporting 2×1 candidates; 2 inherited | §B 7 concepts, §C checked, §D 4 candidates | FS-011 A, FS-013 A, FS-014 A | Approve |
| 04 | Core 1×2 + supporting 1×2 candidates; 2 inherited | §B 5 concepts, §C checked, §D 4 candidates | FS-016 A, FS-017 A | Approve |
| 05 | Supporting 1×2 candidates; 2 commodity skipped | §B 2 concepts, §C checked, §D 2 candidates | FS-020 A | Approve |
| 06 | Supporting 1×2 candidates; 3 commodity skipped | §B 2 concepts, §C checked, §D 2 candidates | FS-023 A | Approve |
Stress tests: Remove 30% + Power User recorded per domain in §E. No USER OVERRIDE anywhere.
---
## §5. Checklist
> Self-verify AFTER writing each per-domain file. Unchecked item = ask user, never invent.
### ✅ Checklist (self-verify — unchecked = ask user, never invent)
#### Master Index Structural
- [x] **[REQUIRED]** Master file ≤ 200 lines (this file) (§5)
- [x] **[REQUIRED]** §0 Document Conventions includes: WF-XXX, Archetype (5 options), Density (3 options), Visual Hierarchy #1-#4, Content Zones A/B/C/D (§5)
- [x] **[REQUIRED]** §1 Project Meta filled: Design System Selected (token file name), Primary Device Target, Secondary Device Targets, Total Screens, Screen Archetype Distribution, Screen Density Distribution (§5)
- [x] **[REQUIRED]** §2 Domain Map: one row per `wireframes/0N-*.md` file with Screens Owned + Primary Archetype + Owner (§5)
- [x] **[REQUIRED]** §3 Screen Inventory Summary: compact table grouped by domain, citing split paths for Owner UC + Owner FR (§5)
- [x] **[REQUIRED]** §6 Document Version set: Version 2.0 (§5)
#### Design System (declared before any drawing)
- [x] **[REQUIRED]** Design system file chosen from 10 token files in `shared/DESIGN_TOKEN_*.json` (§5)
- [x] **[REQUIRED]** Design system persisted in `.project-docs-state.json` (`design_system` + `design_system_confirmed_at`) (§5)
- [x] **[REQUIRED]** Every per-domain file declares `**Design System**: [token-name]` at the top (§5)
- [x] **[REQUIRED]** Every screen has Design System declaration (matches state file) (§5)
#### Coverage Rules
- [x] **[REQUIRED]** Every screen from PRD §8 Screen Inventory has corresponding WF-XXX entry (§5)
- [ ] **[REQUIRED]** **Mandatory system screens present**: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall (§5) — N/A with reason: PRD §8 defines no Splash and numbers Onboarding #1 / Paywall #23; WF-001..WF-025 map 1:1 to FS-001..FS-025 per contract FS↔WF ~1:1. Inventing a Splash WF with no FS/UC would break traceability (contract: every WF traces to ≥1 FS). Onboarding = WF-001, Paywall = WF-023, both present with full specs.
- [x] **[REQUIRED]** Every screen has "Owner UC" cite to `PRD.md §5 UC-XXX` (§5)
- [x] **[REQUIRED]** Every screen has "Owner FR" cite to `functional-requirements/0N-[slug].md §B FR-XXX` (§5)
- [x] **[REQUIRED]** Slug 1:1 alignment with `functional-requirements/`, `ux-flows/`, `roadmap/` (§5)
#### Per-Domain File Structural (each `wireframes/0N-*.md`)
- [x] **[REQUIRED]** All 7 sections A→G populated (no empty sections; skill semantics: A Sources, B Concepts, C Evidence, D Prototype, E Comparison, F Gate, G Approved) (§5)
- [x] **[REQUIRED]** §A Domain Overview: scope + Sources (UC/FR/FS/EI) + First Glance + Scan Trace + Value Contracts + Entry/Exit (§5)
- [x] **[REQUIRED]** §B Divergent Concepts: per-screen concepts with structural axes; tier rule honored (Core 3 / Supporting 2 / Commodity skip + justification) (§5)
- [x] **[REQUIRED]** §C Low-Fi Evidence: per-concept complete/revise recorded (§5)
- [x] **[REQUIRED]** §D Prototype Sprint: matrices + P-sequences + placement/disclosure/task-path/risks; tier rule honored (§5)
- [x] **[REQUIRED]** §E Comparison: critique + Remove 30% + Power User + recommendation (§5)
- [x] **[REQUIRED]** §F Gate: Approve decision recorded with evidence refs (§5)
- [x] **[REQUIRED]** §G Approved: WF allocation with archetype + density + VH + zones + ASCII + variants + 7 states + components + a11y + entry/exit + Source UC/EI/FR (§5)
#### Per-Screen Minimum Content
- [x] **[REQUIRED]** Archetype declared (one of: Discovery, Action, Consumption, Management, Social) (§5)
- [x] **[REQUIRED]** Density declared (one of: Dense 6+ / Medium 3-5 / Light 1-2) (§5)
- [x] **[REQUIRED]** Visual Hierarchy: 4 items ordered #1 → #4 (§5)
- [x] **[REQUIRED]** Content Zones Map: Zone A/B/C/D mapped to archetype semantics (§5)
- [x] **[REQUIRED]** ASCII Layout with Stage-3 token references (no hardcoded hex/rgb) (§5)
- [x] **[REQUIRED]** Layout Variants: ≥ 1 variant for Medium/Dense screens (§5)
- [x] **[REQUIRED]** 7 States per screen: 3 user-context (First Visit + Returning + Error) + 4 data (Default + Loading + Empty + Error) (§5)
- [x] **[REQUIRED]** Component list cites `_common-components.md §X.Y` (§5)
- [x] **[REQUIRED]** a11y notes cite `_app-wide-patterns.md §X.Y` (§5)
- [x] **[REQUIRED]** Entry / Exit points match UC §C entry/exit (§5)
#### IDs & Sequence
- [x] **[REQUIRED]** WF-XXX sequential within each domain file (§5)
- [x] **[REQUIRED]** WF-XXX globally unique across ALL per-domain files (no reuse, no overlap) (§5)
#### Tokens & Components (catalog discipline)
- [x] **[REQUIRED]** Every component reference uses Stage-3 token paths (NO hardcoded hex like `#87CEEB`) (§5)
- [x] **[REQUIRED]** Every component cites `_common-components.md §X.Y` (no inline redefinition) (§5)
- [x] **[REQUIRED]** Every a11y note cites `_app-wide-patterns.md §X.Y` (§5)
- [x] **[REQUIRED]** NO invented patterns (only base catalog or Extension Log entries) (§5)
### Suggested checks (non-blocking)
- [x] **[OPTIONAL]** Cross-Screen Component Consistency Audit run (same component → same size/position/icon/color across screens)
- [x] **[OPTIONAL]** Deviations documented in §F.3 or §G with rationale
- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines
- [x] **[OPTIONAL]** Each screen has User Intent matching UC's User Intent field
### Cross-Document (downstream consumers)
- [x] **[REQUIRED]** UX_Flows (Step 7) will mirror `0N-[slug].md` file names (slug 1:1) (§5)
- [x] **[REQUIRED]** UX_Flows will reference every WF-XXX from §3 Screen Inventory Summary (§5)
- [x] **[REQUIRED]** Roadmap (Step 8) will use WF-XXX references in spec §C Covers (§5)
---
## §6. Document Version
**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026-10-04
**Status**: Approved
**Dependencies**: `PRD.md` (§5 Product Truth), `Design_Direction.md` §§1–3 (approved concept direction), `Feature_Screen.md` (`FS-XXX` screens)
**Sister files**: `./wireframes/_common-components.md`, `./wireframes/_app-wide-patterns.md`, `./wireframes/0N-*.md`
**Design rule**: this document set is created **directly in split format from the start** of any new project. Master + N domain files in one pass, after `project-docs-fr` is approved.
**Slug alignment rule**: `wireframes/0N-[slug].md` slug MUST match `functional-requirements/0N-[slug].md` slug 1:1, so the cross-doc traceability chain `UC → FR → WF → Flow → Spec` works.
