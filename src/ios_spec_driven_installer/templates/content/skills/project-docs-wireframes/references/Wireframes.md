# [Project Name] — Wireframes

> **Master Index** — read first.
> Per-domain wireframes live in `./wireframes/`.
> Common component catalog: `./wireframes/_common-components.md`.
> App-wide patterns (a11y / responsive / dark mode / assets / Figma): `./wireframes/_app-wide-patterns.md`.
> Asset registry (image briefs, `AST-XXX`): `./wireframes/_asset-registry.md`.

This is the **master index** for the Wireframes document set. It contains project meta, conventions, design system pointer, domain map, screen inventory summary, and self-verification checks. All per-screen wireframes (archetype, visual hierarchy, content zones, ASCII layout, components, states) live in per-screen files under `./wireframes/` (1 FS = 1 WF).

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

**Token paths**: all visual properties reference `${token.path}` from the design tokens recorded in `Design_Direction.md` §5 VD Annex. Never hardcode hex/rgba.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Design System Selected | `[Adopt/Blend/Derive record from Design_Direction.md §5 VD Annex]` |
| Primary Device Target | iPhone [model], iOS [version] |
| Secondary Device Targets | iPad, Mac Catalyst [if any] |
| Total Screens (auto-count) | [from `wireframes/NN-*.md` count of WF-XXX IDs] |
| Screen Archetype Distribution | [auto-count: e.g., 5 Discovery, 3 Action, 2 Consumption, 4 Management, 1 Social] |
| Screen Density Distribution | [auto-count: e.g., 4 Dense, 8 Medium, 3 Light] |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Domain Map

> One wireframe file per FS screen (1:1 with `feature-screens/FS-NNN-[slug].md`). **Slug 1:1 with `functional-requirements/`, `ux-flows/`, `roadmap/`** so all 4 doc sets align.

| # | File | Domain | Source PRD § | Screens Owned | Primary Archetype | Owner |
|---|------|--------|---------------|---------------|--------------------|-------|
| NN | `wireframes/NN-[slug].md` | [PRD feature group] | §5 | 1 (WF-NN) | [archetype] | [Owner] |
| ... | ... | ... | ... | ... | ... | ... |

**Reading order** = PRD §8 screen order (WF number order).

### State Crosswalk

> FS (Stage 4) uses 6 terms; WF (this stage) uses 7. This table is the only bridge — read it before writing states.

| FS §6 (6) | WF §E (7) |
|---|---|
| `loading` | `Loading` |
| `content` | `Success` (data on screen) |
| `empty` | `Empty` |
| `error` | `Error` |
| `offline` | `Error` (network) — no WF keyword of its own, by decision not omission |
| `permission-denied` | `Disabled` — no WF keyword of its own, by decision not omission |
| *(none)* | `First Visit` / `Returning` (visit axis, WF-only) |

---

## §3. Screen Inventory Summary

> Compact table grouping all screens by domain. Full per-screen wireframes live in `wireframes/NN-[slug].md` (§A–§G).

| Screen (WF-XXX) | Screen Name | Archetype | Density | Domain | Owner FS-XXX | Owner UC | Owner EI | Owner F-XXX | FR (back-fill) |
|------------------|-------------|-----------|---------|--------|----------|----------|----------|-------------|----------------|
| WF-001 | Splash | Consumption | Light | (system) | FS-XXX | — | — | — | — |
| WF-002 | Onboarding OB-1 | Discovery | Light | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-003 | Onboarding OB-2 | Discovery | Light | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-004 | Onboarding OB-3 | Discovery | Light | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-005 | Onboarding OB-4 | Discovery | Light | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-006 | Onboarding OB-5 | Discovery | Light | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-007 | Onboarding OB-6 | Discovery | Light | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-008 | IAP / Paywall | Action | Medium | (system) | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-009 | [Name] | [archetype] | [density] | `01-[slug]` | FS-XXX | UC-XXX | EI-XXX | F-XXX | (deferred to Stage 6) |
| WF-XXX | ... | ... | ... | ... | ... | ... | ... | ... | ... |

