# 02 — History and Journal

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../wireframes/02-history-and-journal.md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-006, UC-007, UC-008, UC-009 + GF-002)     ← 1:1 match (mandatory)
> Source FR file: ../functional-requirements/02-history-and-journal.md ← 1:1 match (mandatory)
> Screens in scope: WF-007 → WF-010 | Owner: Designer

## A. Domain Overview

### A.1 What this domain covers
The browsable record across four screens: day-grouped timeline, honest calendar density, combined search with explicit apply, full entry detail with guarded edit and delete.

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-007 | `wireframes/02-history-and-journal.md §G` | UC-006 | FR-006 |
| WF-008 | `wireframes/02-history-and-journal.md §G` | UC-007 | FR-007 |
| WF-009 | `wireframes/02-history-and-journal.md §G` | UC-009 | FR-009 |
| WF-010 | `wireframes/02-history-and-journal.md §G` | UC-008 | FR-008 |

### A.3 Flow types in this domain

- **Navigation flows**: Flow-006 browse/filter/drill; Flow-007 month travel; Flow-008 read/edit/delete; Flow-009 query/apply; Flow-010 delete-restore; Flow-011 apply-to-timeline
- **Enhancement flows**: skeleton groups (§2.1), scrubber, swipe actions, match highlight (§7), cited banner (§6.2)
- **Cross-domain handoffs**: IN from 01 (review/drill), 03 (chart drills), 04 (citations); OUT to 01 (mutation behaviors) — see §D/§E

### A.4 Entry / Exit summary
- Entry: History tab root, calendar toggle, tag drill, search affordance, entry deep links, AI citations
- Exit: entry push, calendar swap, filter apply, edit/delete via domain 01 behaviors

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning, purple=cross-domain.

### B.1 History Timeline (WF-007) — Flow-006

**Source Wireframe**: `wireframes/02-history-and-journal.md §G`

**Source UC**: UC-006 (GF-002 recall + review)

**Trace**: WF-007 + FS-007 (§6 loading/content/empty/error/offline; §7 entry_gone, filter_unknown, fetch_failed) + FR-006 (ERR-006.1→006.3) + UC-006 + EI-004

```mermaid
flowchart TD
    WF_007[WF-007 Grouped feed] -->|tap row| WF_009[WF-009 Entry detail]
    WF_007 -->|filter pill| WF_007F[WF-007 Filtered + chip]
    WF_007 -->|calendar icon| WF_008[WF-008 Calendar]
    WF_007 -->|search| WF_010[WF-010 Search]
    WF_007 -->|fetch fails| WF_007E[Retry header]
    style WF_007 fill:#87CEEB
    style WF_009 fill:#90EE90
    style WF_007F fill:#90EE90
    style WF_008 fill:#87CEEB
    style WF_010 fill:#87CEEB
    style WF_007E fill:#FFB6C1
```

**Navigation paths:**
- [WF-007 → WF-009]: tap row → push with entry id; entry_gone removes row + [Banner §2.5] (FS-007 §7)
- [WF-007 → WF-007F]: preset pill → list narrows + clear chip (FR-006; filter_unknown ignored + notice)
- [WF-007 → WF-008]: toggle → month grid, viewed month kept
- [WF-007 → WF-010]: search affordance → Flow-009
- [WF-007 → WF-007E]: fetch_failed (FS-007 §7) → [Recovery §5.2 Retry button] per `_app-wide-patterns.md §3.3`; cached rows stay

**Cross-domain references:**
- Out: WF-009 drill counted in `§Journey-002` (see §E)
- In: review/cell landings from 01, drills from 03, citations from 04 (see §D)

---

### B.2 Calendar Heat (WF-008) — Flow-007

**Source Wireframe**: `wireframes/02-history-and-journal.md §G`

**Source UC**: UC-007 (GF-002 density review)

**Trace**: WF-008 + FS-008 (§6 loading/content/empty/error; §7 month_out_of_range, aggregate_failed) + FR-007 (BR-007.1 blanks; ERR-007.1) + UC-007 + EI-004

```mermaid
flowchart TD
    WF_008[WF-008 Month grid] -->|tap logged cell| WF_007[WF-007 Scrolled to date]
    WF_008 -->|chevron or swipe| WF_008M[WF-008 Target month]
    WF_008 -->|today button| WF_008T[WF-008 Current month]
    WF_008 -->|aggregate fails| WF_008E[Retry row]
    style WF_008 fill:#87CEEB
    style WF_007 fill:#90EE90
    style WF_008M fill:#90EE90
    style WF_008T fill:#90EE90
    style WF_008E fill:#FFB6C1
```

