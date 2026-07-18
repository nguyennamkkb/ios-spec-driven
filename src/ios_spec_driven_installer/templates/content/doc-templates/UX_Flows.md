# [Project Name] — UX Flows

> **Master Index** — read first.
> Per-domain flows live in `./ux-flows/`.
> Multi-domain journeys (login → home → checkout): `./ux-flows/_cross-cutting-flows.md`.
> App-wide patterns (error/loading/offline/a11y): `./ux-flows/_app-wide-patterns.md`.

This is the **master index** for the UX Flows document set. It contains project meta, conventions, Mermaid color codes, high-level journey summary, domain map, and quality gates. All detailed per-domain flows live in `./ux-flows/0N-[slug].md`.

---

## §0. Document Conventions

| Element | Convention |
|---------|-----------|
| Flow reference | `Flow-XXX` (sequential per project) |
| Per-domain file | `ux-flows/0N-[slug].md` |
| Screen reference | `WF-XXX` (from `wireframes/0N-[slug].md` §B) |
| UC reference | `UC-XXX` (from `use-cases/0N-[slug].md` §B) |
| Diagram syntax | Mermaid `flowchart TD` |

### Mermaid Color Codes

| Color | Hex | Use |
|-------|-----|-----|
| **Green** | `#90EE90` | Success / happy path |
| **Red** | `#FFB6C1` | Error / failure states |
| **Blue** | `#87CEEB` | Normal navigation |
| **Yellow** | `#FFE4B5` | Warning / confirmation |

Example:
```mermaid
flowchart TD
    WF-001[Splash] -->|normal| WF-002[Onboarding]
    WF-002 -->|success| WF-004[Home]
    WF-004 -->|error| WF-004-ERR[Error State]
    style WF-004 fill:#90EE90
    style WF-004-ERR fill:#FFB6C1
```

**Reaction citation**: user-facing reactions in flow steps cite `use-cases/_actions-catalog.md §X.Y` (e.g., `[Alert §1.1]`).

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | [from PRD] |
| Total Flows (auto-count) | [count across all per-domain files + cross-cutting] |
| Total High-Level Journeys (cross-cutting) | [count in `_cross-cutting-flows.md`] |
| Total Per-Domain Flows | [count across `ux-flows/0N-*.md §B`] |
| Flow Distribution by Type | [navigate, error, loading, offline, a11y] |
| Last Updated | [date] |
| Status | Draft / In Review / Approved |

---

## §2. High-Level Journeys Summary

> Compact view of multi-domain journeys from `_cross-cutting-flows.md`. Per-domain detail in `ux-flows/0N-*.md`.

| Journey | Spans Domains | Touches | Priority |
|---------|----------------|---------|----------|
| New User Onboarding | 01-auth → system | WF-002 → WF-001 → WF-004 | High |
| Authenticated Browse | 02-browse | WF-004 → WF-006 → WF-005 | High |
| Purchase Flow | 02-browse → 03-product → 04-cart → 04-cart | WF-005 → WF-008 → WF-009 | High |
| Settings Update | 08-settings | WF-014 → WF-015 → WF-004 | Medium |
| Error Recovery (any) | any | (error variants) | High |

Full multi-domain journey diagrams in `./ux-flows/_cross-cutting-flows.md`.

---

## §3. Domain Map

> One flows domain per PRD feature group. **Slug 1:1 with `wireframes/`, `use-cases/`, `functional-requirements/`** so all 4 doc sets align.

| # | File | Domain | Screens (WF-XXX) | Touches Cross-Domain | Owner |
|---|------|--------|-------------------|------------------------|-------|
| 01 | `ux-flows/01-[slug].md` | [name] | N | [yes/no + which] | [Designer] |
| 02 | `ux-flows/02-[slug].md` | [name] | N | [yes/no] | [Designer] |
| ... | ... | ... | ... | ... | ... |

---

## §4. App-Wide Pattern Index

