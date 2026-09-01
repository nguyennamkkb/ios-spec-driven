# [Project Name] — Use Cases

> **Master Index** — read first.
> Per-domain UCs live in `./use-cases/`.
> Reactions vocabulary: `./use-cases/_actions-catalog.md`.

This is the **master index** for the Use Cases document set. It contains project meta, conventions, the creative-decomposition summary, and a domain map. All detailed UC content (actors, behavior, alternative flows, acceptance criteria, state variations, goal flows, sub-flows, and scenarios) lives in per-domain files under `./use-cases/`.

**Boundary:** Use Cases define Product Truth — what the user is trying to achieve, what the system must do, and what must remain true. They do **not** decide screens, navigation, layout, content zones, visual style, or `WF-XXX` IDs. Those decisions begin in Step 3.

---

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `UC-XXX` | Use Case | Sequential per project, never renumbered | UC-001 |
| `AF-XXX.Y` | Alternative Flow | `.Y` = scenario index for that UC | AF-001.1 |
| `AC-XXX.Y` | Acceptance Criterion (EARS) | `.Y` = scenario index for that UC | AC-001.2 |
| `BR-XXX.Y` | Business Rule | `.Y` = rule index for that UC | BR-001.1 |
| `GF-XXX` | Goal Flow | UC-level goal progression, no screen binding | GF-001 |
| `SF-XXX` | Sub-Flow | State transition or micro-interaction, not screen-bound | SF-001 |
| `FR-XXX` / `NFR-XXX` | Functional / Non-Functional Requirement | Owned by FR skill | FR-007 |

**Stable IDs**: once assigned, never change. New items get new IDs.

**Reaction vocabulary**: every user-facing or observable reaction in any UC cites `./use-cases/_actions-catalog.md §X.Y`. Never invent a new pattern — extend the catalog explicitly.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Project Size | Small (<5 features) / Medium (5-10) / Large (10+) |
| Total UCs | [auto-count from domain files] |
| Total Goal Flows | [auto-count from domain files] |
| Total Domains | [count of `0N-*.md` files] |
| Primary Personas | [from PRD §3] |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Creative Decomposition Summary

> Full creative decomposition lives in each domain file. This is the condensed view for quick orientation.

### §2.1 Feature Explosion (compact)

| PRD Feature | Domain File | UC Count | Frequency / Value |
|-------------|-------------|----------|------------------|
| [Feature 1] | `use-cases/0N-[slug].md` | N | Daily / Weekly / One-time |
| [Feature 2] | `use-cases/0N-[slug].md` | N | Daily / Weekly / One-time |
| ... | ... | ... | ... |

**Explosion Rule check:** Total UCs ≥ 3 × Total PRD features. If below, re-decompose.

### §2.2 Experience Intent Candidate Summary

> These are behavioral/perceptual observations for `project-docs-experience` in Step 3A. They are not EI allocations, screen hints, attention anchors, or layout proposals.

| UC / Domain | Candidate observation | Source behavior |
|-------------|-----------------------|-----------------|
| UC-XXX / [domain] | [what the user may need to understand, feel, or notice] | UC-XXX / PRD §X |
| ... | ... | ... |

**Ownership:** `project-docs-experience` deduplicates these observations and allocates `EI-XXX`. Use Cases never allocate EI IDs.

### §2.3 Repetition Audit (compact)

| Action / Goal | Goal context 1 | Goal context 2 | Goal context 3 | UCs / Domains |
|---------------|----------------|----------------|----------------|---------------|
| [Share / Export] | [after success] | [from history] | [from detail] | UC-XXX, UC-YYY |
| [Save / Bookmark] | [during discovery] | [after completion] | [manage later] | UC-XXX, UC-YYY |
| ... | ... | ... | ... | ... |

**Rule:** audit repeated goals and contexts, not screen positions. Full evidence lives in Alternative Flows and State Variations in the domain files.

---

## §3. Domain Map

> One domain per PRD feature group. Slug = lowercase, hyphenated from feature group name (e.g., "Authentication & Account" → `auth-account`). Each domain owns its Product Truth end-to-end.

| # | File | Domain | Source PRD § | # UCs | # Goal Flows | Owner |
|---|------|--------|---------------|-------|--------------|-------|
| 01 | `use-cases/01-[slug].md` | [name from PRD §2.1] | §2.1 | N | N | [PM] |
| 02 | `use-cases/02-[slug].md` | [name from PRD §2.2] | §2.2 | N | N | [PM] |
| 03 | `use-cases/03-[slug].md` | [name from PRD §2.3] | §2.3 | N | N | [PM] |
| ... | ... | ... | ... | ... | ... | ... |

**Reading order** = domain order above = PRD feature-group order.

---

## §4. Reading Order

For a new reader (PM, designer, agent):

1. `./use-cases/_actions-catalog.md` — canonical reaction vocabulary
2. `./use-cases/0N-*.md` — domain files in PRD order
3. `./use-cases/_domain-skeleton.md` — reference only when writing new domain content

For downstream agents:

1. Read `Use_Cases.md` §1 Project Meta + §3 Domain Map.
2. Read `use-cases/_actions-catalog.md` once and cache it.
3. Read only the matching domain file(s), not every domain file.
4. `project-docs-experience` consumes behavioral observations and allocates EI in Step 3A.
5. `project-docs-wireframes` consumes UC behavior and Goal Flows in Step 3B–3F; it decides composition and allocates `WF-XXX` only after the UX Direction Gate.
6. `project-docs-fr` consumes UC behavior, rules, states, and ACs after Step 3; it does not derive requirements from a screen decision made here.

---

## §5. Quality Check

> Self-verify AFTER writing each per-domain file. Unchecked item = incomplete. The user reviews and approves before the next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Master Index Structural
- [ ] Master file ≤ 200 lines (this file)
- [ ] §0 Document Conventions includes UC-XXX, AF-XXX.Y, AC-XXX.Y, BR-XXX.Y, GF-XXX, SF-XXX
- [ ] §1 Project Meta filled: Project Name, Size, counts, status
- [ ] §2 Creative Decomposition Summary present (compact tables only, not full content)
- [ ] §3 Domain Map populated: one row per `use-cases/0N-*.md` file, with UC and Goal Flow counts
- [ ] §6 Document Version set: v2.3 split format

#### Product Truth Coverage
- [ ] Every PRD feature yields ≥ 3 UC candidates before selection
- [ ] Every MVP feature has at least one approved UC
- [ ] Every UC has a Main Flow, Alternative Flows or an explicit `—`, EARS Acceptance Criteria, and ≥ 2 State Variations
- [ ] Every High-priority UC has a Goal Flow or an explicit reason why no separate Goal Flow is needed
- [ ] Every Goal Flow references UC-XXX only and describes a goal progression without screen/layout assumptions
- [ ] Every Business Rule and Acceptance Criterion is concrete and testable

#### IDs & Sequence
- [ ] UC-XXX, GF-XXX, and SF-XXX are sequential and globally unique
- [ ] AF-XXX.Y, AC-XXX.Y, and BR-XXX.Y use `.Y` notation correctly under their parent UC
- [ ] No `WF-XXX`, `VD-XXX`, or `EI-XXX` is allocated in Use Cases
- [ ] Once assigned, IDs never change (no renumbering when adding new items)

#### Per-Domain File Structural (each `use-cases/0N-*.md`)
- [ ] All 6 sections A→F populated (no empty sections, no `[TBD]`)
- [ ] §A Domain Overview declares What, Scope IN/OUT, Primary Actors, and goal-level Entry/Exit
- [ ] §B Use Cases include behavior, rules, Main Flow, Alternative Flows, EARS ACs, State Variations, and Experience Implications observations
- [ ] §C Goal Flows use UC-only references and layout-independent language
- [ ] §D Sub-Flows describe state transitions and cite the reaction catalog without binding to a screen
- [ ] §E Scenarios cover happy paths, edge cases, and personas
- [ ] §F Cross-Domain References declare hands-off TO, hands-off FROM, and Shared goals

#### Reaction Citations (catalog discipline)
- [ ] Every Main Flow reaction has a catalog §X.Y citation or `—`
- [ ] Every Alternative Flow cites ≥ 1 reaction from `_actions-catalog.md §X.Y` or `—`
- [ ] Every Sub-Flow cites relevant haptic, visual, and recovery reactions or `—`
- [ ] NO invented reaction patterns (only base catalog or Extension Log entries)

#### Creative Decomposition (Step 0)
- [ ] §0.1 Feature Explosion: each PRD feature yielded ≥ 3 UC candidates
- [ ] §0.2 Context Storming: each UC has ≥ 2 behavior/context variations
- [ ] §0.3 Repetition Audit: repeated goals are checked across meaningful contexts
- [ ] §0.4 EI Candidate Enumeration: observations are behavior-derived and non-binding

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every High-priority UC has a clear success outcome and recovery path
- [ ] Every UC has explicit Priority (High/Medium/Low) and Complexity (High/Medium/Low)
- [ ] §4 Use Case Priorities consolidated: Must-Have / Should-Have / Nice-to-Have
- [ ] Cross-domain handoffs name goals or UC-XXX, never screens

### Cross-Document (downstream consumers)
- [ ] Functional Requirements (Step 4) carries forward ACs verbatim from §B
- [ ] Experience Model (Step 3A) consumes `Experience Implications` and independently allocates EI-XXX
- [ ] Concept Sprint / Wireframes (Step 3B–3F) consumes UC behavior and Goal Flows; it decides screens, composition, and WF-XXX
- [ ] UX Flows (Step 5) references the approved Wireframes and UC behavior, not a preallocated screen matrix
- [ ] Roadmap (Step 6) uses UC-XXX references in spec `Covers`

---

## §6. Document Version

**Version**: 2.3 (v2.3 Concept-First pipeline; split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md` (incl. Product Overview section + §7.2.1 for medium/large)
**Sister files**: `./use-cases/_actions-catalog.md`, `./use-cases/_domain-skeleton.md`, `./use-cases/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. There is no monolithic intermediate. Every new project that runs `project-docs-uc` produces the master + N domain files in one pass.
