# [Project Name] — Use Cases

> **Master Index** — read first.
> Per-domain UCs live in `./use-cases/`.
> Reactions vocabulary: `./use-cases/_actions-catalog.md`.
> Cross-cutting matrices: `./use-cases/_screen-uc-coverage.md`.

This is the **master index** for the Use Cases document set. It contains project meta, conventions, the creative-decomposition summary, and a domain map. All detailed UC content (actors, flows, alternative flows, acceptance criteria, screen-context, task flows, sub-flows, scenarios) lives in per-domain files under `./use-cases/`.

---

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `UC-XXX` | Use Case | Sequential per project, never renumbered | UC-001 |
| `AF-XXX.Y` | Alternative Flow | `.Y` = scenario index for that UC | AF-001.1 |
| `AC-XXX.Y` | Acceptance Criterion (EARS) | `.Y` = scenario index for that UC | AC-001.2 |
| `WF-XXX` | Wireframe Screen | Assigned in §0.4 — binding for Wireframes.md | WF-004 |
| `TF-XXX` | Task Flow | Sequential per project | TF-001 |
| `SF-XXX` | Sub-Flow (within-screen) | Sequential per project | SF-001 |
| `FR-XXX` / `NFR-XXX` | Functional / Non-Functional Requirement | Owned by FR skill | FR-007 |

**Stable IDs**: once assigned, never change. New items get new IDs.

**Reaction vocabulary**: every user-facing reaction in any UC cites `./use-cases/_actions-catalog.md §X.Y`. Never invent a new pattern — extend the catalog explicitly.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Project Size | Small (<5 features) / Medium (5-10) / Large (10+) |
| Total UCs | [auto-count from domain files] |
| Total Screens | [auto-count from PRD §8] |
| Total Domains | [count of `0N-*.md` files] |
| Primary Personas | [from PRD §3] |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Creative Decomposition Summary

> Full creative-decomposition lives in each domain file. This is the condensed view for quick orientation.

### §2.1 Feature Explosion (compact)

| PRD Feature | Domain File | UC Count | Daily? |
|-------------|-------------|----------|--------|
| [Feature 1] | `use-cases/0N-[slug].md` | N | Yes / No |
| [Feature 2] | `use-cases/0N-[slug].md` | N | Yes / No |
| ... | ... | ... | ... |

**Explosion Rule check:** Total UCs ≥ 3 × Total PRD features. If below, re-decompose.

### §2.2 Screen Architecture Canvas (compact)

```
App Root ([Project Name])
├── [Tab 1] — domain: 0N-[slug].md
│   ├── WF-XXX: ...
│   └── WF-XXX: ...
├── [Tab 2] — domain: 0N-[slug].md
│   └── ...
├── Modals & Overlays
└── System Screens
    ├── WF-001: Splash
    ├── WF-002: Onboarding
    └── WF-003: IAP / Paywall
```

Full screen hierarchy and WF-ID assignments live in each domain file's §A + §C.

### §2.3 Repetition Audit (compact)

| Action | Position 1 (Primary) | Position 2 (Contextual) | Position 3 (Discoverable) | Domain Files |
|--------|-----------------------|--------------------------|---------------------------|--------------|
| [Action from any domain] | WF-XXX | WF-XXX | WF-XXX | 0N, 0M |
| ... | ... | ... | ... | ... |

Full audit lives in each domain file's §B Alternative Flows and §C Screen-Context secondary actions.

---

## §3. Domain Map

> One domain per PRD feature group. Slug = lowercase, hyphenated from feature group name (e.g., "Authentication & Account" → `auth-account`).
> Each domain file owns its UCs, screens, flows, sub-flows, and scenarios end-to-end.

| # | File | Domain | Source PRD § | # UCs | Screens Owned | Owner |
|---|------|--------|---------------|-------|---------------|-------|
| 01 | `use-cases/01-[slug].md` | [name from PRD §2.1] | §2.1 | N | WF-XXX → WF-YYY | [PM] |
| 02 | `use-cases/02-[slug].md` | [name from PRD §2.2] | §2.2 | N | WF-XXX → WF-YYY | [PM] |
| 03 | `use-cases/03-[slug].md` | [name from PRD §2.3] | §2.3 | N | WF-XXX → WF-YYY | [PM] |
| ... | ... | ... | ... | ... | ... | ... |

**Reading order** = domain order above = PRD feature-group order.

---

## §4. Reading Order

For a new reader (PM, designer, agent):

1. `./use-cases/_actions-catalog.md` — vocabulary (modal, inline, haptic, transition, recovery)
2. `./use-cases/_screen-uc-coverage.md` — cross-cutting matrices (UC↔Screen, Screen→UC, Screen-Intent, Priorities)
3. `./use-cases/0N-*.md` — domain files in PRD order
4. `./use-cases/_domain-skeleton.md` — reference (only when writing new domain content)

For agents (`project-docs-wireframes`, `project-docs-fr`):

1. Read `./Use_Cases.md` §1 Project Meta + §3 Domain Map (lightweight)
2. Read `./use-cases/_actions-catalog.md` once (cache)
3. Read `./use-cases/_screen-uc-coverage.md` for the matrix you need
4. Read **only** the domain file(s) owning the UCs you are working with — do NOT load every domain file

