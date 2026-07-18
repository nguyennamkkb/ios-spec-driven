# [Project Name] — Implementation Roadmap

> **Master Index** — read first.
> Per-domain feature specs live in `./roadmap/`.
> App-wide dependency graph: `./roadmap/_dependency-graph.md`.
> Consolidated phase view: `./roadmap/_phase-summary.md`.

This is the **master index** for the Implementation Roadmap document set. It contains project meta, conventions, phase timeline overview, domain map, dependency graph summary, traceability matrix summary, GAP analysis, and next-spec recommendation. All detailed feature spec registry + file breakdown + screen-to-file cross-reference lives in per-domain files under `./roadmap/`.

**project-structure = directories and files only.** Never include code in roadmap deliverables.

---

## §0. Document Conventions

| ID | Meaning | Format | Example |
|----|---------|--------|---------|
| `Phase-N` | Implementation phase | N = 1, 2, 3... | Phase-1 |
| `Spec-XXX` | Feature spec (sub-spec allowed) | Sequential per project | Spec-001 |
| `FeatureGroup-[SubFeature]` | Sub-spec name when FR split applies | Sub-spec inside domain folder | auth-login |
| `WF-XXX` | Screen implemented | Cite from `wireframes/` | WF-004 |
| `FR-XXX` | Functional Requirement covered | Cite from `functional-requirements/` | FR-007 |
| `UC-XXX` | Use Case covered | Cite from `use-cases/` | UC-007 |

**Stable IDs**: once assigned, never change.

**Sub-spec rule** (per-domain uniform): if a per-domain file has >5 High-priority FRs OR >15 total FRs OR >500 lines, split into `roadmap/0N-[slug]/` sub-folder with `00-index.md + 0M-[sub].md`.

**Phase constraints**: per `project-docs-contract` scaling — Small (1-2), Medium (2-4), Large (4+). Maximum 3 specs per phase.

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Project Size | Small / Medium / Large |
| Total Phases | [auto-count] |
| Total Feature Specs (excluding infra) | [auto-count from per-domain §B] |
| Total Sub-Specs (when triggered) | [auto-count] |
| Total Files (estimated) | [auto-count from per-domain §C] |
| Total Screens Covered | [auto-count distinct WF-XXX in per-domain §B] |
| Total FRs Covered | [auto-count distinct FR-XXX in per-domain §B] |
| Total UCs Covered | [auto-count distinct UC-XXX in per-domain §B] |
| Infra Specs | project-structure, shared-foundations (always present) |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. Phase Timeline Overview

> Compact view. Full per-phase entry/exit criteria + deliverables in `./roadmap/_phase-summary.md`.

| Phase | Theme | Specs | Deliverables | Duration |
|-------|-------|-------|--------------|----------|
| Phase-1 | Project bootstrap | project-structure | Directory layout + base configs | [X days] |
| Phase-1 | Foundation | shared-foundations | Design system + theme + utilities | [X days] |
| Phase-2 | Auth & Onboarding | auth-account, splash, onboarding | Login / Signup / Onboarding | [X days] |
| Phase-3 | Core features (depends on Phase-2) | browse-discovery, product-detail, cart-checkout | Main feature set | [X days] |
| Phase-4 | Engagement & retention | engagement, notifications | Likes / Saves / Push | [X days] |
| Phase-5 | Settings & system | settings, system-edge | Settings + edge handling | [X days] |

**Cumulative coverage**: by end of each phase, what % of FRs / screens / UCs are implemented?

---

## §3. Domain Map

> One roadmap domain per PRD feature group. **Slug 1:1 with `use-cases/`, `functional-requirements/`, `wireframes/`, `ux-flows/`** so all 5 doc sets align.

| # | File | Domain | Source PRD § | # Specs | # Files | # Screens | # FRs | # UCs | Owner |
|---|------|--------|---------------|---------|---------|------------|--------|--------|-------|
| 01 | `roadmap/01-[slug].md` | [name] | §2.1 | N | N | N | N | N | [Tech Lead] |
| 02 | `roadmap/02-[slug].md` | [name] | §2.2 | N | N | N | N | N | [Tech Lead] |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |

---

## §4. Dependency Graph Summary

> Full dependency graph in `./roadmap/_dependency-graph.md`. Quick view:

```
Phase-1 (no deps):
  ├─ Spec-001: project-structure
  └─ Spec-002: shared-foundations
      ↓
Phase-2 (depends on Phase-1):
  ├─ Spec-003: auth-account (uses Spec-002 design system)
  ├─ Spec-004: splash
  └─ Spec-005: onboarding (uses Spec-003 auth)
      ↓
Phase-3 (depends on Phase-2):
  ├─ Spec-006: browse-discovery (uses Spec-003, Spec-005)
  ├─ Spec-007: product-detail (uses Spec-006)
  └─ Spec-008: cart-checkout (uses Spec-007)
      ↓
... (etc)
```

