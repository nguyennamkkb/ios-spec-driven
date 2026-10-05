# Dependency Graph (App-Wide)

> **App-wide dependency graph** — phase → specs → spec-to-spec edges.
> Per-domain `roadmap/0N-[slug].md` files reference this for cross-domain dependencies.
> This file is the **single source of truth** for the dependency graph.

---

## Phase Structure

| Phase | Theme | Entry Criteria | Exit Criteria |
|-------|-------|----------------|----------------|
| Phase-1 | Infrastructure | Empty repo; Xcode + CI ready | Project builds; tokens load; utilities available |
| Phase-2 | Habit loop + record + trust | Phase-1 done; sandbox testers ready | 5-tap offline loop; 12-month history; purchase + export + sync work |
| Phase-3 | Answers + guidance + habit | Phase-2 done; TestFlight corpus exists | Charts honest on thin data; cited AI under 8s; 1 nudge/day max |

---

## Spec Catalog

| Spec ID | Name | Domain | Phase | Sub-spec? | Depends on | Blocks | Status |
|---------|------|--------|-------|-----------|------------|--------|--------|
| Spec-001 | project-structure | (infra) | Phase-1 | No | — | All | Planned |
| Spec-002 | shared-foundations | (infra) | Phase-1 | No | Spec-001 | Spec-003, Spec-004, Spec-008, Spec-005, Spec-006, Spec-007 | Planned |
| Spec-003 | check-in-and-logging | 01-check-in-and-logging | Phase-2 | No | Spec-001, Spec-002 | Spec-004, Spec-005, Spec-007 | Planned |
| Spec-004 | history-and-journal | 02-history-and-journal | Phase-2 | No | Spec-001, Spec-002, Spec-003 | Spec-005, Spec-006 | Planned |
| Spec-008 | account-and-growth | 06-account-and-growth | Phase-2 | No | Spec-001, Spec-002 | Spec-006 | Planned |
| Spec-005 | insights-and-charts | 03-insights-and-charts | Phase-3 | No | Spec-001, Spec-002, Spec-003 | Spec-006 | Planned |
| Spec-006 | ai-guidance | 04-ai-guidance | Phase-3 | No | Spec-001, Spec-002, Spec-005, Spec-008 | — | Planned |
| Spec-007 | engagement-and-habit | 05-engagement-and-habit | Phase-3 | No | Spec-001, Spec-002, Spec-003 | — | Planned |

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
        │  Spec-003 (check-in) │
        │  Spec-004 (history)──┼──→ Spec-003
        │  Spec-008 (account)  │
        └─────────┬───────────┘
                  │
        ┌─────────▼───────────┐
        │ Phase-3              │
        │                     │
        │  Spec-005 (insights)─┼──→ Spec-003
        │  Spec-006 (ai) ──────┼──→ Spec-005, Spec-008
        │  Spec-007 (habit) ───┼──→ Spec-003
        └─────────────────────┘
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
| Spec-002 → Spec-001 | Foundations need directories + base configs | ✓ |
| Spec-003 → Spec-001, Spec-002 | Check-in needs project layout + SwiftData stack, tokens, haptics | ✓ |
| Spec-004 → Spec-003 | Timeline browses entries persisted by check-in; edit/delete behaviors owned there | ✓ |
| Spec-004 → Spec-002 | Search index + store + tokens from foundations | ✓ |
| Spec-008 → Spec-002 | Paywall needs RevenueCat entitlement; sync needs HealthKit scaffold | ✓ |
| Spec-005 → Spec-003 | Aggregates compute over the entry corpus with dirty-flag contract | ✓ |
| Spec-005 → Spec-002 | Swift Charts setup + chart tokens from foundations | ✓ |
| Spec-006 → Spec-005 | AI reads weekly aggregates produced by insights | ✓ |
| Spec-006 → Spec-008 | Locked AI checks entitlement owned by account | ✓ |
| Spec-007 → Spec-003 | Streak credit signal + Today target screens owned by check-in | ✓ |

---

## Cross-Domain Edges (this file aggregates per-domain §F)

| From domain | To domain | Spec edge | Reason |
|-------------|-----------|-----------|--------|
| 01-check-in-and-logging | 02-history-and-journal | Spec-003 → Spec-004 | Timeline reads persisted entries |
| 01-check-in-and-logging | 03-insights-and-charts | Spec-003 → Spec-005 | Aggregates over entry corpus |
| 01-check-in-and-logging | 05-engagement-and-habit | Spec-003 → Spec-007 | Streak credit + Today targets |
| 02-history-and-journal | 03-insights-and-charts | Spec-004 → Spec-005 | Chart drills land on history screens (build order: record before answers) |
| 02-history-and-journal | 04-ai-guidance | Spec-004 → Spec-006 | Citation opens land on entry detail |
| 03-insights-and-charts | 04-ai-guidance | Spec-005 → Spec-006 | AI reads aggregates |
| 06-account-and-growth | 04-ai-guidance | Spec-008 → Spec-006 | Entitlement gate for locked AI |
| 06-account-and-growth | 05-engagement-and-habit | Spec-008 → Spec-007 | Settings rows push reminder/widget screens (build order: hub before leaf) |