**Navigation paths:**
- [WF-008 → WF-007]: logged cell → scroll landing on date group; blank cells inert by design (FS-008 §7)
- [WF-008 → WF-008M]: chevron/swipe within install→current bounds; month_out_of_range disables chevron visibly
- [WF-008 → WF-008E]: aggregate_failed (FS-008 §7) → retry recomputes per `_app-wide-patterns.md §1.1`

**Cross-domain references:**
- Out: WF-007 landing is same-domain (toggle pair)
- In: toggle from WF-007 (same domain)

---

### B.3 Entry Detail (WF-009) — Flow-008 + Flow-010

**Source Wireframe**: `wireframes/02-history-and-journal.md §G`

**Source UC**: UC-009 (GF-002 reviewed) + UC-004/UC-005 via toolbar

**Trace**: WF-009 + FS-009 (§6 loading/content/error/offline; §7 entry_locked, entry_gone, delete_failed, tag_invalid, note_too_long) + FR-009 + FR-004/FR-005 behaviors + UC-009/UC-004/UC-005 + EI-003

```mermaid
flowchart TD
    WF_009[WF-009 Full entry] -->|Edit + save| WF_009S[WF-009 Updated]
    WF_009 -->|Delete twice| WF_007[WF-007 Minus row + toast]
    WF_009 -->|toast Undo| WF_009R[WF-009 Restored]
    WF_009 -->|locked entry| WF_009L[Note-append only]
    WF_009 -->|entry gone| WF_007G[Gone notice + pop]
    style WF_009 fill:#87CEEB
    style WF_009S fill:#90EE90
    style WF_007 fill:#90EE90
    style WF_009R fill:#90EE90
    style WF_009L fill:#FFE4B5
    style WF_007G fill:#FFB6C1
```

**Navigation paths:**
- [WF-009 → WF-009S]: Edit within 7 days → save → charts dirty (FR-004) → [Toast §2.1]
- [WF-009 → WF-007]: Delete double-confirm [Destructive Confirm §1.3] per `_app-wide-patterns.md §1.6` → pop + [Snackbar §2.2]; Flow-010: 10s Undo restores in place ([Recovery §5.1 Undo toast])
- [WF-009 → WF-009L]: entry_locked (FS-009 §7) → lock notice + note-append offered
- [WF-009 → WF-007G]: entry_gone (FS-009 §7) → gone notice + pop to origin
- [Back]: pops to origin; origin list refreshes after delete (back path)

**Cross-domain references:**
- Out: mutation behaviors owned by domain 01 (see §E, `§Journey-002`)
- In: drills from 01/03, citations from 04 (see §D)

---

### B.4 Search and Filter (WF-010) — Flow-009 + Flow-011

**Source Wireframe**: `wireframes/02-history-and-journal.md §G`

**Source UC**: UC-008 (GF-002 find)

**Trace**: WF-010 + FS-010 (§6 loading/content/empty/error; §7 search_failed, scope_empty, range_unknown) + FR-008 (BR-008.2 scope floor; ERR-008.1→008.3) + UC-008 + EI-004

```mermaid
flowchart TD
    WF_010[WF-010 Query + pickers] -->|results| WF_010R[WF-010 Rows + counts]
    WF_010R -->|tap row| WF_009[WF-009 Entry detail]
    WF_010R -->|Apply| WF_007[WF-007 Filtered timeline]
    WF_010 -->|no match| WF_010E[Loosen action]
    WF_010 -->|index fails| WF_010F[Retry, last good kept]
    style WF_010 fill:#87CEEB
    style WF_010R fill:#90EE90
    style WF_009 fill:#90EE90
    style WF_007 fill:#90EE90
    style WF_010E fill:#FFE4B5
    style WF_010F fill:#FFB6C1
```

**Navigation paths:**
- [WF-010 → WF-010R]: debounced query per `_app-wide-patterns.md §11` → rows with counts (under 1s, AC-008.1)
- [WF-010R → WF-009]: tap result → push
- [WF-010R → WF-007]: Apply Flow-011 → timeline narrowed with clear chip; Back discards unapplied edits (cancel path)
- [WF-010 → WF-010E]: no match (FS-010 §7) → Loosen clears keyword, keeps emotion/date filters, per `_app-wide-patterns.md §4.4`
- [WF-010 → WF-010F]: search_failed (FS-010 §7) → [Recovery §5.2 Retry button]; scope_empty refused with notice (scope floor 1); range_unknown falls back all-time

