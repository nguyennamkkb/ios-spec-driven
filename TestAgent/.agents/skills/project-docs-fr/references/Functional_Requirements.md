# [Project Name] — Functional Requirements

> **Master Index** — read first.
> Per-domain FRs live in `./functional-requirements/`.
> NFR vocabulary: `./functional-requirements/_nfr-catalog.md`.
> FR ↔ UC traceability: `./functional-requirements/_fr-uc-traceability.md`.
> Source Product Truth: `PRD.md §5` (must be approved first).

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
| `UC-XXX` | Source Use Case | Reference to `PRD.md §5 Product Truth` | UC-007 |

**Stable IDs**: once assigned, never change. New items get new IDs, no renumbering.

**Catalog citations** (mandatory):
- Every FR's NFR mapping cites `_nfr-catalog.md §X.Y` (e.g., `[NFR §1.2 API response time]`)
- Every FR's user-facing error path cites `use-cases/_actions-catalog.md §X.Y` (project copy, seeded by FR P2) (e.g., `[Alert §1.1]`)

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Project Size | Small (<5 features) / Medium (5-10) / Large (10+) |
| Total UCs (source) | [auto-count from `PRD.md §5`] |
| Total FRs | [auto-count from `functional-requirements/0N-*.md`] |
| Total BRs | [auto-count across all domains] |
| Total VRs | [auto-count across all domains] |
| Total ERRs | [auto-count across all domains] |
| Total ACs (carried forward) | [auto-count; must equal UC AC count] |
| Total NFRs (cited) | [auto-count distinct §X.Y citations] |
| Total Domains | [count of `0N-*.md` files] |
| Source PRD | [path] |
| Source Product Truth | `PRD.md §5` (must be approved before this) |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Domain Map

> One FR domain per PRD feature group. **Slug MUST match the corresponding `wireframes/0N-[slug].md` slug 1:1** so domain files line up.

| # | FR File | Source UC File | Source PRD § | # FRs | # BRs | # VRs | # ERRs | # ACs | Owner |
|---|---------|----------------|---------------|-------|-------|-------|--------|-------|-------|
| 01 | `functional-requirements/01-[slug].md` | `PRD.md §5` | §2.1 | N | N | N | N | N | [Tech Lead] |
| 02 | `functional-requirements/02-[slug].md` | `PRD.md §5` | §2.2 | N | N | N | N | N | [Tech Lead] |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

**Reading order** = PRD feature-group order (PRD §5).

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
5. For the source UCs, also read `PRD.md §5` (selective — just for the FRs you are processing)

**DO NOT** load every domain file — read only the matching per-domain file (selective-read).

---

## §4. Cross-Cutting Files

Three files live alongside the master:

| File | Purpose | Maintained by |
|------|---------|----------------|
| `./functional-requirements/_nfr-catalog.md` | Canonical NFR vocabulary (5 categories: Performance, Security, Reliability, Usability, Scalability). Per-app selection table at bottom. | Tech Lead (shared) |
| `./functional-requirements/_fr-skeleton.md` | 7-section reference template for any `0N-*.md` domain file. | `project-docs-fr` agent |
| `./functional-requirements/_fr-uc-traceability.md` | Cross-cutting matrices: UC → FR, FR → UC, Domain alignment, NFR coverage, AC carry-forward verification. | `project-docs-fr` orchestrator |

---

## §5. Checklist

> Self-verify AFTER writing each per-domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Master Index Structural
- [ ] **[REQUIRED]** Master file ≤ 200 lines (this file) (§5)
- [ ] **[REQUIRED]** §0 Document Conventions includes ALL ID schemes: FR-XXX, NFR-XXX, BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y, AC-XXX.Y (§5)
- [ ] **[REQUIRED]** §1 Project Meta filled: counts (UCs/FRs/BRs/VRs/ERRs/ACs/NFRs/Domains), source PRD, source Product Truth (PRD §5) (§5)
- [ ] **[REQUIRED]** §2 Domain Map: one row per FR file, paired with PRD §5 UC group (slug 1:1 visible) (§5)
- [ ] **[REQUIRED]** §6 NFR Summary: per-app selection table from `_nfr-catalog.md` (§5)

#### Coverage Rules (the most critical checks)
- [ ] **[REQUIRED]** Every FR has `Source UC:` field pointing to valid UC-XXX in `PRD.md §5` (§5)
- [ ] **[REQUIRED]** Every UC in `PRD.md §5` has ≥ 1 FR in matching `functional-requirements/0N-[slug].md §B` (NO orphan UCs or orphan FRs) (§5)
- [ ] **[REQUIRED]** Total FR count ≥ Total UC count (every UC has ≥ 1 FR; complex UCs may produce 2-3 FRs) (§5)
- [ ] **[REQUIRED]** Slug 1:1 match between `functional-requirements/0N-[slug].md` and the PRD §5 feature-group slug (same index `0N`, same slug) (§5)

