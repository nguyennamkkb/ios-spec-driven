# [Project Name] — Functional Requirements

> **Master Index** — read first.
> Per-domain FRs live in `./functional-requirements/`.
> NFR vocabulary: `./functional-requirements/_nfr-catalog.md`.
> FR ↔ UC traceability: `./functional-requirements/_fr-uc-traceability.md`.
> Source Use Cases: `./use-cases/` (must be approved first).

This is the **master index** for the Functional Requirements document set. It contains project meta, conventions, total counts, the domain map, and links to the cross-cutting files. All detailed FR content (per-FR description, input, processing, business rules, validation rules, error handling, acceptance criteria, NFR mapping) lives in per-domain files under `./functional-requirements/`.

---

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `FR-XXX` | Functional Requirement | Sequential per project, never renumbered | FR-001 |
| `NFR-XXX` | Non-Functional Requirement | Cited from `_nfr-catalog.md §X.Y` | NFR via §1.1 |
| `BR-XXX.Y` | Business Rule | `.Y` = rule index for that FR | BR-007.2 |
| `VR-XXX.Y` | Validation Rule | `.Y` = rule index for that FR | VR-007.1 |
| `ERR-XXX.Y` | Error Scenario | `.Y` = error index for that FR | ERR-007.1 |
| `AC-XXX.Y` | Acceptance Criterion (EARS) | Carried forward verbatim from UC | AC-007.1 |
| `UC-XXX` | Source Use Case | Reference to `use-cases/0N-[slug].md` | UC-007 |

**Stable IDs**: once assigned, never change. New items get new IDs, no renumbering.

**Catalog citations** (mandatory):
- Every FR's NFR mapping cites `_nfr-catalog.md §X.Y` (e.g., `[NFR §1.2 API response time]`)
- Every FR's user-facing error path cites `use-cases/_actions-catalog.md §X.Y` (e.g., `[Alert §1.1]`)

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Project Size | Small (<5 features) / Medium (5-10) / Large (10+) |
| Total UCs (source) | [auto-count from `use-cases/0N-*.md`] |
| Total FRs | [auto-count from `functional-requirements/0N-*.md`] |
| Total BRs | [auto-count across all domains] |
| Total VRs | [auto-count across all domains] |
| Total ERRs | [auto-count across all domains] |
| Total ACs (carried forward) | [auto-count; must equal UC AC count] |
| Total NFRs (cited) | [auto-count distinct §X.Y citations] |
| Total Domains | [count of `0N-*.md` files] |
| Source PRD | [path] |
| Source Use Cases | `use-cases/` (must be approved before this) |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Domain Map

> One FR domain per PRD feature group. **Slug MUST match the corresponding `use-cases/0N-[slug].md` slug 1:1** so domain files line up between UC and FR.

| # | FR File | Source UC File | Source PRD § | # FRs | # BRs | # VRs | # ERRs | # ACs | Owner |
|---|---------|----------------|---------------|-------|-------|-------|--------|-------|-------|
| 01 | `functional-requirements/01-[slug].md` | `use-cases/01-[slug].md` | §2.1 | N | N | N | N | N | [Tech Lead] |
| 02 | `functional-requirements/02-[slug].md` | `use-cases/02-[slug].md` | §2.2 | N | N | N | N | N | [Tech Lead] |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

**Reading order** = PRD feature-group order = same as `use-cases/`.

---

## §3. Reading Order

For a new reader (Tech Lead, developer, QA, agent):

1. `../PRD.md` §5 Product Truth → find which feature group owns your feature
2. `../Feature_Screen.md` (`FS-XXX`) → read the screens + functions (source of truth)
3. `./functional-requirements/0N-[slug].md` §B Functional Requirements → read the FRs that satisfy those functions
4. `./functional-requirements/_nfr-catalog.md` → look up NFR measurement templates
5. `./functional-requirements/_fr-uc-traceability.md` §6 AC Carry-Forward Verification → confirm every UC AC appears verbatim in FR

For agents (`project-docs-wireframes`, downstream):