---

## §5. Quality Check

> Self-verify AFTER writing each per-domain file. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Master Index Structural
- [ ] Master file ≤ 200 lines (this file)
- [ ] §0 Document Conventions table includes ALL ID schemes: UC-XXX, AF-XXX.Y, AC-XXX.Y, WF-XXX, TF-XXX, SF-XXX
- [ ] §1 Project Meta filled: Project Name, Size, counts, status
- [ ] §2 Creative Decomposition Summary present (compact tables only, not full content)
- [ ] §3 Domain Map populated: one row per `use-cases/0N-*.md` file, with # UCs and Screens Owned columns
- [ ] §6 Document Version set: Version 2.0, dependencies listed

#### Coverage Rules (the most important checks)
- [ ] Every UC across `use-cases/0N-*.md §B` maps to ≥ 1 screen in `_screen-uc-coverage.md §1` Primary Screen column
- [ ] Every screen from PRD §8 covers ≥ 1 UC in `_screen-uc-coverage.md §2` (NO orphan screens)
- [ ] Total UCs across all domain files ≥ 3 × Total PRD features (Explosion Rule)
- [ ] Mandatory system screens present: WF-001 Splash, WF-002 Onboarding, WF-003 IAP/Paywall (assigned in §0.4 Screen Architecture Canvas)

#### IDs & Sequence
- [ ] UC-XXX sequential within each domain file (no gaps)
- [ ] AF-XXX.Y, AC-XXX.Y, TF-XXX, SF-XXX use `.Y` notation correctly (sub of parent)
- [ ] WF-XXX IDs globally unique across all `use-cases/0N-*.md §C` (no reuse across domains)
- [ ] Once assigned, IDs never change (no renumbering when adding new)

#### Per-Domain File Structural (each `use-cases/0N-*.md`)
- [ ] All 7 sections A→G populated (no empty sections, no `[TBD]`)
- [ ] §A.2 Scope Boundary declares IN scope + OUT scope (handoff to other domains)
- [ ] §B Use Cases: each UC has Main Flow table + Alternative Flows (each as subsection) + ACs (EARS notation: WHEN/IF/THEN) + State Variations (≥ 2 contexts)
- [ ] §C Screen-Context Use Cases: every owned screen has Archetype (5 options) + Density (3 options) + Intent (1st person) + Primary Action (exactly 1) + 4 Action Layers + Content Zones (A/B/C/D per archetype) + Entry/Exit + ≥ 3 State Variations
- [ ] §D Task Flows: TF-XXX tables with decision points + recovery paths
- [ ] §E Sub-Flows: SF-XXX for every Medium/Dense screen with Component + Haptic (§3) + Visual (§4) + Recovery (§5) citations
- [ ] §F Scenarios: happy paths + edge cases + persona-based
- [ ] §G Cross-Domain References: Hands off TO + Hands off FROM + Shared screens (all 3 subsections)

#### Reaction Citations (catalog discipline)
- [ ] Every Main Flow row has Haptic (§3), Visual (§4), Recovery (§5) citations OR `—` (not applicable)
- [ ] Every Alternative Flow cites ≥ 1 reaction from `_actions-catalog.md §X.Y`
- [ ] Every Sub-Flow cites §3 Haptic + §4 Visual + §5 Recovery
- [ ] NO invented reaction patterns (only base catalog or Extension Log entries)

#### Creative Decomposition (Step 0)
- [ ] §0.1 Feature Explosion: each PRD feature yielded ≥ 3 UC candidates
- [ ] §0.2 Context Storming: each UC has ≥ 2 context variations (first-time, returning, power-user, offline, error)
- [ ] §0.3 Repetition Audit: actions like Share/Export (3+), Save/Bookmark (2+), Delete (2+), Upgrade (3+) have multiple placements
- [ ] §0.4 Screen Architecture Canvas: tab-level sections (3-5), modals as first-class screens, max depth 3

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every High-priority UC has ≥ 1 TF-XXX (task flow)
- [ ] Every Medium/Dense screen has ≥ 1 SF-XXX (sub-flow)
- [ ] Every UC has `Screens Involved`, `Primary Screen`, `Entry Point`, `Exit Point` fields
- [ ] Every screen has User Intent written in 1st person ("I want to...")
- [ ] §4 Use Case Priorities consolidated: Must-Have / Should-Have / Nice-to-Have

### Cross-Document (downstream consumers)
- [ ] Functional_Requirements (Step 4) will mirror `0N-[slug].md` file names (slug 1:1)
- [ ] Functional_Requirements will carry forward ACs verbatim from this §B
- [ ] Wireframes (Step 3F) will use WF-XXX IDs assigned here in §0.4 (binding contract)
- [ ] Roadmap (Step 6) will use UC-XXX references in spec Covers

---

## §6. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md` (incl. Product Overview section + §7.2.1 for medium/large)
**Sister files**: `./use-cases/_actions-catalog.md`, `./use-cases/_screen-uc-coverage.md`, `./use-cases/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. There is no monolithic intermediate. Every new project that runs `project-docs-uc` produces the master + N domain files in one pass.