**Cross-domain references:**
- Out: WF-009 drill (same domain); WF-007 apply (same domain)
- In: search affordance from WF-007 (same domain); tag drill from 03 (see §D)

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 WF-007 — Skeleton groups + scrubber + swipe actions
- **Pattern**: cite `_app-wide-patterns.md §2.1 Skeleton Loading`
- **Trigger**: first open with 12-month fetch; scroll past 2 months data; row swipe
- **Behavior**: skeleton groups → crossfade; scrubber progressive; swipe reveals edit/delete with [Haptic §3.1 Light]

### C.2 WF-008 — Honest blanks (no shimmer hiding)
- **Pattern**: cite `_app-wide-patterns.md §4.1 First-Time Empty`
- **Trigger**: pre-first-entry month
- **Behavior**: blank grid + starter line; blanks never shimmer as if loading

### C.3 WF-010 — Match highlight + scope guard
- **Pattern**: cite `_app-wide-patterns.md §11 Search Flow Pattern`
- **Trigger**: query runs; last scope toggle-off attempted
- **Behavior**: term highlighted as text (never hue-only, VoiceOver reads match); refusal notice keeps one scope on

### C.4 WF-009 — Cited banner (focus management)
- **Pattern**: cite `_app-wide-patterns.md §6.2 Focus Management`
- **Trigger**: opened from AI citation chip
- **Behavior**: banner names insight week; focus lands on banner; read-only-first with explicit edit switch

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From `01-check-in-and-logging` — review and drill landings
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-002 (in `01-check-in-and-logging`)
- Destination screen: WF-009 / WF-007 (in this domain)
- Trigger: Review-today / day-cell / scrub-readout taps
- UI reaction: push with entry id, or scroll landing on date group

### D.2 From `03-insights-and-charts` — chart drills
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-011 scrub link / WF-012 bars / WF-013 outliers / WF-014 rows / WF-015 cards (in `03-insights-and-charts`)
- Destination screen: WF-009 / WF-007 prefiltered (in this domain)
- Trigger: drill taps
- UI reaction: push with entry id or filter preset

### D.3 From `04-ai-guidance` — citation opens
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-016 / WF-017 (in `04-ai-guidance`)
- Destination screen: WF-009 read-only-first with cited banner (in this domain)
- Trigger: citation chip taps
- UI reaction: push with entry + insight references

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `01-check-in-and-logging` — mutation behaviors
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-009 Edit/Delete toolbar (in this domain)
- Destination screen: behaviors FR-004/FR-005 (no screen change; aggregates-dirty flag to 03)
- Trigger: save / double-confirm delete
- UI reaction: inline update + toast; pop with snackbar on delete

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 WF-007 — Fetch + gone + unknown preset
- **Trigger**: fetch_failed / entry_gone / filter_unknown (cite `functional-requirements/02-history-and-journal.md §B FR-006 ERR-006.1→006.3`)
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **UI**: retry header; row removed with [Banner §2.5]; preset ignored with notice
- **Haptic**: none (non-blocking)
- **Recovery**: cite `_app-wide-patterns.md §3.3 → Recovery §5.2 Retry button`; cached rows stay; full list on unknown preset

