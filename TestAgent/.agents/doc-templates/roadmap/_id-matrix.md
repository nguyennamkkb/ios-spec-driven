# ID Linkage Matrix (App-Wide)

> **App-wide ID linkage matrix** — every node and every typed edge in one place.
> Per-domain `roadmap/0N-[slug].md` files reference this for traceability.
> This file is the **single source of truth** for ID linkage.

---

## §1 Node inventory

| ID | Type | Name | Home | Status |
|----|------|------|------|--------|
| Spec-001 | Spec | project-structure | roadmap/0N-[slug].md §B | Planned |
| Spec-002 | Spec | shared-foundations | roadmap/0N-[slug].md §B | Planned |
|  |  |  |  |  |

> The first two rows above are examples — replace them with this project's nodes.

---

## §2 Edge table

| From | Rel | To | Evidence |
|------|-----|----|----------|
| Spec-002 | depends-on | Spec-001 | _dependency-graph.md §Edge Details |
| Spec-001 | lands-in | Phase-1 | roadmap/0N-[slug].md §E |
|  |  |  |  |

> The first two rows above are examples — replace them with this project's edges. `blocks` is derived, never stored.

---

## §3 Coverage snapshot

| Edge class | Covered | Total | % |
|------------|---------|-------|---|
| UC → FR (`derives`) | 0 | 0 | — |
| UC → EI (`inspires`) | 0 | 0 | — |
| WF → UC (`traces`) | 0 | 0 | — |
| Spec → FR/UC/WF (`covers`) | 0 | 0 | — |
| Flow → WF (`visits`) | 0 | 0 | — |
| Spec → Spec (`depends-on`) | 0 | 0 | — |

---

## §Vocabulary

Closed relationship set (see `project-docs-contract` skill §ID Linkage Matrix):

`groups`, `derives`, `inspires`, `serves`, `realizes`, `traces`, `covers`, `visits`, `depends-on`, `lands-in`, `constrained-by`.

Banned (validator rejects): `WF → FR` direct; PRD mints `WF-XXX`; any stage but Stage 3 mints `EI-`/`VD-XXX`. `blocks` is derived from `depends-on`, never stored.

---

**File Version**: 1.0
**Last Updated**: 2026
**Maintainer**: `project-docs-roadmap` agent + Tech Lead review
