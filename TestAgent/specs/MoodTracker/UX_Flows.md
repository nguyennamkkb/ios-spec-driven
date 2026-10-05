# MoodTracker — UX Flows

> **Master Index** — read first.
> Per-domain flows live in `./ux-flows/`.
> Multi-domain journeys: `./ux-flows/_cross-cutting-flows.md`.
> App-wide patterns: `./ux-flows/_app-wide-patterns.md`.

This is the **master index** for the UX Flows document set. It contains project meta, conventions, Mermaid color codes, high-level journey summary, domain map, and self-verification checks. All detailed per-domain flows live in `./ux-flows/0N-[slug].md`.

---

## §0. Document Conventions

| Element | Convention |
|---------|-----------|
| Flow reference | `Flow-XXX` (sequential per project, Flow-001 → Flow-035) |
| Journey reference | `Journey-XXX` (in `_cross-cutting-flows.md`) |
| Per-domain file | `ux-flows/0N-[slug].md` |
| Screen reference | `WF-XXX` (from `wireframes/0N-[slug].md` §G) |
| FS reference | `FS-XXX` §6 states + §7 error mapping (flow error cover cites these) |
| UC reference | `UC-XXX` (from `PRD.md §5`) |
| FR reference | `FR-XXX` (from `functional-requirements/0N-[slug].md` §B) |
| Diagram syntax | Mermaid `flowchart TD` |

### Mermaid Color Codes

| Color | Hex | Use |
|-------|-----|-----|
| **Green** | `#90EE90` | Success / happy path |
| **Red** | `#FFB6C1` | Error / failure states |
| **Blue** | `#87CEEB` | Normal navigation |
| **Yellow** | `#FFE4B5` | Warning / confirmation |
| **Purple** | `#DDA0DD` | Cross-domain handoff |
| **Gray** | `#D3D3D3` | Disabled / inactive |

**Reaction citation**: user-facing reactions in flow steps cite `use-cases/_actions-catalog.md §X.Y` (e.g., `[Alert §1.1]`).

---

## §1. Project Meta

| Field | Value |
|-------|-------|
| Project Name | MoodTracker |
| Total Flows (auto-count) | 35 flows + 5 journeys = 40 |
| Total High-Level Journeys (cross-cutting) | 5 (Journey-001 → Journey-005) |
| Total Per-Domain Flows | 35 across `ux-flows/0N-*.md` §B |
| Flow Distribution by Type | navigate 25, error 18, loading 12, offline 9, permission 4 |
| Last Updated | 2026-10-04 |
| Status | Approved |

---

## §2. High-Level Journeys Summary

> Compact view of multi-domain journeys from `_cross-cutting-flows.md`. Per-domain detail in `ux-flows/0N-*.md`.

| Journey | Spans Domains | Touches | Priority |
|---------|---------------|---------|----------|
| Journey-001 First Launch to First Check-In | 06 → 01 | WF-001 → WF-002 | High |
| Journey-002 Daily Log, Review, Streak Loop | 01 → 02 → 05 | WF-002 → WF-006 (+ WF-009, WF-021) | High |
| Journey-003 Curiosity to Cited Answer to Action | 03 → 04 → 02 → 01 | WF-011 → WF-016 → WF-017 → WF-019 | High |
| Journey-004 Locked Feature to Paid Unlock | any → 06 → origin | WF-0XX → WF-023 → WF-0XX | High |
| Journey-005 Nudge and Deep Link to Check-In | system → 01 → 05 | notification/widget → WF-002 | High |

Full multi-domain journey diagrams in `./ux-flows/_cross-cutting-flows.md`.

---

## §3. Domain Map

> One flows domain per PRD feature group. **Slug 1:1 with `wireframes/`, `functional-requirements/`** so all 3 doc sets align.