**Owner UC / Owner EI / Owner F-XXX / Owner FS-XXX** columns cite split-format files:
- `PRD.md §5 UC-XXX`
- `specs/[project-name]/Design_Direction.md §2 EI-XXX`
- `feature-screens/_function-map.md F-XXX`
- `feature-screens/FS-NNN-[slug].md §1 FS-XXX` (exactly one FS screen per WF — the machine-checked join; `FS-XXX` placeholders above must be replaced with real IDs, never `—`)

**FR (back-fill)** stays empty here — `functional-requirements/` does not exist at Stage 5; Stage 6 writes the FR cite back.

---

## §4. Reading Order

For a new reader (Designer, Developer, Agent):

1. `./wireframes/_common-components.md` — component catalog (read once, used everywhere)
2. `./wireframes/_app-wide-patterns.md` — accessibility / responsive / dark mode (read once, applied app-wide)
3. `./wireframes/_asset-registry.md` — image briefs (`AST-XXX`; read once)
4. `./wireframes/NN-[slug].md` — per-screen wireframes (read the one matching your screen)
5. Cross-ref inputs from `PRD.md §5` (UC flows) and `functional-requirements/0N-[slug].md §B bis` per screen

For agents (`project-docs-flows`, downstream):

1. Read `./Wireframes.md` §1 Project Meta + §2 Domain Map (lightweight)
2. Read `./wireframes/_common-components.md` once (cache)
3. Read `./wireframes/_app-wide-patterns.md` once (cache)
4. Read `./wireframes/_asset-registry.md` once (cache)
5. Read **only** the `wireframes/NN-[slug].md` for the target screen

**DO NOT** load every per-domain file. **DO NOT** read this master file's sections beyond §1-§4 when working on a specific screen.

---

## §5. Checklist

> Self-verify AFTER writing each per-domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Master Index Structural
- [ ] **[REQUIRED]** Master file ≤ 200 lines (this file) (§5)
- [ ] **[REQUIRED]** §0 Document Conventions includes: WF-XXX, Archetype (5 options), Density (3 options), Visual Hierarchy #1-#4, Content Zones A/B/C/D (§5)
- [ ] **[REQUIRED]** §1 Project Meta filled: Design System Selected (VD Annex record), Primary Device Target, Secondary Device Targets, Total Screens, Screen Archetype Distribution, Screen Density Distribution (§5)
- [ ] **[REQUIRED]** §2 Domain Map: one row per `wireframes/NN-*.md` file with Screens Owned + Primary Archetype + Owner (§5)
- [ ] **[REQUIRED]** §3 Screen Inventory Summary: compact table grouped by domain, citing split paths for Owner UC + Owner EI + Owner F-XXX + Owner FS-XXX (FR back-filled at Stage 6) (§5)
- [ ] **[REQUIRED]** §6 Document Version set: Version 2.0 (§5)

#### Design System (declared before any drawing)
- [ ] **[REQUIRED]** Design system recorded in `Design_Direction.md` §5 VD Annex (Adopt/Blend/Derive at stage 3 UI direction) (§5)
- [ ] **[REQUIRED]** Design system persisted in `.project-docs-state.json` (`design_system` + `design_system_confirmed_at`) (§5)
- [ ] **[REQUIRED]** Every per-domain file declares `**Design System**: [token-name]` at the top (§5)
- [ ] **[REQUIRED]** Every screen has Design System declaration (matches state file) (§5)

