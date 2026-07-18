# [Project Name] — Wireframes

> **Master Index** — read first.
> Per-domain wireframes live in `./wireframes/`.
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns (a11y / responsive / dark mode / assets / Figma): `./wireframes/_app-wide-patterns.md`.

This is the **master index** for the Wireframes document set. It contains project meta, conventions, design system pointer, domain map, screen inventory summary, and quality gates. All per-screen wireframes (archetype, visual hierarchy, content zones, ASCII layout, components, states) live in per-domain files under `./wireframes/`.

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

## §5. Quality Gates

Before marking this Wireframes set complete, verify:

- [ ] Master `Wireframes.md` is ≤200 lines
- [ ] `wireframes/_common-components.md` exists with token-based component catalog
- [ ] `wireframes/_app-wide-patterns.md` exists with a11y / responsive / dark mode
- [ ] Every `wireframes/0N-*.md` has sections A→G populated
- [ ] **Slug 1:1 alignment** with `use-cases/`, `functional-requirements/`, `ux-flows/`, `roadmap/`
- [ ] Every screen has: archetype, density, visual hierarchy, content zones, ASCII layout, ≥1 layout variant (Medium+), 7 states (3 user-context + 4 data), component list (cite `_common-components.md`)
- [ ] Every screen's "Owner UC" cites the matching `use-cases/0N-[slug].md §B UC-XXX`
- [ ] Every screen's "Owner FR" cites the matching `functional-requirements/0N-[slug].md §B FR-XXX`
- [ ] Every component on every screen uses `${token.path}` from the chosen design system (no hardcoded hex)
- [ ] Cross-Screen Component Consistency Audit: every shared component looks identical across screens (run per-domain audit)
- [ ] Every WF-XXX is globally unique (no reuse across domains)
- [ ] Mandatory system screens present: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall
- [ ] Sub-spec rule applied where triggered (>5 High FRs OR >15 total FRs OR >500 lines per domain)

---

## §6. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md`, `Project_Overview.md`, `use-cases/` (must be approved first), `functional-requirements/` (must be approved first)
**Sister files**: `./wireframes/_common-components.md`, `./wireframes/_app-wide-patterns.md`, `./wireframes/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. Master + N domain files in one pass, after `project-docs-fr` is approved.

**Slug alignment rule**: `wireframes/0N-[slug].md` slug MUST match `use-cases/0N-[slug].md` and `functional-requirements/0N-[slug].md` slug 1:1, so the cross-doc traceability chain `UC → FR → WF → Flow → Spec` works.