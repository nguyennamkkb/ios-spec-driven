# [Project Name] — Wireframes

> **Master Index** — read first.
> Per-domain wireframes live in `./wireframes/`.
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns (a11y / responsive / dark mode / assets / Figma): `./wireframes/_app-wide-patterns.md`.

This is the **master index** for the Wireframes document set. It contains project meta, conventions, design system pointer, domain map, screen inventory summary, and self-verification checks. All per-screen wireframes (archetype, visual hierarchy, content zones, ASCII layout, components, states) live in per-domain files under `./wireframes/`.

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

**Token paths**: all visual properties reference `${token.path}` from the chosen design system token file at `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_[name].json`. Never hardcode hex/rgba.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Design System Selected | `[name from 10 token files]` |
| Primary Device Target | iPhone [model], iOS [version] |
| Secondary Device Targets | iPad, Mac Catalyst [if any] |
| Total Screens (auto-count) | [from `wireframes/0N-*.md` count of WF-XXX IDs] |
| Screen Archetype Distribution | [auto-count: e.g., 5 Discovery, 3 Action, 2 Consumption, 4 Management, 1 Social] |
| Screen Density Distribution | [auto-count: e.g., 4 Dense, 8 Medium, 3 Light] |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Domain Map

> One wireframe domain per PRD feature group. **Slug 1:1 with `use-cases/`, `functional-requirements/`, `ux-flows/`, `roadmap/`** so all 5 doc sets align.

| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|--------------------|-------|
| 01 | `wireframes/01-[slug].md` | [name from PRD §2.1] | §2.1 | N (WF-XXX → WF-YYY) | [archetype] | [Designer] |
| 02 | `wireframes/02-[slug].md` | [name from PRD §2.2] | §2.2 | N | [archetype] | [Designer] |
| ... | ... | ... | ... | ... | ... | ... |

**Reading order** = PRD feature-group order = same as `use-cases/`, `functional-requirements/`.

---

## §3. Screen Inventory Summary

> Compact table grouping all screens by domain. Full per-screen wireframes live in `wireframes/0N-[slug].md §B`.

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner UC | Owner FR |
|------------------|-------------|-----------|---------|--------|----------|----------|
| WF-001 | Splash | Consumption | Light | (system) | — | — |
| WF-002 | Onboarding | Discovery | Light | (system) | UC-XXX | FR-XXX |
| WF-003 | IAP / Paywall | Action | Medium | (system) | UC-XXX | FR-XXX |
| WF-004 | [Name] | [archetype] | [density] | `01-[slug]` | UC-XXX | FR-XXX |
| WF-XXX | ... | ... | ... | ... | ... | ... |

**Owner UC / Owner FR** columns cite split-format files:
- `use-cases/0N-[slug].md §B UC-XXX`
- `functional-requirements/0N-[slug].md §B FR-XXX`

---

## §4. Reading Order

For a new reader (Designer, Developer, Agent):

1. `./wireframes/_common-components.md` — component catalog (read once, used everywhere)
2. `./wireframes/_app-wide-patterns.md` — accessibility / responsive / dark mode (read once, applied app-wide)
3. `./wireframes/0N-[slug].md` — per-domain wireframes (read the one matching your screen)
4. Cross-ref inputs from `use-cases/0N-[slug].md §C` and `functional-requirements/0N-[slug].md §B bis` per screen

For agents (`project-docs-flows`, downstream):

1. Read `./Wireframes.md` §1 Project Meta + §2 Domain Map (lightweight)
2. Read `./wireframes/_common-components.md` once (cache)
3. Read `./wireframes/_app-wide-patterns.md` once (cache)
4. Read **only** the `wireframes/0N-[slug].md` for the target screen's owning domain

**DO NOT** load every per-domain file. **DO NOT** read this master file's sections beyond §1-§4 when working on a specific screen.

---

## §5. Quality Check

> Self-verify AFTER writing each per-domain file. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Master Index Structural
- [ ] Master file ≤ 200 lines (this file)
- [ ] §0 Document Conventions includes: WF-XXX, Archetype (5 options), Density (3 options), Visual Hierarchy #1-#4, Content Zones A/B/C/D
- [ ] §1 Project Meta filled: Design System Selected (token file name), Primary Device Target, Secondary Device Targets, Total Screens, Screen Archetype Distribution, Screen Density Distribution
- [ ] §2 Domain Map: one row per `wireframes/0N-*.md` file with Screens Owned + Primary Archetype + Owner
- [ ] §3 Screen Inventory Summary: compact table grouped by domain, citing split paths for Owner UC + Owner FR
- [ ] §6 Document Version set: Version 2.0