1. Read `./Functional_Requirements.md` §1 Project Meta + §2 Domain Map (lightweight)
2. Read `./functional-requirements/_nfr-catalog.md` once (cache)
3. Read `./functional-requirements/_fr-uc-traceability.md` §1 UC → FR Coverage to find which FRs cover your target screen
4. Read **only** the matching `functional-requirements/0N-[slug].md` (the one owning the UCs for the target screen)
5. For the source UCs, also read the matching `use-cases/0N-[slug].md` §B (selective — just for the FRs you are processing)

**DO NOT** load every domain file. **DO NOT** read the monolithic v1.x structure.

---

## §4. Cross-Cutting Files

Three files live alongside the master:

| File | Purpose | Maintained by |
|------|---------|----------------|
| `./functional-requirements/_nfr-catalog.md` | Canonical NFR vocabulary (5 categories: Performance, Security, Reliability, Usability, Scalability). Per-app selection table at bottom. | Tech Lead (shared) |
| `./functional-requirements/_fr-skeleton.md` | 7-section reference template for any `0N-*.md` domain file. | `project-docs-fr` agent |
| `./functional-requirements/_fr-uc-traceability.md` | Cross-cutting matrices: UC → FR, FR → UC, Domain alignment, NFR coverage, AC carry-forward verification. | `project-docs-fr` orchestrator |

---

## §5. Quality Check

> Self-verify AFTER writing each per-domain file. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Master Index Structural
- [ ] Master file ≤ 200 lines (this file)
- [ ] §0 Document Conventions includes ALL ID schemes: FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y
- [ ] §1 Project Meta filled: counts (UCs/FRs/BRs/VRs/ERRs/ACs/NFRs/Domains), source PRD, source Use Cases path
- [ ] §2 Domain Map: one row per FR file, paired with matching UC file (slug 1:1 visible)
- [ ] §6 NFR Summary: per-app selection table from `_nfr-catalog.md`

#### Coverage Rules (the most critical checks)
- [ ] Every FR has `Source UC:` field pointing to valid UC-XXX in `use-cases/0N-*.md §B`
- [ ] Every UC across all `use-cases/0N-*.md §B` has ≥ 1 FR in matching `functional-requirements/0N-[slug].md §B` (NO orphan UCs or orphan FRs)
- [ ] Total FR count ≥ Total UC count (every UC has ≥ 1 FR; complex UCs may produce 2-3 FRs)
- [ ] Slug 1:1 match between `functional-requirements/0N-[slug].md` and `use-cases/0N-[slug].md` (same index `0N`, same slug)

#### AC Carry-Forward (critical invariant)
- [ ] Every FR's `Acceptance Criteria` matches source UC's `AC-XXX.Y` **character-identical** (including WHEN/IF/THEN/WHERE keywords, whitespace, punctuation)
- [ ] Verified via `_fr-uc-traceability.md §6` AC Carry-Forward Verification table — all rows show ✓
- [ ] Total AC count in FR = Total AC count in source UC (no additions, no omissions)

#### NFR & Reaction Citations (catalog discipline)
- [ ] Every FR's `NFRs Satisfied` cites ≥ 1 `_nfr-catalog.md §X.Y` (with measurable target)
- [ ] Every FR's user-facing `Error Handling` cites `use-cases/_actions-catalog.md §X.Y`
- [ ] Every FR's system `Error Handling` cites `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy)
- [ ] NO invented NFR patterns (only base catalog or Extension Log entries)
- [ ] NO invented reaction patterns

#### IDs & Sequence
- [ ] FR-XXX sequential within each domain file (no gaps, no duplicates globally)
- [ ] BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y use `.Y` correctly (sub of parent FR)
- [ ] AC-XXX.Y matches source UC's AC-XXX.Y verbatim (no renumbering)

#### Per-Domain File Structural (each `functional-requirements/0N-*.md`)
- [ ] All 9 sections A→G populated (with B bis + B ter for FR-specific matrices)
- [ ] §A.2 Scope Boundary declares IN / OUT (handoff to other domains)
- [ ] §B Functional Requirements: each FR has ALL fields: Source UC, Description, Input, Processing, Output, BR, VR, ERR, AC, NFRs Satisfied, Screens Touched
- [ ] §B bis Component Behavior Matrix: rows for every multi-screen FR expression
- [ ] §B ter Context-Dependent Behaviors: ≥ 2 rows per High-priority FR (states, contexts)
- [ ] §C Validation & Business Rules Index: BR + VR tables complete
- [ ] §D Error Scenarios Index: ERR table complete
- [ ] §E Acceptance Criteria Index: AC table with testable flag + status
- [ ] §F NFR Mapping: which NFRs this domain satisfies, with test approach
- [ ] §G Cross-Domain References: Hands off TO + FROM + Shared NFRs

