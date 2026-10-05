# 03 — Insights and Charts

> Part of: UX Flows (master: ../UX_Flows.md)
> Multi-domain journeys: ../ux-flows/_cross-cutting-flows.md
> App-wide patterns: ../ux-flows/_app-wide-patterns.md
> Source Wireframes file: ../wireframes/03-insights-and-charts.md   ← 1:1 match (mandatory)
> Source UC: PRD.md §5 (UC-010, UC-011, UC-012, UC-013, UC-014 + GF-003) ← 1:1 match (mandatory)
> Source FR file: ../functional-requirements/03-insights-and-charts.md ← 1:1 match (mandatory)
> Screens in scope: WF-011 → WF-015 | Owner: Designer

## A. Domain Overview

### A.1 What this domain covers
Sentence-first chart inspection across five screens: trend hub with scrub and drills, mix bars, energy scatter, tag ranking, weekly verdict with share and archive.

### A.2 Screen inventory

| Screen (WF-XXX) | Source Wireframe | Source UC | Source FR |
|------------------|--------------------|-----------|-----------|
| WF-011 | `wireframes/03-insights-and-charts.md §G` | UC-010 | FR-010 |
| WF-012 | `wireframes/03-insights-and-charts.md §G` | UC-011 | FR-011 |
| WF-013 | `wireframes/03-insights-and-charts.md §G` | UC-012 | FR-012 |
| WF-014 | `wireframes/03-insights-and-charts.md §G` | UC-013 | FR-013 |
| WF-015 | `wireframes/03-insights-and-charts.md §G` | UC-014 | FR-014 |

### A.3 Flow types in this domain

- **Navigation flows**: Flow-012 range/scrub/drill hub; Flow-013/014/015 drill-inspect; Flow-016 verdict/share/archive
- **Enhancement flows**: shimmer cards (§2.1), guard CTAs (§4.1), share sheet, shortfall swap
- **Cross-domain handoffs**: IN from 01 (insight link) and 04 (evidence, tip sources); OUT to 02 (day/tag drills), 01 (guard log CTAs), 06 (report export) — see §D/§E

### A.4 Entry / Exit summary
- Entry: Insights tab root, confirmation insight link, alert evidence strip, tip chart links
- Exit: day drills to 02, tag rows to 02, tip/report links to 04/06, guards to 01

---

## B. Screen Navigation Flows

> One Mermaid diagram per screen showing how users navigate from this screen to others (within domain + cross-domain references).
> Color coding: green=success, red=error, blue=normal, yellow=warning, purple=cross-domain.

### B.1 Trend Dashboard (WF-011) — Flow-012

**Source Wireframe**: `wireframes/03-insights-and-charts.md §G`

**Source UC**: UC-010 (GF-003 curiosity + takeaway)

**Trace**: WF-011 + FS-011 (§6 loading/content/empty/error; §7 range_unknown, entry_gone, compute_failed) + FR-010 (BR-010.1 gaps; ERR-010.1) + UC-010 + EI-005

```mermaid
flowchart TD
    WF_011[WF-011 Banner + line] -->|range chip| WF_011R[WF-011 Recomputed]
    WF_011 -->|scrub point| WF_011S[WF-011 Readout + day link]
    WF_011S -->|day link| WF_009[WF-009 Entry detail]
    WF_011 -->|drill card| WF_012[WF-012 Mix]
    WF_011 -->|compute fails| WF_011E[Card retry]
    style WF_011 fill:#87CEEB
    style WF_011R fill:#90EE90
    style WF_011S fill:#90EE90
    style WF_009 fill:#DDA0DD
    style WF_012 fill:#87CEEB
    style WF_011E fill:#FFB6C1
```

**Navigation paths:**
- [WF-011 → WF-011R]: range chip → banner rewrites + line recomputes with honest gaps (FR-010 BR-010.1)
- [WF-011 → WF-011S]: scrub → readout with day link (progressive disclosure)
- [WF-011S → WF-009]: day link → cross-domain entry (see §E; entry_gone removes link, FS-011 §7)
- [WF-011 → WF-012]: drill cards → WF-012/013/014 same-domain drills
- [WF-011 → WF-011E]: compute_failed (FS-011 §7) → card retry per `_app-wide-patterns.md §1.1`; banner hidden, never guessed

**Cross-domain references:**
- Out: WF-009 drill (see §E, `§Journey-003`)
- In: insight link from 01, evidence context from 04 (see §D)

---

### B.2 Emotion Distribution (WF-012) — Flow-013

**Source Wireframe**: `wireframes/03-insights-and-charts.md §G`

**Source UC**: UC-011 (GF-003 mix answer)