| # | File | Domain | Screens (WF-XXX) | Touches Cross-Domain | Owner |
|---|------|--------|-------------------|------------------------|-------|
| 01 | `ux-flows/01-check-in-and-logging.md` | Check-In and Logging | 5 (Flow-001 → Flow-005) | yes (02, 03, 05, 06, system) | Designer |
| 02 | `ux-flows/02-history-and-journal.md` | History and Journal | 4 (Flow-006 → Flow-011) | yes (01, 03, 04) | Designer |
| 03 | `ux-flows/03-insights-and-charts.md` | Insights and Charts | 5 (Flow-012 → Flow-016) | yes (01, 02, 04, 06) | Designer |
| 04 | `ux-flows/04-ai-guidance.md` | AI Guidance | 4 (Flow-017 → Flow-023) | yes (01, 02, 03, 06) | Designer |
| 05 | `ux-flows/05-engagement-and-habit.md` | Engagement and Habit | 3 (Flow-024 → Flow-028) | yes (01, 06, system) | Designer |
| 06 | `ux-flows/06-account-and-growth.md` | Account and Growth | 4 (Flow-029 → Flow-035) | yes (01, 03, 05, system) | Designer |

---

## §4. App-Wide Pattern Index

> Full pattern specs in `./ux-flows/_app-wide-patterns.md`. Quick index:

| Pattern | Section | When applied |
|---------|---------|--------------|
| Error handling (alert + retry) | `_app-wide-patterns.md §1` | Network, validation, permission, destructive paths |
| Loading states (skeleton + spinner) | `_app-wide-patterns.md §2` | Cold mounts, recomputes, generation, export |
| Offline detection + queue | `_app-wide-patterns.md §3` | Chat sends, sync events, cached reads |
| Empty states | `_app-wide-patterns.md §4` | First-run, guards, no-match, shortfall |
| Pull-to-refresh | `_app-wide-patterns.md §5` | Scrollable timeline (selective use) |
| VoiceOver navigation | `_app-wide-patterns.md §6` | All screens |
| Dynamic Type | `_app-wide-patterns.md §7` | All screens |
| Reduce Motion | `_app-wide-patterns.md §8` | Sheet/stream/scrub motion |
| Onboarding flow | `_app-wide-patterns.md §9` | Flow-029 (project WF IDs, no sample residue) |
| IAP / paywall flow | `_app-wide-patterns.md §10` | Flow-030 + Journey-004 |
| Search flow | `_app-wide-patterns.md §11` | Flow-009 |
| Settings flow | `_app-wide-patterns.md §12` | Flow-031 |

---

## §5. Reading Order

New reader: `_app-wide-patterns.md` (once) → `_cross-cutting-flows.md` (journeys) → matching `0N-[slug].md` → cross-ref `wireframes/0N-[slug].md §G` + `PRD.md §5`.
Roadmap agent: this file §1 + §3 → `_app-wide-patterns.md` (cache) → `_cross-cutting-flows.md` → **only** the target `0N-[slug].md`.
**DO NOT** load every per-domain file. **DO NOT** read this master file beyond §1-§5 when working on a specific flow.

---

## §6. Checklist

> Self-verify AFTER writing each per-domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Master Index Structural
- [x] **[REQUIRED]** Master file ≤ 200 lines (this file) (§6)
- [x] **[REQUIRED]** §0 Document Conventions: Flow reference format `Flow-XXX`, Per-domain file pattern, Screen/UC reference, Diagram syntax (Mermaid `flowchart TD`) (§6)
- [x] **[REQUIRED]** §0 Mermaid Color Codes table present with 6 canonical hex codes (§6):
  - Green `#90EE90` = success/happy path
  - Red `#FFB6C1` = error/failure
  - Blue `#87CEEB` = normal navigation
  - Yellow `#FFE4B5` = warning/confirmation
  - Purple `#DDA0DD` = cross-domain handoff
  - Gray `#D3D3D3` = disabled/inactive
- [x] **[REQUIRED]** §1 Project Meta filled: Total Flows, Total High-Level Journeys, Total Per-Domain Flows, Flow Distribution by Type (§6)
- [x] **[REQUIRED]** §3 Domain Map: one row per `ux-flows/0N-*.md` file paired with upstream 3 doc sets (§6)
- [x] **[REQUIRED]** §7 Document Version set (§6)

#### Coverage Rules (the most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/` appears in ≥ 1 flow in some `ux-flows/0N-*.md §B` (NO orphan screens) (§6)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (no dead ends) (§6)
- [x] **[REQUIRED]** Slug 1:1 alignment with `wireframes/`, `functional-requirements/` (§6)