### 🟡 MINOR (should pass — warn if fail)

- [ ] Every FR's Priority matches source UC's Priority (High→P0, Medium→P1, Low→P2) — no override
- [ ] Every High-priority FR has ≥ 2 context-dependent behavior rows in §B ter
- [ ] Every multi-screen FR appears in §B bis Component Behavior Matrix
- [ ] Total BRs / VRs / ERRs are indexed in §C and §D of each domain file
- [ ] Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines (split into folder)
- [ ] AC carry-forward verbatim (no rewriting, no "fixing")

### Cross-Document (downstream consumers)
- [ ] Wireframes (Step 3C) will mirror `0N-[slug].md` file names (slug 1:1 with this set)
- [ ] Wireframes will use Source FR cite in §B for each screen
- [ ] Roadmap (Step 6) will use FR-XXX in spec `Covers` field
- [ ] NFR Summary in §6 will be cited by Roadmap and downstream specs

---

## §6. NFR Summary

> Full NFR catalog in `./functional-requirements/_nfr-catalog.md`. This is the per-app selection.

| NFR (cite catalog §X.Y) | Category | Selected for this project? | Test approach |
|--------------------------|----------|------------------------------|---------------|
| `[NFR §1.1 App launch time]` | Performance | Yes | Cold start on [device] |
| `[NFR §1.2 API response time]` | Performance | Yes | Load test [N] req/s |
| `[NFR §1.3 Screen render time]` | Performance | Yes | FPS profiler on list screens |
| `[NFR §2.1 Data at rest]` | Security | Yes | iOS Data Protection audit |
| `[NFR §2.2 Data in transit]` | Security | Yes | TLS version check |
| `[NFR §2.3 Authentication]` | Security | Yes (if accounts) | Biometric + session test |
| `[NFR §3.1 Crash-free rate]` | Reliability | Yes | Crashlytics ≥ 99.5% |
| `[NFR §4.1 VoiceOver]` | Usability | Yes | Accessibility audit |
| `[NFR §4.2 Dynamic Type]` | Usability | Yes | Manual test XS→AX5 |
| `[NFR §4.3 Color contrast]` | Usability | Yes | WCAG AA audit |
| `[NFR §5.4 App size]` | Scalability | Yes | App Store Connect report |
| ... | ... | ... | ... |

Selection based on app type — see `_nfr-catalog.md` "Selection by App Type" table.

---

## §7. Sub-Spec Rule (Large Domains)

> Per `project-docs-contract` Sub-Spec Splitting: any FR domain with **>5 high-priority FRs** OR **>15 total FRs** must be split into a sub-spec folder.

When triggered, the structure becomes:

```
functional-requirements/0N-[slug]/
├── 00-index.md              # mirror of flat file's §A + §G
├── 01-[sub-feature-1].md    # FR-XXX to FR-YYY
├── 02-[sub-feature-2].md    # FR-YYY+1 to FR-YYY+N
└── ...
```

- The main flat file `0N-[slug].md` becomes an index linking to sub-specs.
- IDs stay globally unique across all sub-specs.
- `_fr-uc-traceability.md §3` updated to reflect the new structure.

This rule mirrors the v1.x contract's `FR_auth.md` pattern but applies per-domain instead of per-section.

---

## §8. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md` (incl. §7.2.1 architecture decisions), `use-cases/` (must be approved first), `Prototype_Concept.md` (approved concept direction), `wireframes/` (design evidence)
**Sister files**: `./functional-requirements/_nfr-catalog.md`, `./functional-requirements/_fr-skeleton.md`, `./functional-requirements/_fr-uc-traceability.md`, `./functional-requirements/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. There is no monolithic intermediate. Every new project that runs `project-docs-fr` produces the master + N domain files in one pass, after PRD §5 + Design Direction + Feature Screens are approved.

**Slug alignment rule**: `functional-requirements/0N-[slug].md` slug must match `wireframes/0N-[slug].md` slug 1:1, so downstream agents can look up FR by screen domain.