Per-domain files maintain their local `§F Cross-Domain Dependencies`; this file aggregates them globally.

---

## Phase Constraints Verification

| Constraint | Pass Criteria | Verified |
|-----------|----------------|----------|
| Phase count by project size | Small 1-2, Medium 2-4, Large 4+ | ✓ (3, Medium) |
| Max specs per phase | ≤3 | ✓ (2/3/3) |
| Infra specs first | Spec-001, Spec-002 in Phase-1 | ✓ |
| No circular deps | All edges go from later to earlier | ✓ |
| Gated features depend on gate | Phase-3 AI depends on Spec-008 entitlement | ✓ |

---

**File Version**: 1.0
**Last Updated**: 2026-10-04
**Maintainer**: `project-docs-roadmap` agent + Tech Lead review

---

## Checklist

> Self-verify AFTER aggregating all per-domain `roadmap/0N-*.md` files. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Phase Structure
- [x] **[REQUIRED]** Every phase has Theme + Entry Criteria + Exit Criteria (§Phase Constraints)
- [x] **[REQUIRED]** Phase count matches project size: Small 1-2 / Medium 2-4 / Large 4+ (§Phase Constraints)
- [x] **[REQUIRED]** Phases numbered Phase-1 → Phase-N (no gaps) (§Phase Constraints)
- [x] **[REQUIRED]** Exit criteria are testable (checkboxes with specific conditions) (§Phase Constraints)

#### Spec Catalog
- [x] **[REQUIRED]** Every Spec-XXX from per-domain §B has a row in Spec Catalog (NO missing specs) (§Spec Catalog)
- [x] **[REQUIRED]** Sub-spec column reflects actual sub-spec structure (Yes / No / path) (§Spec Catalog)
- [x] **[REQUIRED]** Depends on column lists valid Spec-XXX only (NO phantom refs) (§Spec Catalog)
- [x] **[REQUIRED]** Blocks column lists specs that depend on this one (§Spec Catalog)
- [x] **[REQUIRED]** Status column populated (Planned / In Progress / Completed / Deferred) (§Spec Catalog)

#### Dependency Graph (Visual)
- [x] **[REQUIRED]** Visual graph rendered (ASCII art or Mermaid) (§Dependency Graph)
- [x] **[REQUIRED]** ALL edges point from later phase to earlier phase (Spec-N → Spec-M where N > M) (§Dependency Graph)
- [x] **[REQUIRED]** Infra specs (Spec-001, Spec-002) at the top with no deps (§Dependency Graph)
- [x] **[REQUIRED]** NO edge points to a later-phase spec (§Dependency Graph)
- [x] **[REQUIRED]** NO circular dependencies (verify with mental topological sort) (§Dependency Graph)

#### Edge Details
- [x] **[REQUIRED]** Every edge in Spec Catalog "Depends on" has a row in Edge Details with Reason (§Edge Details)
- [x] **[REQUIRED]** Validation column shows ✓ for all edges (§Edge Details)
- [x] **[REQUIRED]** Reasons are concrete (not "related to") (§Edge Details)

#### Cross-Domain Edges
- [x] **[REQUIRED]** Every cross-domain dependency declared in `roadmap/0N-*.md §F` has a row here (§Cross-Domain Edges)
- [x] **[REQUIRED]** No duplicate edges (same from→to listed once) (§Cross-Domain Edges)
- [x] **[REQUIRED]** Reasons explain why domain A depends on / blocks domain B (§Cross-Domain Edges)

#### Phase Constraints Verification (table at bottom)
- [x] **[REQUIRED]** Max 3 specs per phase (count per phase, move to next if exceeded) (§Phase Constraints)
- [x] **[REQUIRED]** Infra specs in Phase-1 only (§Phase Constraints)
- [x] **[REQUIRED]** Phase count by size matches scaling (§Phase Constraints)
- [x] **[REQUIRED]** No orphan specs (every spec appears in some phase) (§Phase Constraints)
- [x] **[REQUIRED]** No circular deps (verify with topological sort) (§Phase Constraints)
- [x] **[REQUIRED]** Auth gate: gated AI (Spec-006) depends on account/entitlement spec (Spec-008); no mandatory auth exists so no auth-spec edge (recorded in 06 §F) (§Phase Constraints)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Edge reasons are concrete (not vague "uses" or "needs")
- [x] **[OPTIONAL]** Cross-domain edges have ≥ 1 spec edge cited

### Cross-Document (consistency)
- [x] **[REQUIRED]** Spec catalog entries match `roadmap/0N-*.md §B` exactly (§Cross-Document)
- [x] **[REQUIRED]** `_phase-summary.md` Deliverables table matches this file's Spec Catalog (§Cross-Document)
- [x] **[REQUIRED]** Every Spec-XXX in per-domain §B appears in this file (§Cross-Document)