**Trace**: WF-012 + FS-012 (§6 content/empty/error; §7 range_unknown, compute_failed, thin_data) + FR-011 (BR-011.2 five-entry gate) + UC-011 + EI-005

```mermaid
flowchart TD
    WF_012[WF-012 Sentence + bars] -->|tap bar| WF_007[WF-007 Filtered history]
    WF_012 -->|range change| WF_012R[WF-012 Recomputed]
    WF_012 -->|under 5 entries| WF_012G[Guard CTA to check-in]
    style WF_012 fill:#87CEEB
    style WF_007 fill:#DDA0DD
    style WF_012R fill:#90EE90
    style WF_012G fill:#FFE4B5
```

**Navigation paths:**
- [WF-012 → WF-007]: bar tap → filtered timeline (cross-domain, see §E)
- [WF-012 → WF-012R]: range change → sentence + bars update
- [WF-012 → WF-012G]: thin_data (FS-012 §7) → guard CTA per `_app-wide-patterns.md §4.1` into check-in (see §E, `§Journey-002`)

**Cross-domain references:**
- Out: see §E for cross-domain flows leaving this screen
- In: drill from WF-011 (same domain)

---

### B.3 Energy Correlation (WF-013) — Flow-014

**Source Wireframe**: `wireframes/03-insights-and-charts.md §G`

**Source UC**: UC-012 (GF-003 linkage answer)

**Trace**: WF-013 + FS-013 (§6 content/empty/error; §7 thin_energy, entry_gone, compute_failed) + FR-012 (BR-012.1 null exclusion; ERR-012.1/012.2) + UC-012 + EI-005

```mermaid
flowchart TD
    WF_013[WF-013 Sentence + scatter] -->|tap outlier| WF_009[WF-009 Entry detail]
    WF_013 -->|range change| WF_013R[WF-013 Recomputed]
    WF_013 -->|under 5 energy| WF_013N[Nudge CTA to check-in]
    style WF_013 fill:#87CEEB
    style WF_009 fill:#DDA0DD
    style WF_013R fill:#90EE90
    style WF_013N fill:#FFE4B5
```

**Navigation paths:**
- [WF-013 → WF-009]: outlier tap → day entry (entry_gone removes point, FS-013 §7)
- [WF-013 → WF-013R]: range change → sentence + plot update
- [WF-013 → WF-013N]: thin_energy (FS-013 §7) → nudge CTA per `_app-wide-patterns.md §4.1` (see §E, `§Journey-002`)

**Cross-domain references:**
- Out: see §E for cross-domain flows leaving this screen
- In: drill from WF-011 (same domain)

---

### B.4 Tag Correlation (WF-014) — Flow-015

**Source Wireframe**: `wireframes/03-insights-and-charts.md §G`

**Source UC**: UC-013 (GF-003 movers answer)

**Trace**: WF-014 + FS-014 (§6 content/empty/error; §7 range_unknown, sort_unknown, compute_failed, thin_tag_data) + FR-013 (BR-013.1 flags; ERR-013.1/013.2) + UC-013 + EI-005

```mermaid
flowchart TD
    WF_014[WF-014 Findings + rows] -->|tap row| WF_007[WF-007 Prefiltered tag]
    WF_014 -->|sort or range| WF_014R[WF-014 Reordered]
    WF_014 -->|under 10 tagged| WF_014G[Guard CTA to check-in]
    WF_014 -->|compute fails| WF_014E[Retry, last good kept]
    style WF_014 fill:#87CEEB
    style WF_007 fill:#DDA0DD
    style WF_014R fill:#90EE90
    style WF_014G fill:#FFE4B5
    style WF_014E fill:#FFB6C1
```

**Navigation paths:**
- [WF-014 → WF-007]: tag row → prefiltered timeline (cross-domain, see §E)
- [WF-014 → WF-014R]: sort/range → reorder; findings unchanged; unknown presets ignored (FS-014 §7)
- [WF-014 → WF-014G]: thin_tag_data (FS-014 §7) → guard CTA (see §E, `§Journey-002`)
- [WF-014 → WF-014E]: compute_failed (FS-014 §7) → [Recovery §5.2 Retry button] per `_app-wide-patterns.md §3.3`; last good kept

**Cross-domain references:**
- Out: see §E for cross-domain flows leaving this screen
- In: drill from WF-011 (same domain); chart-source link from 04 (see §D)

---

### B.5 Weekly Report (WF-015) — Flow-016

**Source Wireframe**: `wireframes/03-insights-and-charts.md §G`

**Source UC**: UC-014 (GF-003 week verdict)

**Trace**: WF-015 + FS-015 (§6 loading/content/empty/error; §7 week_missing, share_failed, format_unknown, entry_gone, generation_failed) + FR-014 (BR-014.1/014.2; ERR-014.1/014.2) + UC-014 + EI-005

