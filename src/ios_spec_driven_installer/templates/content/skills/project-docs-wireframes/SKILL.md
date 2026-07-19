---
name: project-docs-wireframes
description: Generate the split Wireframes document set (master index + per-domain files). Use when designing screens, creating wireframes, defining UI components. Reads Use Cases (split) + Functional Requirements (split) and writes one wireframe file per feature group with 1:1 slug alignment. Custom design system only (no iOS default appearance).
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Required Skills & Files

Before executing this skill, you MUST read these files:

1. `{{IDE_CONFIG_DIR}}doc-templates/Wireframes.md` — Wireframes master index template (read first)
2. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_wireframes-skeleton.md` — 7-section per-screen reference
3. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md` — cross-screen component catalog
4. `{{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode / Figma
5. `{{IDE_CONFIG_DIR}}doc-templates/use-cases/_actions-catalog.md` — reaction vocabulary (for citing UI feedback)
6. `{{IDE_CONFIG_DIR}}skills/project-docs-lifecycle/SKILL.md` — Lifecycle (dir setup, file safety, user confirmation)
7. `{{IDE_CONFIG_DIR}}skills/project-docs-contract/SKILL.md` — Workflow contract (slug alignment + sub-spec rule)
8. `{{IDE_CONFIG_DIR}}skills/project-docs-quality-gates/SKILL.md` — Quality gate skill
9. `{{IDE_CONFIG_DIR}}skills/ios-components/SKILL.md` — SwiftUI component implementation patterns
10. `{{IDE_CONFIG_DIR}}skills/ios-ui-ux/SKILL.md` — UI/UX design principles
11. `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_*.json` — Design token files (10 systems)
12. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` — PRD
13. `{{IDE_CONFIG_DIR}}specs/[project-name]/Project_Overview.md` — Overview
14. `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` — UC master index
15. `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/` — UC per-domain files (split format)
16. `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` — FR master index
17. `{{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/` — FR per-domain files (split format)

## Non-Negotiable Rules

1. **Step 0: Select Design System first.** No wireframe is drawn without a confirmed design token file.
2. **Every screen must have a Design System declaration.** `**Design System**: [token-name]` at the top.
3. **All components are custom-specified by the design system.** No iOS default UI patterns.
4. **Every screen must have an Archetype from `use-cases/_screen-uc-coverage.md §3`** (or owning UC domain §C).
5. **Use the archetype-specific zone semantics** — see `_app-wide-patterns.md §Archetype Zone Override Table`.
6. **Every screen must have Visual Hierarchy** — #1/#2/#3/#4 before the layout.
7. **Every screen must have a Content Zones Map** — Zone A/B/C/D with token-based sizes.
8. **Key screens must have Layout Variants** — ≥1 variant for ≥Medium density screens.
9. **Post-completion: Run Cross-Screen Component Consistency Audit.** Verify token consistency.
10. **Components reference `_common-components.md`** for shared specs — do not redefine inline.
11. **a11y / responsive / dark mode cite `_app-wide-patterns.md`** — do not redefine inline.
12. Write files only under `{{IDE_CONFIG_DIR}}specs/[project-name]/`.
13. **WF IDs MUST match those assigned across all `use-cases/0N-*.md` files** — globally unique, never reuse.
14. **Slug 1:1 alignment**: `wireframes/0N-[slug].md` slug MUST match `use-cases/0N-[slug].md` and `functional-requirements/0N-[slug].md` slug.
15. **Always create split format from the start** — master + N domain files in one pass. Never produce a monolithic Wireframes.md intermediate.
16. **Per-domain sub-spec rule**: if a per-domain file has >5 High-priority FRs OR >15 total FRs OR >500 lines, split into `wireframes/0N-[slug]/` sub-folder with `00-index.md + 0M-[sub].md`.

---

# Create Wireframes Document Set

## When to Use

- Use_Cases.md (split) and Functional_Requirements.md (split) are approved
- Need to define UI screen layouts and component specs
- Need to assign a design system (one of 10 token files) before any drawing

## Objective

Generate the **split Wireframes document set** at `{{IDE_CONFIG_DIR}}specs/[project-name]/`:

