# Dependency Graph (App-Wide)

> **App-wide dependency graph** — phase → specs → spec-to-spec edges.
> Per-domain `roadmap/0N-[slug].md` files reference this for cross-domain dependencies.
> This file is the **single source of truth** for the dependency graph.

---

## Phase Structure

| Phase | Theme | Entry Criteria | Exit Criteria |
|-------|-------|----------------|----------------|
| Phase-1 | Infrastructure | Empty repo | Project builds + base configs work |
| Phase-2 | Auth & Onboarding | Phase-1 done | User can sign up / sign in |
| Phase-3 | Core features | Phase-2 done | Main feature flows work end-to-end |
| Phase-4 | Engagement & retention | Phase-3 done | Likes/saves/push notifications work |
| Phase-5 | Settings & system | Phase-4 done | Settings + edge handling complete |

---

## Spec Catalog

| Spec ID | Name | Domain | Phase | Sub-spec? | Depends on | Blocks | Status |
|---------|------|--------|-------|-----------|------------|--------|--------|
| Spec-001 | project-structure | (infra) | Phase-1 | No | — | All | Planned |
| Spec-002 | shared-foundations | (infra) | Phase-1 | No | Spec-001 | All features | Planned |
| Spec-003 | auth-account | 01-auth-account | Phase-2 | No (or sub-spec if >5 High FRs) | Spec-001, Spec-002 | Phase-3+ features requiring auth | Planned |
| Spec-004 | splash | (system) | Phase-2 | No | Spec-001, Spec-002 | — | Planned |
| Spec-005 | onboarding | 01-auth-account | Phase-2 | No | Spec-003, Spec-004 | Phase-3+ | Planned |
| Spec-006 | browse-discovery | 02-browse-discovery | Phase-3 | ... | Spec-003, Spec-005 | Spec-007, Spec-008 | Planned |
| Spec-007 | product-detail | 03-product-content | Phase-3 | ... | Spec-006 | Spec-008 | Planned |
| Spec-008 | cart-checkout | 04-cart-transaction | Phase-3 | ... | Spec-007 | — | Planned |
| Spec-009 | engagement | 05-engagement | Phase-4 | ... | Spec-006, Spec-007 | — | Planned |
| Spec-010 | content-creation | 06-content-creation | Phase-4 | ... | Spec-003, Spec-005 | — | Planned |
| Spec-011 | notifications | 07-notifications | Phase-4 | ... | Spec-003 | — | Planned |
| Spec-012 | settings | 08-settings | Phase-5 | ... | Spec-003 | — | Planned |
| Spec-013 | system-edge | 10-system-edge | Phase-5 | ... | Spec-001, Spec-002 | — | Planned |

---

## Dependency Graph (Visual)

```
        ┌─────────────────────┐
        │ Phase-1 (no deps)    │
        │                     │
        │  Spec-001            │
        │   project-structure  │
        │         │           │
        │         ▼           │
        │  Spec-002            │
        │   shared-foundations │
        └─────────┬───────────┘
                  │
        ┌─────────▼───────────┐
        │ Phase-2              │
        │                     │
        │  Spec-003 (auth) ────┼───────┐
        │  Spec-004 (splash)   │       │
        │  Spec-005 (onboard)  │       │
        └─────────┬───────────┘       │
                  │                   │
        ┌─────────▼───────────┐       │
        │ Phase-3              │       │
        │                     │       │
        │  Spec-006 (browse) ──┼───┐   │
        │  Spec-007 (product) │   │   │
        │  Spec-008 (cart)    │   │   │
        └─────────┬───────────┘   │   │
                  │               │   │
        ┌─────────▼───────────┐   │   │
        │ Phase-4              │   │   │
        │                     │   │   │
        │  Spec-009 (engage)  │   │   │
        │  Spec-010 (create)  │   │   │
        │  Spec-011 (notify)  │   │   │
        └─────────┬───────────┘   │   │
                  │               │   │
        ┌─────────▼───────────┐   │   │
        │ Phase-5              │   │   │
        │                     │   │   │
        │  Spec-012 (settings)│   │   │
        │  Spec-013 (system)  │   │   │
        └─────────────────────┘   │   │
                                  │   │
       (all Phase-3+ depend ───────┘   │
        transitively on Spec-003 auth) │
                                     │
```

**Rules enforced:**
- All edges point from later phase to earlier phase (no cycles)
- Infra specs (Phase-1) have no deps
- Feature specs depend only on infra + earlier-phase specs
- No spec depends on a later-phase spec

---

## Edge Details (Spec-to-Spec)