#### Coverage Rules
- [ ] **[REQUIRED]** Every screen from PRD §8 Screen Inventory has corresponding WF-XXX entry (§5)
- [ ] **[REQUIRED]** **Mandatory system screens present**: WF-001 Splash, WF-002–WF-007 six distinctly named onboarding screens (or zero with a concept no-entry record — never 1–5), WF-008 IAP/Paywall (§5)
- [ ] **[REQUIRED]** Every screen has "Owner UC" cite to `PRD.md §5 UC-XXX` (§5)
- [ ] **[REQUIRED]** Every screen has "Owner EI" cite + "Owner F-XXX" cite to the frozen function map (the FR cite is back-filled at Stage 6, not here) (§5)
- [ ] **[REQUIRED]** Slug alignment with `functional-requirements/`, `ux-flows/`, `roadmap/` (PRD feature-group order) (§5)
- [ ] **[REQUIRED]** Upstream Anchor trace table emitted before §B composition: every WF maps 1:1 to an FS index entry (Source UC + Source EI + Owner F-XXX); every FS index screen has WF coverage (§5)
- [ ] **[REQUIRED]** §F Gate record cites the research law behind each decision (Fitts/Hick/Cowan/Doherty/Gestalt/WCAG/Apple HIG/Material) — "judgment" alone is incomplete (§5)
- [ ] **[REQUIRED]** The machine wireframe gate ran clean: `python {{IDE_CONFIG_DIR}}scripts/validate_wireframe.py <spec-dir>` reports 0 failures BARE (pre-FR-backfill; `--allow-backfill` only after Stage 6), and the run is in `state.validator_runs` (§5)

#### Per-Screen File Structural (each `wireframes/NN-*.md`)
- [ ] **[REQUIRED]** All 7 sections A→G populated (no empty sections) (§5)
- [ ] **[REQUIRED]** §A Domain Overview: A.1 What, A.2 Screen list (archetype + density table), A.3 Design tokens used, A.4 Entry/Exit (§5)
- [ ] **[REQUIRED]** §B Per-Screen Wireframes: each screen has archetype + density + visual hierarchy #1-#4 + content zones + ASCII layout + ≥ 1 layout variant (Medium/Dense) + 7 states + component list + a11y + entry/exit + cross-references (§5)
- [ ] **[REQUIRED]** §C Screen-Specific UX Enhancements: per-screen enhancements cite `_app-wide-patterns.md §X.Y` (§5)
- [ ] **[REQUIRED]** §D Component Bindings: table of components with token references (§5)
- [ ] **[REQUIRED]** §E Layout Variants Summary: compact summary table (§5)
- [ ] **[REQUIRED]** §F Cross-Domain References: Hands off TO + FROM + Shared screens (§5)
- [ ] **[REQUIRED]** §G Wireframe Implications from UC + FR: constraints + verification checklist (§5)

#### Per-Screen Minimum Content
- [ ] **[REQUIRED]** Archetype declared (one of: Discovery, Action, Consumption, Management, Social) (§5)
- [ ] **[REQUIRED]** Density declared (one of: Dense 6+ / Medium 3-5 / Light 1-2) (§5)
- [ ] **[REQUIRED]** §G required-output block: every screen carries all 15 items below, in this order, each on its own labeled English line (machine-checked: grouping map, container inventory, visual-hierarchy order, ASCII layout) (§5)
  1. `Screen value sentence:`
  2. `Primary meaning and action:`
  3. `Minimum evidence visible now:`
  4. `Supporting and deferred information:`
  5. `Dominant information carrier:`
  6. `Grouping map and relationship type:` — machine-checked
  7. `Container inventory with justification:` — machine-checked (or ≥1 `[Component:` cite in §G)
  8. `Open-space role:`
  9. `Overload / long-content strategy:`
  10. `Empty-state value and next action:`
  11. `Visual Hierarchy #1 → #4 (eye-priority order):` — machine-checked
  12. `Content Zones Map (A/B/C/D):`
  13. `ASCII layout with component references:` — machine-checked
  14. `Component list citing _common-components.md §X.Y:`
  15. `Layout variants (≥1 for Medium/Dense):`