```
Wireframes.md                              # Master index (≤200 dòng)
wireframes/
├── _wireframes-skeleton.md                # Reference (copied from template)
├── _common-components.md                  # Cross-screen component catalog (copied from template)
├── _app-wide-patterns.md                  # App-wide patterns (copied from template)
├── 0N-[slug].md                           # Per-feature-group wireframes (slug 1:1 with use-cases/)
└── ...
```

Source of truth is `use-cases/` (archetype + density + screen-context) and `functional-requirements/` (component behaviors + validation rules + NFRs).

## Prerequisites

- `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` exists and is approved
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Use_Cases.md` exists (split-by-domain format v2.0+)
- `{{IDE_CONFIG_DIR}}specs/[project-name]/Functional_Requirements.md` exists (split-by-domain format v2.0+)
- `{{IDE_CONFIG_DIR}}specs/[project-name]/use-cases/0N-*.md` files all exist
- `{{IDE_CONFIG_DIR}}specs/[project-name]/functional-requirements/0N-*.md` files all exist
- At least one design token file loaded from `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_*.json`

---

## Workflow

### Step 0: Select Design System (MANDATORY — before reading any context)

Before writing a single screen, select the design system that will govern ALL visual decisions. The design system determines colors, typography, spacing, borders, shadows, animations, and every component spec.

#### 0.1 Read Project Context

Read `Project_Overview.md` and `PRD.md`. Extract:
- **App type** (e-commerce, social, fitness, etc.) → maps to `bestFor` in token meta
- **Brand mood** → maps to `mood` in token meta
- **Target audience** → influences visual weight preference
- **User goal** → maps to functional need

#### 0.2 Choose from 10 Design Systems

Read the `meta` section of each design token file. Match app context to design system.

#### 0.3 Confirm Selection

Present your recommendation to the user with reasoning. Once confirmed, load the full design token file into context.

#### 0.4 Persist Design System Choice (NEW)

After user confirms, append to `.project-docs-state.json`:

```json
{
  "design_system": "DESIGN_TOKEN_GLASSMORPHISM.json",
  "design_system_confirmed_at": "2026-07-18T10:30:00Z"
}
```

**Size affects design system choice**:
- Small project: pick simplest system (e.g., `DESIGN_TOKEN_FUNCTIONAL_MINIMALISM.json`)
- Medium: pick based on brand mood (e.g., `DESIGN_TOKEN_GLASSMORPHISM.json`)
- Large: pick distinctive system (e.g., `DESIGN_TOKEN_NEOMORPHISM.json`)

#### 0.5 Validate Token File (NEW)

Run the validator to verify chosen token file exists and is valid:

```bash
python3 scripts/validate_project_docs.py check wf.design-system-declared {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/0N-[slug].md
```

The check verifies:
- Token file exists at `{{IDE_CONFIG_DIR}}shared/DESIGN_TOKEN_[name].json`
- File is valid JSON (verified by `lint_visual.py` reading the file)
- Required token sections present (color, typography, spacing, components)

If validation fails, ask user to re-select or use a different token file.

### Step 1: Read Context (Selective per Domain)

**Selective-read rule**: for each per-domain wireframe file you generate, read **only** the matching `use-cases/0N-[slug].md` and `functional-requirements/0N-[slug].md` files (same slug). Do NOT load every domain file.

For the current domain you're working on:

1. `Use_Cases.md` §3 Domain Map → identify domain slugs
2. `use-cases/0N-[slug].md` §A → owned screens (WF-XXX → WF-YYY)
3. `use-cases/0N-[slug].md` §C → per-screen archetype, density, user intent, 4 action layers, content zones, entry/exit, state variations
4. `use-cases/_screen-uc-coverage.md §2` → Screen → UC Coverage (validate each WF-XXX)
5. `use-cases/_screen-uc-coverage.md §3` → Screen-Intent Summary (compact view)
6. `functional-requirements/0N-[slug].md` §B → FRs owned (cite as Source FR per screen)
7. `functional-requirements/0N-[slug].md` §B bis → Component Behavior Matrix (multi-screen expressions)
8. `functional-requirements/0N-[slug].md` §B ter → Context-Dependent Behaviors (per-context UI changes)
9. `functional-requirements/0N-[slug].md` §C → Validation Rules (input constraints reflected in UI)
10. `functional-requirements/0N-[slug].md` §F → NFR Mapping (performance / accessibility constraints)

**Cache once** (do not re-read for every domain):
- `wireframes/_common-components.md` — component catalog
- `wireframes/_app-wide-patterns.md` — a11y / responsive / dark mode
- `use-cases/_actions-catalog.md` — reaction vocabulary

### Step 2: Create Directory Structure

```bash
mkdir -p {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes
```

### Step 3: Seed Cross-Cutting Files

```bash
# Copy reference skeleton + cross-cutting catalogs (do not overwrite if exist)
cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_wireframes-skeleton.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/_wireframes-skeleton.md

cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_common-components.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/_common-components.md

cp -n {{IDE_CONFIG_DIR}}doc-templates/wireframes/_app-wide-patterns.md \
      {{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/_app-wide-patterns.md
```

If any file already exists (extended by Designer), do NOT overwrite.

### Step 4: Generate Per-Domain Wireframe Files

For each PRD feature group (in PRD order, mirroring `use-cases/0N-*.md` order):

#### 4.1 Determine file path

```
slug = lowercase(feature_group_name).replace(" & ", "-").replace(" ", "-")
file_path = wireframes/{counter:02d}-{slug}.md
# MUST match use-cases/{counter:02d}-{slug}.md AND functional-requirements/{counter:02d}-{slug}.md
```

#### 4.2 Generate the file using the 7-section skeleton

Read `wireframes/_wireframes-skeleton.md` for the canonical structure. Every per-domain wireframe file MUST contain:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Screen list with archetype + density / Source UC + Source FR columns / Design tokens used / Entry-Exit summary |
| **B. Per-Screen Wireframes** | Each screen: archetype + density + visual hierarchy + content zones + ASCII layout + layout variants + components (cite `_common-components.md`) + 7 states (3 user-context + 4 data) + a11y + entry/exit + cross-references |
| **C. Screen-Specific UX Enhancements** | Per-screen enhancements citing `_app-wide-patterns.md §X.Y` |
| **D. Component Bindings** | Which components from `_common-components.md` used in this domain, with token refs |
| **E. Layout Variants Summary** | Compact summary of all variants across the domain |
| **F. Cross-Domain References** | Mirror UC §G — hands-off TO / FROM / shared screens |
| **G. Wireframe Implications from UC + FR** | Constraints from upstream UC + FR, verification checklist |

#### 4.3 Slug alignment check (mandatory)

Before writing:
- `use-cases/{NN}-{slug}.md` exists
- `functional-requirements/{NN}-{slug}.md` exists
- `wireframes/{NN}-{slug}.md` target uses the same `{NN}-{slug}`

Mismatched slug fails the gate.

#### 4.4 Per-screen minimum content

For each screen in §B, must include:
- Archetype + Density (from `use-cases/0N-[slug].md §C`)
- Visual Hierarchy #1-#4
- Content Zones Map (A/B/C/D per archetype semantics)
- ASCII layout with token references (`${component.navBar.height}` etc.)
- Component list citing `_common-components.md §X.Y`
- Layout Variants (≥1 for Medium/Dense)
- 7 States (3 user-context + 4 data)
- a11y notes citing `_app-wide-patterns.md §1.X`
- Entry / Exit points (from UC §C)
- Cross-references to Source UC + Source FR

#### 4.5 Sub-spec rule check

After generating the file, count:
- Number of High-priority FRs covered by this domain's screens
- Total FRs covered

If High > 5 OR Total > 15 OR >500 lines, **split into sub-spec folder**:

```
wireframes/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §F + §G + scope
├── 01-[sub-feature-1].md    # WF-XXX to WF-YYY
├── 02-[sub-feature-2].md    # ...
└── ...
```

The flat `0N-[slug].md` is replaced by the folder. Update cross-cutting files accordingly.

### Step 5: Repeat for All Domains

For each `use-cases/0N-*.md`, produce a matching `wireframes/0N-*.md`. Same order. Same slugs.

### Step 6: Run Cross-Screen Component Consistency Audit

After all screens are drafted:

```
Component → Screen: Expression
  btnPrimary → WF-004 (default), WF-005 (default), WF-008 (default) — consistent
  navBar → WF-004 / WF-005 / WF-006 / WF-008 — all standard variant
  card → WF-004 / WF-006 / WF-007 — all standard card
```

Any deviation requires explicit documentation in the per-domain file §F.3 "Shared screens" or §G.

### Step 7: Rewrite Wireframes.md as Master Index

Overwrite with the template content, filling:
- §1 Project Meta (design system selected, device targets, screen counts)
- §2 Domain Map (auto-fill from `wireframes/0N-*.md` filenames, paired with UC + FR)
- §3 Screen Inventory Summary (compact table grouped by domain, citing split paths)

Do NOT copy detailed wireframes content here — it lives in domain files.

### Step 8: Quality Gate and Confirmation

1. **Run validators (deterministic)**:
   ```bash
   python3 scripts/validate_project_docs.py all {{IDE_CONFIG_DIR}}specs/[project-name] [--size ...]
   python3 scripts/validate_project_docs.py check catalog-discipline --doc-set wireframes {{IDE_CONFIG_DIR}}specs/[project-name]
   python3 scripts/lint_visual.py all {{IDE_CONFIG_DIR}}specs/[project-name]
   ```
   Hard fail on `wf.mandatory-screens`, `wf.source-uc-exists`, `wf.source-fr-exists`, `wf.token-path-required`, `wf.design-system-declared`, `wf.archetype-assigned`.
2. Invoke `project-docs-quality-gates` with gate `gate-wireframes`
3. Fix any issues raised (deterministic + LLM-judged)
4. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause

---

## Archetype Zone Override Table

(`use-cases/_screen-uc-coverage.md §3` and `_app-wide-patterns.md §X` provide the canonical version; this table summarizes for quick reference.)

`Use_Cases.md §C` defines Zone A/B/C/D with **default** Discovery-archetype semantics. For other archetypes:

| Archetype | Zone A | Zone B | Zone C | Zone D |
|---|---|---|---|---|
| **Discovery** (default) | Hero | Engagement | Discovery | Utility |
| **Discovery** (feed variant) | Hero / Featured | Main Feed / Grid | Discovery Sections | Navigation + Tab Bar |
| **Action** | Context / Summary | Input Area + Primary CTA | — | Navigation |
| **Consumption** | Hero Media (full-bleed) | Key Info + CTA (sticky) | Detailed Content | — |
| **Management** | — | Actionable List | — | Navigation + Filter Bar + Edit Bar |
| **Social** | — | Content / Activity + Compose | — | Profile Header |

**Rules:**
- If a screen's archetype requires zone reassignment, override MUST match this table.
- "—" means that archetype does not require that zone (slot unused or merged with another).

---

## Action Layers to Visual Hierarchy Mapping

(Reference — also in `_app-wide-patterns.md §X` for canonical version.)

| UC Action Layer | Visual Hierarchy Slot |
|---|---|
| Layer 1 — Primary | #3 (high contrast, after hero) |
| Layer 2 — Contextual | #3-#4 (inline with content) |
| Layer 3 — Discovery | #4 (below fold or zone C/D) |
| Layer 4 — Personal | #4 (chrome/utility) |

**Rules:**
- Layer 1 MUST be highest-contrast interactive element after hero.
- Layers 2-4 may compete for #3 or #4.

---

## iOS Pattern Reference for Layout

(Reference — also in `_app-wide-patterns.md §6` for canonical SwiftUI patterns.)

When drawing ASCII layout, map each zone to a real iOS UI pattern (customized via design tokens):

| Pattern | Use When | Implementation Hint |
|---------|----------|---------------------|
| `NavigationStack` | Push/pop | `NavigationLink` wraps tappable rows |
| `TabView` | 3-5 top-level sections | `.tabItem` with SF Symbol + title |
| `.sheet` | Modal for focused tasks | `.sheet(isPresented:)` |
| `.fullScreenCover` | Immersive full-screen | `.fullScreenCover(isPresented:)` |
| `.toolbar` | Top/bottom bar actions | `.toolbar { ToolbarItem(placement:) }` |
| `.contextMenu` | Long-press secondary actions | `.contextMenu { Button(...) }` |
| `.refreshable` | Pull-to-refresh | `.refreshable { await load() }` |
| `.searchable` | Search bar | `.searchable(text: $query)` |
| `.confirmationDialog` | Destructive confirmation | `.confirmationDialog(...)` |
| `.swipeActions` | Leading/trailing swipe | `.swipeActions(edge: .trailing) { ... }` |
| `ZStack` overlay | Floating button, badge, toast | Content + overlay aligned to edge |

---

## Cross-Screen Component Consistency Audit (run after Step 5)

After completing all screen wireframes, audit component consistency. Same component → same visual treatment across all screens.

**Audit Steps:**

**Step 1**: Identify shared components. Scan all screens for components appearing on ≥2.

**Step 2**: Verify consistency for each shared component:

| Check | Question |
|-------|----------|
| Size | Same height/width across all screens? |
| Position | Same screen zone? |
| Icon | Same SF Symbol or asset? |
| Label | Same text? |
| Color | Same semantic color? |
| Behavior | Same interaction pattern? |
| State | Same loading/error/disabled appearance? |

**Step 3**: Document exceptions in per-domain §F.3 or §G.

**Step 4**: Name distinction. If two expressions differ enough, give distinct names.

---

## Quality Gates

| Gate | Skill | Pass Criteria |
|------|-------|---------------|
| `gate-wireframes` | `project-docs-quality-gates` | Master ≤200 lines + per-domain files + 3 cross-cutting; slug 1:1 with use-cases/ + functional-requirements/; every screen has Design System + Archetype + Visual Hierarchy + Content Zones + 7 states; cross-screen consistency audit run; mandatory screens (Splash, Onboarding, IAP) included; sub-spec rule applied where triggered |

**Specific checks:**
- [ ] `Wireframes.md` is ≤200 lines
- [ ] `wireframes/_common-components.md` and `_app-wide-patterns.md` exist
- [ ] Every `wireframes/0N-*.md` has sections A→G populated
- [ ] Slug 1:1 with `use-cases/` and `functional-requirements/`
- [ ] Every screen has Design System declaration, Archetype, Visual Hierarchy, Content Zones, ASCII layout, ≥1 Layout Variant (Medium+), 7 states, Component list (cite `_common-components.md`), a11y notes (cite `_app-wide-patterns.md`)
- [ ] Every screen's Source UC + Source FR cite split-format files
- [ ] Every component uses `${token.path}` (no hardcoded hex)
- [ ] Cross-Screen Component Consistency Audit run
- [ ] Mandatory system screens: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall
- [ ] Sub-spec rule applied where triggered

---

## Error Handling

- **No design system selected**: stop. Direct user to Step 0 first.
- **Screen missing archetype**: assign from `use-cases/_screen-uc-coverage.md §3` (or owning UC domain §C) before writing wireframe.
- **Token reference not path-style** (hardcoded hex): replace with `${token.path}`.
- **iOS default component appearance used**: replace with custom design system spec.
- **Slug mismatch between use-cases/ and wireframes/**: STOP. Align slugs 1:1.
- **Loaded multiple domain files**: re-do with selective-read rule (read only the owning domain file for the target screen).
- **Quality gate failure**: revise, re-run gate.

---

## Output Contract

- File set: `{{IDE_CONFIG_DIR}}specs/[project-name]/Wireframes.md` (master, ≤200 lines) + `{{IDE_CONFIG_DIR}}specs/[project-name]/wireframes/0N-*.md` (per-domain, slug-aligned) + 3 cross-cutting files
- **Always create split format from the start** — never write monolithic Wireframes.md intermediate
- **1:1 slug alignment** with `use-cases/` and `functional-requirements/`
- Master index: no detailed wireframe content, only meta + domain map + screen inventory summary
- Per-domain files: 7 sections A→G, all populated, every component cited from `_common-components.md`
- IDs: WF-XXX (sequential, globally unique, never renumbered)
- Every component uses `${token.path}` from the chosen design system
- Every reaction cites `use-cases/_actions-catalog.md §X.Y` for user-facing feedback
- Every a11y / responsive / dark mode cites `_app-wide-patterns.md §X.Y`