**Constraints**: No circular deps. Infra specs first. Feature specs depend only on infra + earlier-phase specs.

---

## §5. Traceability Matrix Summary

> Per-screen → spec → file chain complete? Full chain in per-domain §D + §C.

| WF-XXX | Domain | Owning Spec | Files Implementing |
|--------|--------|-------------|---------------------|
| WF-001 | (system) | Spec-004 splash | `App/SplashView.swift`, `ViewModels/SplashViewModel.swift` |
| WF-004 | 02-browse | Spec-006 browse | `Features/Browse/Views/HomeView.swift`, `ViewModels/HomeViewModel.swift` |
| ... | ... | ... | ... |

**Verification**: every WF-XXX from `wireframes/` appears exactly once in this matrix.

---

## §6. GAP Analysis Summary

> FRs / UCs / screens with no implementation spec. Per-domain §G has risks + mitigation.

| Gap ID | Type | Description | Affected IDs | Recommended action |
|--------|------|-------------|--------------|---------------------|
| GAP-001 | Orphan FR | FR-XXX has no spec in any phase | FR-XXX, UC-XXX | Add to existing spec or new spec |
| GAP-002 | Orphan screen | WF-XXX has no spec | WF-XXX | Add to existing spec or new spec |
| GAP-003 | Dependency gap | Spec-XXX needs Spec-YYY but YYY is later phase | Spec-XXX → Spec-YYY | Reorder phases or split Spec-XXX |
| GAP-004 | Sub-spec violation | Per-domain file has >5 High FRs but no sub-spec folder | `roadmap/0N-[slug].md` | Apply sub-spec rule |

---

## §7. Next Spec Recommendation

> What to implement first given current state.

- **If empty repo**: Start with `Spec-001: project-structure` + `Spec-002: shared-foundations` (Phase-1)
- **If Phase-1 done**: `Spec-003: auth-account` (Phase-2 first)
- **If Phase-2 done**: First spec of Phase-3 from per-domain §E phase assignment

---

## §8. Reading Order

For a new reader (Tech Lead, developer, agent):

1. `./roadmap/_dependency-graph.md` — full app-wide dependency graph
2. `./roadmap/_phase-summary.md` — phase-by-phase entry/exit criteria + deliverables
3. `./roadmap/0N-[slug].md` — per-domain feature specs (read the one matching your work)
4. Cross-ref inputs from `wireframes/0N-[slug].md`, `functional-requirements/0N-[slug].md`, `ux-flows/0N-[slug].md`

For agents (downstream feature implementation):

1. Read `./Project_Implementation_Roadmap.md` §1 Project Meta + §3 Domain Map (lightweight)
2. Read `./roadmap/_dependency-graph.md` to find your spec's dependencies
3. Read `./roadmap/_phase-summary.md` for your phase's entry/exit criteria
4. Read **only** the `roadmap/0N-[slug].md` for your target spec

---

## §9. Quality Gates

Before marking this Roadmap set complete, verify:

- [ ] Master `Project_Implementation_Roadmap.md` is ≤200 lines
- [ ] `roadmap/_roadmap-skeleton.md`, `_dependency-graph.md`, `_phase-summary.md` all exist
- [ ] Every `roadmap/0N-*.md` has sections A→G populated
- [ ] **Slug 1:1 alignment** with `use-cases/`, `functional-requirements/`, `wireframes/`, `ux-flows/`
- [ ] Every FR has at least 1 file in some spec's `Covers`
- [ ] Every UC has at least 1 file in some spec's `Covers`
- [ ] Every WF has at least 1 View file in some spec
- [ ] Every spec lists its screens (WF-XXX) in per-domain §B
- [ ] Every WF-XXX maps to exactly one feature spec
- [ ] No circular deps in `_dependency-graph.md`
- [ ] Phase count follows contract scaling (Small 1-2, Medium 2-4, Large 4+)
- [ ] Max 3 specs per phase
- [ ] Sub-spec rule applied where triggered (>5 High FRs OR >15 total FRs OR >500 lines per domain)
- [ ] project-structure = directories and files only (no code)

---

## §10. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md`, `Project_Overview.md`, `use-cases/` (split), `functional-requirements/` (split), `wireframes/` (split), `ux-flows/` (split — must be approved first)
**Sister files**: `./roadmap/_roadmap-skeleton.md`, `./roadmap/_dependency-graph.md`, `./roadmap/_phase-summary.md`, `./roadmap/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. Per-domain feature specs in `roadmap/0N-[slug].md`; app-wide dependency graph in `_dependency-graph.md`; consolidated phase view in `_phase-summary.md`.

**Slug alignment rule**: `roadmap/0N-[slug].md` slug MUST match `use-cases/0N-[slug].md`, `functional-requirements/0N-[slug].md`, `wireframes/0N-[slug].md`, `ux-flows/0N-[slug].md` slug 1:1.