#### AC Carry-Forward (critical invariant)
- [ ] **[REQUIRED]** Every FR's `Acceptance Criteria` matches source UC's `AC-XXX.Y` **character-identical** (including WHEN/IF/THEN/WHERE keywords, whitespace, punctuation) (§5)
- [ ] **[REQUIRED]** Verified via `_fr-uc-traceability.md §6` AC Carry-Forward Verification table — all rows show ✓ (§5)
- [ ] **[REQUIRED]** Total AC count in FR = Total AC count in source UC (no additions, no omissions) (§5)

#### NFR & Reaction Citations (catalog discipline)
- [ ] **[REQUIRED]** Every FR's `NFRs Satisfied` cites ≥ 1 `_nfr-catalog.md §X.Y` (with measurable target) (§5)
- [ ] **[REQUIRED]** Every FR's user-facing `Error Handling` cites `use-cases/_actions-catalog.md §X.Y` (project copy, seeded by FR P2) (§5)
- [ ] **[REQUIRED]** Every FR's system `Error Handling` cites `_nfr-catalog.md §X.Y` (e.g., §3.5 Retry strategy) (§5)
- [ ] **[REQUIRED]** NO invented NFR patterns (only base catalog or Extension Log entries) (§5)
- [ ] **[REQUIRED]** NO invented reaction patterns (§5)

#### IDs & Sequence
- [ ] **[REQUIRED]** FR-XXX sequential within each domain file (no gaps, no duplicates globally) (§5)
- [ ] **[REQUIRED]** BR-XXX.Y, VR-XXX.Y, ERR-XXX.Y use `.Y` correctly (sub of parent FR) (§5)
- [ ] **[REQUIRED]** AC-XXX.Y matches source UC's AC-XXX.Y verbatim (no renumbering) (§5)

#### Per-Domain File Structural (each `functional-requirements/0N-*.md`)
- [ ] **[REQUIRED]** All 9 sections A→G populated (with B bis + B ter for FR-specific matrices) (§5)
- [ ] **[REQUIRED]** §A.2 Scope Boundary declares IN / OUT (handoff to other domains) (§5)
- [ ] **[REQUIRED]** §B Functional Requirements: each FR has ALL fields: Source UC, Description, Input, Processing, Output, BR, VR, ERR, AC, NFRs Satisfied, Screens Touched (§5)
- [ ] **[REQUIRED]** §B bis Component Behavior Matrix: rows for every multi-screen FR expression (§5)
- [ ] **[REQUIRED]** §B ter Context-Dependent Behaviors: ≥ 2 rows per High-priority FR (states, contexts) (§5)
- [ ] **[REQUIRED]** §C Validation & Business Rules Index: BR + VR tables complete (§5)
- [ ] **[REQUIRED]** §D Error Scenarios Index: ERR table complete (§5)
- [ ] **[REQUIRED]** §E Acceptance Criteria Index: AC table with testable flag + status (§5)
- [ ] **[REQUIRED]** §F NFR Mapping: which NFRs this domain satisfies, with test approach (§5)
- [ ] **[REQUIRED]** §G Cross-Domain References: Hands off TO + FROM + Shared NFRs (§5)

### Suggested checks (non-blocking)

- [ ] **[OPTIONAL]** Every FR's Priority matches source UC's Priority (High→P0, Medium→P1, Low→P2) — no override
- [ ] **[OPTIONAL]** Every High-priority FR has ≥ 2 context-dependent behavior rows in §B ter
- [ ] **[OPTIONAL]** Every multi-screen FR appears in §B bis Component Behavior Matrix
- [ ] **[OPTIONAL]** Total BRs / VRs / ERRs are indexed in §C and §D of each domain file
- [ ] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High FRs OR >15 total FRs OR >500 lines (split into folder)
- [ ] **[OPTIONAL]** AC carry-forward verbatim (no rewriting, no "fixing")

### Cross-Document (downstream consumers)
- [ ] **[REQUIRED]** This set mirrors the `wireframes/0N-[slug].md` file names (Stage 5 allocated the slug order) (§5)
- [ ] **[REQUIRED]** Each FR cites its design evidence (`WF-XXX` in §B where applicable) — behavior source stays PRD/FS (§5)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use FR-XXX in spec `Covers` field (§5)
- [ ] **[REQUIRED]** NFR Summary in §6 will be cited by Roadmap and downstream specs (§5)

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

This rule applies per-domain instead of per-section.

---

## §8. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md` (incl. §7.2.1 architecture decisions), `PRD.md §5` (must be approved first), `Design_Direction.md §§1–3` + rejected archive (approved concept direction), `wireframes/` (design evidence)
**Sister files**: `./functional-requirements/_nfr-catalog.md`, `./functional-requirements/_fr-skeleton.md`, `./functional-requirements/_fr-uc-traceability.md`, `./functional-requirements/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. There is no monolithic intermediate. Every new project that runs `project-docs-fr` produces the master + N domain files in one pass, after PRD §5 + Design Direction + Feature Screens are approved.

**Slug alignment rule**: `functional-requirements/0N-[slug].md` slug must match `wireframes/0N-[slug].md` slug 1:1, so downstream agents can look up FR by screen domain.