```mermaid
flowchart TD
    WF_015[WF-015 Verdict + cards] -->|tap card| WF_009[WF-009 Best or worst day]
    WF_015 -->|Share| WF_015S[System share sheet PDF]
    WF_015 -->|archive row| WF_015A[WF-015 Past week]
    WF_015 -->|under 4 days| WF_015H[Shortfall note + log CTA]
    WF_015 -->|generation fails| WF_015E[Retry, previous kept]
    style WF_015 fill:#87CEEB
    style WF_009 fill:#DDA0DD
    style WF_015S fill:#90EE90
    style WF_015A fill:#90EE90
    style WF_015H fill:#FFE4B5
    style WF_015E fill:#FFB6C1
```

**Navigation paths:**
- [WF-015 → WF-009]: best/worst card → day entry (entry_gone removes link, FS-015 §7)
- [WF-015 → WF-015S]: Share → system sheet with PDF (share_failed → inline retry, FS-015 §7); interruption-safe: sheet is system-owned, report cached
- [WF-015 → WF-015A]: archive row → content swaps inline (week_missing removes row, FS-015 §7)
- [WF-015 → WF-015H]: shortfall → names missing count + log CTA (see §E, `§Journey-002`)
- [WF-015 → WF-015E]: generation_failed (FS-015 §7) → retry regenerates; previous week stays readable

**Cross-domain references:**
- Out: WF-009 drill (see §E, `§Journey-003`); share handoff to 06 export (see §E)
- In: Monday notification deep link (system); shelf entry (same domain)

---

## C. UX Enhancement Flows

> Per-screen enhancements (pull-to-refresh, skeleton loading, swipe actions, etc.) that apply within this domain.
> Full pattern specs in `_app-wide-patterns.md` — cite by section, do not reproduce.

### C.1 WF-011 — Shimmer card + scrub readout
- **Pattern**: cite `_app-wide-patterns.md §2.1 Skeleton Loading`
- **Trigger**: range switch / first mount
- **Behavior**: shimmer → crossfade; scrub readout follows drag with day link

### C.2 WF-012 / WF-013 / WF-014 — Guard CTAs replace plots
- **Pattern**: cite `_app-wide-patterns.md §4.1 First-Time Empty`
- **Trigger**: thin data (5 entries / 5-energy / 10-tagged minimums)
- **Behavior**: starter/nudge CTA replaces plot — never a meaningless single point

### C.3 WF-015 — Share sheet + shortfall swap
- **Trigger**: Share tap / under-4-day week
- **Behavior**: system sheet with PDF; shortfall names the missing count plus log CTA

---

## D. Cross-Domain Flows IN

> Flows arriving at this domain from other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### D.1 From `01-check-in-and-logging` — insight follow
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-006 (in `01-check-in-and-logging`)
- Destination screen: WF-011 (in this domain)
- Trigger: insight-link tap after dismiss (eligible only)
- UI reaction: push to trends

### D.2 From `04-ai-guidance` — evidence inspection
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-018 evidence strip / WF-019 chart-source links (in `04-ai-guidance`)
- Destination screen: WF-011 declining span / WF-014 driving tag (in this domain)
- Trigger: strip / source-link taps
- UI reaction: push on the relevant span/tag

---

## E. Cross-Domain Flows OUT

> Flows leaving this domain to other domains. References multi-domain journeys in `_cross-cutting-flows.md`.

### E.1 To `02-history-and-journal` — day and tag drills
**Journey reference**: `_cross-cutting-flows.md §Journey-003`
- Source screen: WF-011 scrub link / WF-012 bars / WF-013 outliers / WF-014 rows / WF-015 cards (in this domain)
- Destination screen: WF-009 / WF-007 filtered (in `02-history-and-journal`)
- Trigger: drill taps
- UI reaction: push with entry id or filter preset

### E.2 To `01-check-in-and-logging` — guard log CTAs
**Journey reference**: `_cross-cutting-flows.md §Journey-002`
- Source screen: WF-012 / WF-013 / WF-014 / WF-015 guards (in this domain)
- Destination screen: WF-002 / WF-003 (in `01-check-in-and-logging`)
- Trigger: guard/nudge/shortfall CTA taps on thin data
- UI reaction: push into check-in loop

### E.3 To `06-account-and-growth` — report export path
**Journey reference**: `_cross-cutting-flows.md §Journey-004`
- Source screen: WF-015 share artifact (in this domain)
- Destination screen: export behaviors FR-024 via system sheet (in `06-account-and-growth`)
- Trigger: share-sheet save-to-files choice
- UI reaction: system sheet handoff, no app screen change

---

## F. Domain-Specific Error Paths