> Full pattern specs in `./ux-flows/_app-wide-patterns.md`. Quick index:

| Pattern | Section | When applied |
|---------|---------|--------------|
| Error handling (alert + retry) | `_app-wide-patterns.md §1` | Any screen with API calls |
| Loading states (skeleton + spinner) | `_app-wide-patterns.md §2` | Any screen with data fetch |
| Offline detection + queue | `_app-wide-patterns.md §3` | Apps with offline support |
| Empty states | `_app-wide-patterns.md §4` | Any screen with empty data |
| Pull-to-refresh | `_app-wide-patterns.md §5` | Any scrollable list screen |
| VoiceOver navigation | `_app-wide-patterns.md §6` | All screens |
| Dynamic Type | `_app-wide-patterns.md §7` | All screens |
| Reduce Motion | `_app-wide-patterns.md §8` | All animations |

---

## §5. Reading Order

For a new reader (Designer, PM, Agent):

1. `./ux-flows/_app-wide-patterns.md` — error/loading/offline/a11y patterns (read once)
2. `./ux-flows/_cross-cutting-flows.md` — multi-domain journeys (high-level)
3. `./ux-flows/0N-[slug].md` — per-domain flows (read the one matching your feature)
4. Cross-ref inputs from `wireframes/0N-[slug].md §B` (screens) and `use-cases/0N-[slug].md §C, §D, §E` (flows + sub-flows)

For agents (downstream `project-docs-roadmap`):

1. Read `./UX_Flows.md` §1 Project Meta + §3 Domain Map (lightweight)
2. Read `./ux-flows/_app-wide-patterns.md` once (cache)
3. Read `./ux-flows/_cross-cutting-flows.md` once
4. Read **only** the `ux-flows/0N-[slug].md` for the target feature

**DO NOT** load every per-domain file. **DO NOT** read this master file beyond §1-§5 when working on a specific flow.

---

## §6. Quality Gates

Before marking this UX Flows set complete, verify:

- [ ] Master `UX_Flows.md` is ≤200 lines
- [ ] `ux-flows/_ux-flows-skeleton.md`, `_cross-cutting-flows.md`, `_app-wide-patterns.md` all exist
- [ ] Every `ux-flows/0N-*.md` has sections A→G populated
- [ ] **Slug 1:1 alignment** with `wireframes/`, `use-cases/`, `functional-requirements/`
- [ ] Every WF-XXX from `wireframes/` appears in ≥1 flow in `ux-flows/0N-*.md §B`
- [ ] Every multi-domain journey lives in `_cross-cutting-flows.md`, NOT duplicated in per-domain files
- [ ] Per-domain `§D` (Cross-Domain Flows IN) and `§E` (Cross-Domain Flows OUT) cross-reference `_cross-cutting-flows.md`
- [ ] App-wide patterns applied where applicable (cite `_app-wide-patterns.md §X.Y` in per-domain §B/§F/§G)
- [ ] Every critical user goal has success path AND recovery path
- [ ] Mermaid diagrams consistent color coding (green/red/blue/yellow)
- [ ] Sub-spec rule applied where triggered (>5 High flows OR >15 total flows OR >500 lines)

---

## §7. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Dependencies**: `PRD.md`, `Project_Overview.md`, `use-cases/` (split), `functional-requirements/` (split), `wireframes/` (split — must be approved first)
**Sister files**: `./ux-flows/_ux-flows-skeleton.md`, `./ux-flows/_cross-cutting-flows.md`, `./ux-flows/_app-wide-patterns.md`, `./ux-flows/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. Per-domain flows in `ux-flows/0N-*.md` are owned by their domain; multi-domain journeys in `_cross-cutting-flows.md`; app-wide patterns in `_app-wide-patterns.md`.

**Slug alignment rule**: `ux-flows/0N-[slug].md` slug MUST match `wireframes/0N-[slug].md`, `use-cases/0N-[slug].md`, `functional-requirements/0N-[slug].md` slug 1:1.