#### Design System (mandatory before any drawing)
- [ ] Design system file chosen from 10 token files in `shared/DESIGN_TOKEN_*.json`
- [ ] Design system persisted in `.project-docs-state.json` (`design_system` + `design_system_confirmed_at`)
- [ ] Every per-domain file declares `**Design System**: [token-name]` at the top
- [ ] Every screen has Design System declaration (matches state file)

#### Coverage Rules
- [ ] Every screen from PRD §8 Screen Inventory has corresponding WF-XXX entry
- [ ] **Mandatory system screens present**: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall
- [ ] Every screen has "Owner UC" cite to `use-cases/0N-[slug].md §B UC-XXX`
- [ ] Every screen has "Owner FR" cite to `functional-requirements/0N-[slug].md §B FR-XXX`
- [ ] Slug 1:1 alignment with `use-cases/`, `functional-requirements/`, `ux-flows/`, `roadmap/`

#### Per-Domain File Structural (each `wireframes/0N-*.md`)
- [ ] All 7 sections A→G populated (no empty sections)
- [ ] §A Domain Overview: A.1 What, A.2 Screen list (archetype + density table), A.3 Design tokens used, A.4 Entry/Exit
- [ ] §B Per-Screen Wireframes: each screen has archetype + density + visual hierarchy #1-#4 + content zones + ASCII layout + ≥ 1 layout variant (Medium/Dense) + 7 states + component list + a11y + entry/exit + cross-references
- [ ] §C Screen-Specific UX Enhancements: per-screen enhancements cite `_app-wide-patterns.md §X.Y`
- [ ] §D Component Bindings: table of components with token references
- [ ] §E Layout Variants Summary: compact summary table
- [ ] §F Cross-Domain References: Hands off TO + FROM + Shared screens
- [ ] §G Wireframe Implications from UC + FR: constraints + verification checklist

#### Per-Screen Minimum Content
- [ ] Archetype declared (one of: Discovery, Action, Consumption, Management, Social)
- [ ] Density declared (one of: Dense 6+ / Medium 3-5 / Light 1-2)
- [ ] Visual Hierarchy: 4 items ordered #1 → #4
- [ ] Content Zones Map: Zone A/B/C/D mapped to archetype semantics
- [ ] ASCII Layout with `${token.path}` references (no hardcoded hex/rgb)
- [ ] Layout Variants: ≥ 1 variant for Medium/Dense screens
- [ ] 7 States per screen: 3 user-context (First Visit + Returning + Error) + 4 data (Default + Loading + Empty + Error)
- [ ] Component list cites `_common-components.md §X.Y`
- [ ] a11y notes cite `_app-wide-patterns.md §X.Y`
- [ ] Entry / Exit points match UC §C entry/exit

#### IDs & Sequence
- [ ] WF-XXX sequential within each domain file
- [ ] WF-XXX globally unique across ALL per-domain files (no reuse, no overlap)

#### Tokens & Components (catalog discipline)
- [ ] Every component reference uses `${token.path}` from chosen design system (NO hardcoded hex like `#87CEEB`)
- [ ] Every component cites `_common-components.md §X.Y` (no inline redefinition)
- [ ] Every a11y note cites `_app-wide-patterns.md §X.Y`
- [ ] NO invented patterns (only base catalog or Extension Log entries)

### 🟡 MINOR (should pass — warn if fail)

- [ ] Cross-Screen Component Consistency Audit run (same component → same size/position/icon/color across screens)
- [ ] Deviations documented in §F.3 or §G with rationale
- [ ] Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines
- [ ] Each screen has User Intent matching UC's User Intent field

### Cross-Document (downstream consumers)
- [ ] UX_Flows (Step 5) will mirror `0N-[slug].md` file names (slug 1:1)
- [ ] UX_Flows will reference every WF-XXX from §3 Screen Inventory Summary
- [ ] Roadmap (Step 6) will use WF-XXX references in spec §C Covers

---

## §6. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md`, `use-cases/` (must be approved first), `Prototype_Concept.md` (approved concept direction — v2.3), `Experience_Model.md` (approved first — v2)
**Sister files**: `./wireframes/_common-components.md`, `./wireframes/_app-wide-patterns.md`, `./wireframes/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. Master + N domain files in one pass, after `project-docs-fr` is approved.

**Slug alignment rule**: `wireframes/0N-[slug].md` slug MUST match `use-cases/0N-[slug].md` and `functional-requirements/0N-[slug].md` slug 1:1, so the cross-doc traceability chain `UC → FR → WF → Flow → Spec` works.