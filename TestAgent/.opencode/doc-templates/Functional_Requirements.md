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

1. `../Use_Cases.md` §3 Domain Map → find which UC domain owns your feature
2. `../use-cases/0N-[slug].md` §B Use Cases → read the UCs (source of truth)
3. `./functional-requirements/0N-[slug].md` §B Functional Requirements → read the FRs that satisfy those UCs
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

## §5. Quality Gates

Before marking this FR set complete, verify:

- [ ] Every FR has `Source UC:` field pointing to a valid UC-XXX in `use-cases/`
- [ ] Every UC across `use-cases/0N-*.md §B` has ≥1 FR in the matching `functional-requirements/0N-[slug].md §B` (no orphan UCs or orphan FRs)
- [ ] Every FR's `Acceptance Criteria` matches the source UC's `AC-XXX.Y` **verbatim** (whitespace / WHEN-IF-THEN keywords included)
- [ ] Every FR's `NFRs Satisfied` cites at least one `_nfr-catalog.md §X.Y` (every FR has measurable targets)
- [ ] Every FR's `Error Handling` cites either a NFR (system behavior) or a UC reaction catalog entry (user-facing) — no ungrounded errors
- [ ] Every domain file has all 7 sections A→G populated
- [ ] Every domain file §A.2 declares IN / OUT scope
- [ ] Every domain file §G declares cross-domain references
- [ ] Total BRs / VRs / ERRs are indexed in §C and §D of each domain file
- [ ] No invented NFR patterns — every NFR is from `_nfr-catalog.md §X.Y` or explicitly added to the catalog
- [ ] Slug 1:1 match between `functional-requirements/0N-[slug].md` and `use-cases/0N-[slug].md`
- [ ] If a domain has >5 high-priority FRs or >15 total FRs, sub-spec rule applied (see `_fr-uc-traceability.md §7`)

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
**Dependencies**: `PRD.md`, `Project_Overview.md`, `use-cases/` (must be approved first)
**Sister files**: `./functional-requirements/_nfr-catalog.md`, `./functional-requirements/_fr-skeleton.md`, `./functional-requirements/_fr-uc-traceability.md`, `./functional-requirements/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. There is no monolithic intermediate. Every new project that runs `project-docs-fr` produces the master + N domain files in one pass, after `project-docs-uc` is approved.

**Slug alignment rule**: `functional-requirements/0N-[slug].md` slug must match `use-cases/0N-[slug].md` slug 1:1, so downstream agents can look up FR by UC's domain.