#### Per-Domain File Structural (each `ux-flows/0N-*.md`)
- [x] **[REQUIRED]** All 7 sections A→G populated (no empty sections) (§6)
- [x] **[REQUIRED]** §A Domain Overview: A.1 What, A.2 Screen inventory table, A.3 Flow types, A.4 Entry/Exit (§6)
- [x] **[REQUIRED]** §B Screen Navigation Flows: per-screen Mermaid diagrams with success (green) + alternative (red) paths (§6)
- [x] **[REQUIRED]** §C UX Enhancement Flows: per-screen enhancements cite `_app-wide-patterns.md §X.Y` (don't reproduce full patterns) (§6)
- [x] **[REQUIRED]** §D Cross-Domain Flows IN: list of journeys arriving at this domain, reference Journey IDs from `_cross-cutting-flows.md` (§6)
- [x] **[REQUIRED]** §E Cross-Domain Flows OUT: list of journeys leaving this domain, reference Journey IDs (§6)
- [x] **[REQUIRED]** §F Domain-Specific Error Paths: per-screen error states with reaction citations (§6)
- [x] **[REQUIRED]** §G Domain-Specific Recovery Paths: per-screen recovery with reaction citations (§6)

#### Per-Flow Minimum Content
- [x] **[REQUIRED]** Mermaid diagram with `flowchart TD` or `flowchart LR` header (§6)
- [x] **[REQUIRED]** Success path (green `#90EE90`) defined (§6)
- [x] **[REQUIRED]** Error path (red `#FFB6C1`) defined for screens with API calls (§6)
- [x] **[REQUIRED]** Reaction citations: `[Alert §1.1]` etc. from `use-cases/_actions-catalog.md` (§6)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§6)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — parse mentally) (§6)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (no arbitrary colors like `#FF0000`) (§6)
- [x] **[REQUIRED]** Recovery path present for critical flows (§6)

#### Multi-Domain Dedup (critical)
- [x] **[REQUIRED]** NO multi-domain journeys in any per-domain file §B (§6)
- [x] **[REQUIRED]** Every multi-domain journey lives ONLY in `_cross-cutting-flows.md` (§6)
- [x] **[REQUIRED]** Per-domain §D / §E reference Journey IDs by `§Journey-XXX` format only (§6)
- [x] **[REQUIRED]** Cross-cutting file generated based on actual flows discovered, not copied from template (§6)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential project-wide (Flow-001 → Flow-035, no gaps); Journey-XXX sequential (§6)
- [x] **[REQUIRED]** Journey-XXX sequential in `_cross-cutting-flows.md` (§6)
- [x] **[REQUIRED]** No orphan flows (every flow references real WF-XXX from wireframes/) (§6)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** App-wide patterns applied where applicable (cite `_app-wide-patterns.md §X.Y` in §B/§F/§G)
- [x] **[OPTIONAL]** High-Level Journeys count matches project size: Small 2-3 / Medium 3-5 / Large 5+ (5 present)
- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High flows OR >15 total flows OR >500 lines (no domain triggered)
- [x] **[OPTIONAL]** Domain-Specific Error Paths cite `_app-wide-patterns.md §1.X`
- [x] **[OPTIONAL]** Domain-Specific Recovery Paths cite `_app-wide-patterns.md §1.X` + recovery pattern

### Cross-Document (downstream consumers)
- [x] **[REQUIRED]** Roadmap (Step 8) will mirror `0N-[slug].md` file names (slug 1:1 with this set) (§6)
- [x] **[REQUIRED]** Roadmap will use Flow-XXX references in spec `Covers` field (§6)
- [x] **[REQUIRED]** Every WF-XXX owned by exactly 1 feature spec in Roadmap (§6)

---

## §7. Document Version

**Version**: 2.0 (split-by-domain from the start)
**Last Updated**: 2026-10-04
**Status**: Approved
**Dependencies**: `PRD.md`, `PRD.md §5` (must be approved first), `functional-requirements/` (split), `wireframes/` (split — must be approved first)
**Sister files**: `./ux-flows/_ux-flows-skeleton.md`, `./ux-flows/_cross-cutting-flows.md`, `./ux-flows/_app-wide-patterns.md`, `./ux-flows/0N-*.md`

**Design rule**: this document set is created **directly in split format from the start** of any new project. Per-domain flows in `ux-flows/0N-*.md` are owned by their domain; multi-domain journeys in `_cross-cutting-flows.md`; app-wide patterns in `_app-wide-patterns.md`.

**Slug alignment rule**: `ux-flows/0N-[slug].md` slug MUST match `wireframes/0N-[slug].md`, `functional-requirements/0N-[slug].md` slug 1:1.