| Edge | Reason | Validation |
|------|--------|------------|
| Spec-002 → Spec-001 | Foundations need project-structure | Built before run |
| Spec-003 → Spec-002 | Auth uses design tokens + utilities | ✓ |
| Spec-005 → Spec-003 | Onboarding requires auth scaffolding | ✓ |
| Spec-006 → Spec-003 | Browse requires auth (some features gated) | ✓ |
| Spec-007 → Spec-006 | Product detail receives browse results | ✓ |
| Spec-008 → Spec-007 | Cart requires product context | ✓ |
| Spec-009 → Spec-006, Spec-007 | Engagement acts on browse + product | ✓ |
| Spec-011 → Spec-003 | Notifications require user identity | ✓ |
| Spec-012 → Spec-003 | Settings manage user account | ✓ |

---

## Cross-Domain Edges (this file aggregates per-domain §F)

| From domain | To domain | Spec edge | Reason |
|-------------|-----------|-----------|--------|
| 02-browse | 03-product | Spec-006 → Spec-007 | Browse → product navigation |
| 02-browse | 04-cart | Spec-006 → Spec-008 | "Add to cart" from browse |
| 03-product | 04-cart | Spec-007 → Spec-008 | "Add to cart" from product detail |
| 04-cart | 05-engagement | Spec-008 → Spec-009 | Engagement on cart items |
| 01-auth | 02-browse | Spec-003 → Spec-006 | Auth gate for browse |
| ... | ... | ... | ... |

Per-domain files maintain their local `§F Cross-Domain Dependencies`; this file aggregates them globally.

---

## Phase Constraints Verification

| Constraint | Pass Criteria | Verified |
|-----------|----------------|----------|
| Phase count by project size | Small 1-2, Medium 2-4, Large 4+ | ☐ |
| Max specs per phase | ≤3 | ☐ |
| Infra specs first | Spec-001, Spec-002 in Phase-1 | ☐ |
| No circular deps | All edges go from later to earlier | ☐ |
| All features depend on auth (if gated) | Phase-3+ depends on Spec-003 | ☐ |

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: `project-docs-roadmap` agent + Tech Lead review

---

## Quality Check

> Self-verify AFTER aggregating all per-domain `roadmap/0N-*.md` files. Unchecked item = incomplete. The user reviews and approves before next step.

### 🔴 MAJOR (must pass — blocks user review)

#### Phase Structure
- [ ] Every phase has Theme + Entry Criteria + Exit Criteria
- [ ] Phase count matches project size: Small 1-2 / Medium 2-4 / Large 4+
- [ ] Phases numbered Phase-1 → Phase-N (no gaps)
- [ ] Exit criteria are testable (checkboxes with specific conditions)

#### Spec Catalog
- [ ] Every Spec-XXX from per-domain §B has a row in Spec Catalog (NO missing specs)
- [ ] Sub-spec column reflects actual sub-spec structure (Yes / No / path)
- [ ] Depends on column lists valid Spec-XXX only (NO phantom refs)
- [ ] Blocks column lists specs that depend on this one
- [ ] Status column populated (Planned / In Progress / Completed / Deferred)

#### Dependency Graph (Visual)
- [ ] Visual graph rendered (ASCII art or Mermaid)
- [ ] ALL edges point from later phase to earlier phase (Spec-N → Spec-M where N > M)
- [ ] Infra specs (Spec-001, Spec-002) at the top with no deps
- [ ] NO edge points to a later-phase spec (FORBIDDEN)
- [ ] NO circular dependencies (verify with mental topological sort)

#### Edge Details
- [ ] Every edge in Spec Catalog "Depends on" has a row in Edge Details with Reason
- [ ] Validation column shows ✓ for all edges
- [ ] Reasons are concrete (not "related to")

#### Cross-Domain Edges
- [ ] Every cross-domain dependency declared in `roadmap/0N-*.md §F` has a row here
- [ ] No duplicate edges (same from→to listed once)
- [ ] Reasons explain why domain A depends on / blocks domain B

#### Phase Constraints Verification (table at bottom)
- [ ] Max 3 specs per phase (count per phase, move to next if exceeded)
- [ ] Infra specs in Phase-1 only
- [ ] Phase count by size matches scaling
- [ ] No orphan specs (every spec appears in some phase)
- [ ] No circular deps (verify with topological sort)
- [ ] Auth gate: if any feature requires auth, it depends on Spec-003 (or auth spec)

### 🟡 MINOR (should pass — warn if fail)

- [ ] Edge reasons are concrete (not vague "uses" or "needs")
- [ ] Cross-domain edges have ≥ 1 spec edge cited

### Cross-Document (consistency)
- [ ] Spec catalog entries match `roadmap/0N-*.md §B` exactly
- [ ] `_phase-summary.md` Deliverables table matches this file's Spec Catalog
- [ ] Every Spec-XXX in per-domain §B appears in this file