> Tier relief: Commodity/system screens may merge overload / empty-state / Disabled entries into one line each; Light screens ship one layout. The 4 machine-checked labels (6, 7, 11, 13) are never merged. Narrative screens (welcome/paywall) may use Zone C as Proof under Action.
- [ ] **[REQUIRED]** 7 States per screen (§E State Matrix): First Visit / Returning / Error / Loading / Empty / Success / Disabled (§5)
- [ ] **[REQUIRED]** a11y notes cite `_app-wide-patterns.md §X.Y` with DIRECT numbers: touch floor per ladder, contrast 4.5:1 (≤17pt) / 3:1 (≥18pt or bold), Dynamic Type to 200% (§5)
- [ ] **[REQUIRED]** Entry / Exit points match UC §C entry/exit (§5)
- [ ] **[REQUIRED]** Touch-target row per screen: every tappable sized against the ladder (44–48 dp/pt quick-ref, 24px minimum, ~9–10mm ideal); positional thresholds marked lower-confidence where used (§5)
- [ ] **[REQUIRED]** Thumb-zone placement: primary CTA in lower-middle thumb reach; top-of-screen actions carry a reachability fallback (§5)
- [ ] **[REQUIRED]** Meaning-group cap: ≤ ~4 meaning groups per screen; more → progressive disclosure or split (§5)
- [ ] **[REQUIRED]** Link/CTA color: single app-wide link color, same behavior everywhere (§5)

#### IDs & Sequence
- [ ] **[REQUIRED]** WF-XXX sequential within each domain file (§5)
- [ ] **[REQUIRED]** WF-XXX globally unique across ALL per-domain files (no reuse, no overlap) (§5)

#### Tokens & Components (catalog discipline)
- [ ] **[REQUIRED]** Every component reference uses `${token.path}` from chosen design system (NO hardcoded hex like `#87CEEB`) (§5)
- [ ] **[REQUIRED]** Every component cites `_common-components.md §X.Y` (no inline redefinition) (§5)
- [ ] **[REQUIRED]** Every a11y note cites `_app-wide-patterns.md §X.Y` (§5)
- [ ] **[REQUIRED]** Every image slot in `wireframes/NN-[slug].md §C`/`§D` has exactly one `## AST-XXX` block in `_asset-registry.md`; `aspect` ∈ the DD §5 set (`3:4 · 4:3 · 16:9 · 9:16 · 1:1`); every block carries `alt` text or `decorative` and cites `Design_Direction.md §5 imagery` (§5)
- [ ] **[REQUIRED]** Every `_asset-registry.md` `prompt` follows the prompt-authoring anatomy in skill `project-docs-wireframes` (subject · composition · style mirroring DD §5 · aspect · variants · avoid); no taste words, no baked-in text (§5)
- [ ] **[REQUIRED]** Every onboarding screen draws a hero slot citing its `AST-XXX` (role evidence/illustration, aspect ∈ the DD §5 set) — see `skills/project-docs-feature-screens/references/_onboarding.md` §4 (§5)
- [ ] **[REQUIRED]** NO invented patterns (only base catalog or Extension Log entries) (§5)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** Cross-Screen Component Consistency Audit run (same component → same size/position/icon/color across screens)
- [ ] **[OPTIONAL]** Deviations documented in §F.3 or §G with rationale
- [ ] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High-priority screens OR >15 total screens OR >500 lines
- [ ] **[OPTIONAL]** Each screen has User Intent matching UC's User Intent field

### Cross-Document (downstream consumers)
- [ ] **[REQUIRED]** UX_Flows (Step 7) will mirror `NN-[slug].md` file names (slug 1:1) (§5)
- [ ] **[REQUIRED]** UX_Flows will reference every WF-XXX from §3 Screen Inventory Summary (§5)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use WF-XXX references in spec §C Covers (§5)
---

## §6. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md` (§5 Product Truth), `Design_Direction.md` §§1–3 (approved concept direction), `Feature_Screen.md` (`FS-XXX` screens)
**Sister files**: `./wireframes/_common-components.md`, `./wireframes/_app-wide-patterns.md`, `./wireframes/_asset-registry.md`, `./wireframes/NN-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. Master + N domain files in one pass, after `project-docs-feature-screens` is approved.

**File alignment rule**: `wireframes/NN-[slug].md` mirrors `feature-screens/FS-NNN-[slug].md` 1:1 (same NN, same slug); `functional-requirements/NN-[slug].md` mirrors it at Stage 6, so the cross-doc traceability chain `UC → EI → WF → VD` stays walkable and FR can cite WF as design evidence.