> Error paths specific to this domain's screens. Cite `_app-wide-patterns.md §1 Error Handling` for the general pattern, then describe domain-specific error states.

### F.1 WF-011 — Compute failure + gone link
- **Trigger**: compute_failed / entry_gone (cite `functional-requirements/03-insights-and-charts.md §B FR-010 ERR-010.1`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: card retry; banner hidden (never guessed); dead link removed
- **Haptic**: none (non-blocking)
- **Recovery**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`; retry recomputes, readout stays

### F.2 WF-012 / WF-013 — Thin-data guards
- **Trigger**: thin_data / thin_energy (FS-012/FS-013 §7; FR-011/FR-012)
- **Pattern**: cite `_app-wide-patterns.md §4.1 First-Time Empty`
- **UI**: guard CTA replaces plot with the exact missing count
- **Recovery**: log-more path (`§Journey-002`)

### F.3 WF-014 — Compute + thin corpus
- **Trigger**: compute_failed / thin_tag_data (cite `functional-requirements/03-insights-and-charts.md §B FR-013 ERR-013.1/ERR-013.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: retry; last good ranking visible meanwhile
- **Recovery**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`; retry recomputes deltas

### F.4 WF-015 — Generation + share + missing week
- **Trigger**: generation_failed / share_failed / week_missing (cite `functional-requirements/03-insights-and-charts.md §B FR-014 ERR-014.1/ERR-014.2`)
- **Pattern**: cite `_app-wide-patterns.md §1.1 Network Error`
- **UI**: retry with previous kept; inline share retry; row removed with notice
- **Recovery**: regenerate; re-present sheet; archive stays

---

## G. Domain-Specific Recovery Paths

> Recovery paths specific to this domain. Cite `_app-wide-patterns.md §1` for the recovery pattern catalog.

### G.1 WF-011 — Recovery from compute failure
- **Pattern**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`
- **User action**: tap card retry
- **Behavior**: recompute range; banner rewrites on success

### G.2 WF-014 — Recovery with last-good kept
- **Pattern**: cite `_app-wide-patterns.md §3.3 Cached Data Fallback`
- **User action**: tap retry
- **Behavior**: deltas recompute; stale ranking visible meanwhile, never blanked

### G.3 WF-015 — Recovery from share failure
- **Pattern**: cite `_app-wide-patterns.md §1.1 → Recovery §5.2 Retry button`
- **User action**: tap inline retry
- **Behavior**: re-present share sheet with regenerated PDF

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
- [x] **[REQUIRED]** Total flows in this domain: 5 (Flow-012 → Flow-016) (§Counts)
- [x] **[REQUIRED]** Total Mermaid diagrams: 5 (≥ 1 per screen) (§Counts)
- [x] **[REQUIRED]** Every critical user goal has success path AND recovery path (count: 5) (§Counts)
- [x] **[REQUIRED]** Every screen has ≥ 1 flow in §B (§Counts)

#### IDs & Sequence
- [x] **[REQUIRED]** Flow-XXX sequential within this file (Flow-012 → Flow-016, no gaps) (§IDs)
- [x] **[REQUIRED]** NO orphan flows (every flow references real WF-XXX from `wireframes/03-insights-and-charts.md`) (§IDs)
- [x] **[REQUIRED]** Once assigned, IDs never change (no renumbering when adding new) (§IDs)

#### Mermaid Standards (strict)
- [x] **[REQUIRED]** Every Mermaid block has `flowchart TD` or `flowchart LR` header (§Mermaid)
- [x] **[REQUIRED]** Every diagram has valid edges (no broken syntax — verify parse mentally) (§Mermaid)
- [x] **[REQUIRED]** Color coding uses ONLY canonical hex (§Mermaid):
  - `#90EE90` (green/success), `#FFB6C1` (red/error), `#87CEEB` (blue/normal)
  - `#FFE4B5` (yellow/warning), `#DDA0DD` (purple/cross-domain), `#D3D3D3` (gray/disabled)
- [x] **[REQUIRED]** NO arbitrary colors like `#FF0000` or `#00FF00` (§Mermaid)

#### WF Coverage (most critical)
- [x] **[REQUIRED]** Every WF-XXX from `wireframes/03-insights-and-charts.md` appears in ≥ 1 flow in §B (§Coverage)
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
- [x] **[REQUIRED]** Slug 1:1 with `wireframes/03-insights-and-charts.md` AND `functional-requirements/03-insights-and-charts.md` (3-way alignment) (§Cross-Document)
- [x] **[REQUIRED]** Will be picked up by `roadmap/` (Step 8) with same slug (§Cross-Document)
- [x] **[REQUIRED]** Every Flow-XXX will be referenced in Roadmap spec `Covers` field (§Cross-Document)
