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

## §5. Quality Gates

Before marking this Use Cases set complete, verify:

- [ ] Every UC maps to at least 1 screen in `_screen-uc-coverage.md §1`
- [ ] Every screen covers at least 1 UC in `_screen-uc-coverage.md §2` (no orphan screens)
- [ ] Total UCs ≥ 3 × Total PRD features (Explosion Rule)
- [ ] Every reaction in any UC cites `_actions-catalog.md §X.Y` (no invented patterns)
- [ ] Every domain file has all 7 sections A→G populated (no empty sections)
- [ ] Every domain file's §A.2 Scope Boundary declares IN / OUT
- [ ] Every domain file's §G declares Cross-Domain References (in/out)
- [ ] Every High-priority UC has at least 1 task flow (TF-XXX)
- [ ] Every Medium/Dense screen has at least 1 sub-flow (SF-XXX)
- [ ] WF-XXX IDs are unique across all domain files (no reuse, no overlap)
- [ ] All `_screen-uc-coverage.md §3` Screen-Intent Summary rows match domain file §C content

---

## §6. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md`, `Project_Overview.md`
**Sister files**: `./use-cases/_actions-catalog.md`, `./use-cases/_screen-uc-coverage.md`, `./use-cases/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. There is no monolithic intermediate. Every new project that runs `project-docs-uc` produces the master + N domain files in one pass.