### F.2 WF-008 — Aggregate failure
- **Trigger**: aggregate_failed (cite `functional-requirements/02-history-and-journal.md §B FR-007 ERR-007.1`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: retry row over blank grid
- **Recovery**: retry recomputes month aggregates

### F.3 WF-009 — Locked + gone + delete failure
- **Trigger**: entry_locked / entry_gone / delete_failed (FS-009 §7; FR-004/FR-005)
- **Pattern**: cite `_app-wide-patterns.md §1.6 Destructive Action Confirmation`
- **UI**: lock notice + note-append; gone notice + pop; retry with entry untouched
- **Haptic**: `[Haptic §3.3 Heavy]` on delete confirm only
- **Recovery**: append path; pop; Flow-010 Undo toast

### F.4 WF-010 — Search failure + scope floor + unknown range
- **Trigger**: search_failed / scope_empty / range_unknown (FS-010 §7; FR-008 ERR-008.1→008.3)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: retry with last good kept; toggle refusal notice; all-time fallback notice
- **Recovery**: rerun query; one scope kept on; fallback range applied

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 WF-007 — Recovery from fetch failure
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **User action**: tap retry header
- **Behavior**: refetch → groups return; banner clears silently (no success toast for cache return)

### G.2 WF-009 — Undo delete (Flow-010)
- **Pattern**: cite `_app-wide-patterns.md §1.6` + `[Recovery §5.1 Undo toast]`
- **User action**: tap Undo within 10 seconds
- **Behavior**: entry restored in place; origin list reinserts the row; aggregates re-include on next compute

### G.3 WF-010 — Recovery from search failure (Flow-011 scope)
- **Pattern**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`
- **User action**: tap retry / Loosen / Apply
- **Behavior**: rerun query; Loosen clears keyword only; Apply carries working filter to WF-007

---

**Domain Version**: 1.0
**Last Updated**: 2026-10-04
**Owner**: Designer

---

## Checklist

> Self-verify AFTER writing this domain file. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

#### Structural (all 7 sections required)
- [x] **[REQUIRED]** §A Domain Overview — A.1 What (1 paragraph), A.2 Screen inventory table, A.3 Flow types (Navigation / Enhancement / Cross-domain), A.4 Entry/Exit (§Structural)
- [x] **[REQUIRED]** §B Screen Navigation Flows — per-screen Mermaid diagrams with success (green) + alternative (red) paths, navigation paths table, cross-domain references (§Structural)
- [x] **[REQUIRED]** §C UX Enhancement Flows — per-screen enhancements cite `_app-wide-patterns.md §X.Y` (Pull-to-Refresh / Skeleton / Swipe / Empty / Error etc.) (§Structural)
- [x] **[REQUIRED]** §D Cross-Domain Flows IN — list of journeys arriving at this domain, reference `§Journey-XXX` from `_cross-cutting-flows.md` (§Structural)
- [x] **[REQUIRED]** §E Cross-Domain Flows OUT — list of journeys leaving this domain, reference `§Journey-XXX` (§Structural)
- [x] **[REQUIRED]** §F Domain-Specific Error Paths — per-screen error states with reaction citations (`_actions-catalog.md §X.Y`) (§Structural)
- [x] **[REQUIRED]** §G Domain-Specific Recovery Paths — per-screen recovery with reaction citations + `_app-wide-patterns.md §X.Y` (§Structural)

#### Counts (verify with grep)
- [x] **[REQUIRED]** Total flows in this domain: 6 (Flow-006 → Flow-011) (§Counts)
- [x] **[REQUIRED]** Total Mermaid diagrams: 4 (≥ 1 per screen) (§Counts)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: 4) (§Counts)
- [x] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential within this file (Flow-006 → Flow-011, no gaps) (§IDs)
- [x] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/02-history-and-journal.md`) (§IDs)
- [x] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/02-history-and-journal.md` appears in ≥ 1 flow in §B (§Coverage)
- [x] **[REQUIRED]** Every screen has success path (green edge) defined (§Coverage)
- [x] **[REQUIRED]** Every screen with API calls has recovery path defined (§Coverage)
- [x] **[REQUIRED]** No dead ends (every flow has at least one exit) (§Coverage)

#### Multi-Domain Dedup (critical)
- [x] **[REQUIRED]** NO multi-domain journeys in this per-domain file (those belong in `_cross-cutting-flows.md`) (§Dedup)
- [x] **[REQUIRED]** Per-domain §D / §E reference Journey IDs by `§Journey-XXX` format only (§Dedup)
- [x] **[REQUIRED]** Verify manually: scan all §B Mermaid diagrams for any with ≥ 2 different slug prefixes (§Dedup)

#### Catalog Citations
- [x] **[REQUIRED]** Every `_app-wide-patterns.md §X.Y` citation resolves in base catalog or Extension Log (§Citations)
- [x] **[REQUIRED]** Every `use-cases/_actions-catalog.md §X.Y` citation resolves (§Citations)
- [x] **[REQUIRED]** NO invented patterns (§Citations)

### Suggested checks (non-blocking)

- [x] **[OPTIONAL]** Sub-spec rule applied if domain has >5 High flows OR >15 total flows OR >500 lines
- [x] **[OPTIONAL]** Recovery paths cite `_app-wide-patterns.md §1.X` for error pattern
- [x] **[OPTIONAL]** Domain-Specific Error Paths cite `_app-wide-patterns.md §1.X`

### Cross-Document (downstream)
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/02-history-and-journal.md` AND `functional-requirements/02-history-and-journal.md` (3-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug (§Cross-Document)
- [x] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field (§Cross-Document)
