# 02 — History and Journal

> Part of: Wireframes (master: ../Wireframes.md)
> **Design System**: FUNCTIONAL_MINIMALISM
> Source UC: PRD.md §5 (UC-006..UC-009 + GF-002) | Source FR: `functional-requirements/02-history-and-journal.md` (FR-006..FR-009)
> Source FS: FS-007, FS-008, FS-009, FS-010 | Source EI: EI-004, EI-003

## §A. Domain + Sources

**Domain scope**: The browsable record — timeline, calendar density, combined search, entry detail.
**Source UC**: UC-006 (timeline), UC-007 (calendar), UC-008 (search), UC-009 (detail).
**Source FS**: FS-007, FS-008, FS-009, FS-010.
**Selected direction First Glance**: Time reads as a browsable story with visible density; context gathers around the named feeling (detail).
**Wireframe structural interpretation**: Lists and grids carry density; search is a secondary instrument, not the home; detail keeps hero-first with quiet destructive paths.
**EI Scan Trace**: 1. Focal (day groups / month grid / results / entry hero) → 2. Supporting (filter bar / legend / pickers) → 3. Decision (open / drill / apply) → 4. Primary action (row tap) → 5. Peripheral (scrubber / footnote / sync badge).
**Screen Value Contracts**:
- FS-007: days accumulate newest-first; minimum evidence = grouped rows; supporting = filter bar; deferred = charts.
- FS-008: the month shows honest density; minimum evidence = glyph grid with blanks; supporting = count line; deferred = trends.
- FS-009: one moment fully read; minimum evidence = hero + context; supporting = toolbar; deferred = AI threads.
- FS-010: anything findable in one query; minimum evidence = results; supporting = pickers; deferred = timeline rewrite.
**Entry/exit**: History tab root FS-007 ↔ FS-008 toggle; rows → FS-009; filter/search → FS-010 → back with applied filter.

---

## §B. Divergent Composition Concepts

### FS-007 / Concept-A / lowfi — Grouped feed (day headers + rows)
- composition: vertical day-grouped feed, filter bar pinned under title
- interaction model: tap rows, swipe actions for edit/delete
- hierarchy: single focal (the story)
- disclosure: immediate
- navigation: tab root with push drill
- mental model: object-centric (days as objects)

### FS-007 / Concept-B / lowfi — Compact log table (date rail + one-line rows)
- composition: left date rail, dense one-line rows (glyph + energy + first tag)
- interaction model: tap rows
- hierarchy: comparison (density over detail)
- disclosure: immediate, note preview deferred to detail
- navigation: tab root with push drill
- mental model: outcome-centric (scan fast, drill rarely)

### FS-009 / Concept-A / lowfi — Hero-first detail (hero → context → toolbar)
- composition: vertical hero, context block, docked edit/delete toolbar
- interaction model: tap toolbar
- hierarchy: single focal (the moment)
- disclosure: immediate
- navigation: push detail
- mental model: object-centric

### FS-009 / Concept-B / lowfi — Card-stack detail (swipeable day neighbors)
- composition: horizontal pager across adjacent entries with hero each
- interaction model: swipe between days + tap toolbar
- hierarchy: comparison (yesterday vs today)
- disclosure: immediate
- navigation: push detail with lateral paging
- mental model: spatial (time as lateral space)

### FS-010 / Concept-A / lowfi — Query-first search (field → pickers → results)
- composition: query field top, pickers mid, results list
- interaction model: type + tap filters
- hierarchy: single focal (results)
- disclosure: progressive (pickers collapse after apply)
- navigation: pushed search with explicit Apply
- mental model: outcome-centric

### FS-010 / Concept-B / lowfi — Facet-first browser (pickers lead, keyword secondary)
- composition: emotion/date facets as hero chips, keyword field below
- interaction model: tap facets first
- hierarchy: comparison (facets side by side)
- disclosure: immediate facets
- navigation: pushed search
- mental model: guided (facets teach what is searchable)

### FS-008 — Commodity: skip with justification
Native month-grid convention leaves no meaningful structural alternative: a 7-column calendar with glyph cells and a pager is the platform pattern; divergence would be reskinning. Proceeds directly to §G.

---

## §C. Low-Fi Structural Evidence

| Concept | Distinctness | Neutrality | EI/UC fidelity | Result |
|---------|--------------|-------------|----------------|--------|
| FS-007 / Concept-A / lowfi | distinct grouped feed | neutral | EI-004 story-first | complete |
| FS-007 / Concept-B / lowfi | distinct compact table | neutral | EI-004 density-first, detail deferred | complete |
| FS-009 / Concept-A / lowfi | distinct hero-first | neutral | EI-003 context around feeling | complete |
| FS-009 / Concept-B / lowfi | distinct lateral pager | neutral | EI-003 weakened: lateral motion competes with hero; delete mis-tap risk while paging | complete |
| FS-010 / Concept-A / lowfi | distinct query-first | neutral | EI-004 findable story + explicit Apply | complete |
| FS-010 / Concept-B / lowfi | distinct facet-first | neutral | EI-004 inverted for keyword users | complete |

---

## §D. Functional Prototype Sprint

### FS-007 / Prototype-A / P0 — Grouped feed (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Day-grouped rows | `IMMEDIATE` | daily | critical | always | the story itself |
| Filter bar | `CONTEXTUAL` | often | high | on demand | narrows the story |
| Calendar toggle | `SECONDARY` | occasional | medium | always | density view |
| Date scrubber | `PROGRESSIVE` | rare | low | 2+ months data | appears with volume |
| Clear-filter chip | `CONTEXTUAL` | occasional | medium | filter active | exit from narrowing |
**State sequence**: P0 tab entry (groups newest-first) → P1 filter tap (list narrows, chip appears) → P2 row tap → P3 FS-009 (filter kept on return).
**Task path**: browse = 0 taps; filter = 2 taps; open = 1 tap; no dead ends.
**Function placement/disclosure**: filter bar pinned; scrubber progressive; swipe actions reveal edit/delete per [Swipe Actions §7.2].
**Risks**: 12-month fetch cost (lazy month paging); VO row order = visual; implementation low.

### FS-007 / Prototype-B / P0 — Compact table (from Concept-B)
**Function Visibility Matrix**: rows `IMMEDIATE`; rail `CONTEXTUAL`; filter `CONTEXTUAL`; drill `SECONDARY`.
**State sequence**: P0 entry → P1 row tap → P2 detail (same as A, minus previews).
**Task path**: faster scan, costlier recognition (no note preview).
**Function placement/disclosure**: rail persistent; previews removed.
**Risks**: therapy-review job suffers (previews are the evidence); power scan gains little.

### FS-009 / Prototype-A / P0 — Hero-first (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Entry hero | `IMMEDIATE` | often | critical | always | the moment itself |
| Context block | `CONTEXTUAL` | often | high | always | annotation detail |
| Edit button | `CONTEXTUAL` | occasional | high | under 7 days | correction path |
| Delete control | `SECONDARY` | rare | high | always | quiet destructive |
| Sync badge | `SECONDARY` | rare | low | always | provenance |
| Cited banner | `PROGRESSIVE` | rare | medium | from AI cite | appears on demand |
**State sequence**: P0 push (hero+context) → P1 Edit (inline editor or lock notice) → P2 save (charts dirty) / Delete double-confirm [Destructive Confirm §1.3] → P3 pop with toast [Snackbar §2.2].
**Task path**: read = 0 taps; edit = 3 taps; delete = 3 taps with confirms; recovery = undo toast 10s.
**Function placement/disclosure**: toolbar docked; delete separated; cited banner progressive.
**Risks**: lock messaging clarity; cross-device gone-states; implementation low.

### FS-009 / Prototype-B / P0 — Card-stack pager (from Concept-B)
**Function Visibility Matrix**: hero `IMMEDIATE`; pager dots `CONTEXTUAL`; toolbar `CONTEXTUAL`; delete `SECONDARY`.
**State sequence**: P0 push → P1 lateral swipe (neighbor entry) → P2 toolbar act on swiped entry.
**Task path**: browsing adjacent days gains; acting on the wrong swiped card risks delete errors.
**Function placement/disclosure**: toolbar follows the visible card (target ambiguity).
**Risks**: destructive-action ambiguity; motion sensitivity; implementation moderate.

### FS-010 / Prototype-A / P0 — Query-first (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Results list | `IMMEDIATE` | often | critical | always | what matches |
| Query field | `CONTEXTUAL` | often | high | focused | the question |
| Emotion/date pickers | `CONTEXTUAL` | often | high | always | constraints |
| Scope toggles | `SECONDARY` | rare | medium | on demand | precision |
| Apply control | `PROGRESSIVE` | occasional | medium | results exist | carries filter back |
**State sequence**: P0 entry (empty query) → P1 type/pick (debounced results + counts) → P2 row tap → P3 FS-009 / Apply → filtered FS-007.
**Task path**: search = type + optional picks; no auto-rewrite of timeline behind; explicit Apply keeps causality.
**Function placement/disclosure**: pickers visible (not tabbed away); scopes secondary.
**Risks**: 2-year corpus timing (local index, budgeted under 1s per [NFR §1.5]); empty-query guard.

### FS-010 / Prototype-B / P0 — Facet-first (from Concept-B)
**Function Visibility Matrix**: facets `IMMEDIATE`; keyword `CONTEXTUAL`; results `CONTEXTUAL` (below facets).
**State sequence**: P0 facets → P1 facet tap (results narrow) → P2 keyword refine.
**Task path**: facet users faster; keyword-first users scroll past facets every visit.
**Function placement/disclosure**: facets consume the hero permanently.
**Risks**: keyword job (therapy prep) pays a permanent scroll tax.

---

## §E. Prototype Comparison

| Candidate | Strengths | Weaknesses | Placement/discoverability | Density/a11y/power-user risk |
|-----------|-----------|------------|---------------------------|------------------------------|
| FS-007 A | previews aid recognition + therapy | taller feed | everything discoverable | low risk |
| FS-007 B | dense scan | previews gone; rail chrome permanent | drill preserved, evidence lost | recognition + therapy cost |
| FS-009 A | hero anchors; delete safe | none significant | toolbar obvious | low risk |
| FS-009 B | adjacent-day browsing | delete-target ambiguity; motion | pager discoverable, toolbar ambiguous | destructive-action risk |
| FS-010 A | explicit Apply; no mode | pickers always visible | query + constraints together | low risk |
| FS-010 B | facet guidance | keyword users taxed | facets dominate | keyword-job cost |

**Remove 30% result**: FS-007 A without scrubber and calendar toggle still browses and filters (kept: toggle stays as density alternate; scrubber stays progressive-only). FS-009 A without sync badge and cited banner still reads and edits (kept both: provenance and AI trace are trust features). FS-010 A without scope toggles still searches three scopes at once (kept: precision matters for therapy prep).
**Power User result**: Scrubber + presets + swipe actions keep 12-month navigation fast; pager concept adds lateral motion without removing any tap — rejected on safety, not speed.
**Recommendation**: FS-007 A, FS-009 A, FS-010 A.

---

## §F. UX Direction Gate

**Decision: Approve**.
- concept rationale: Grouped feed + hero detail + query-first search keep the journal re-readable; rejected pager and facet-first cost recognition and keyword jobs.
- Low-Fi evidence: 6 doc concepts checked complete (§C).
- Prototype evidence: 6 candidates with matrices + sequences (§D).
- Remove 30%: toggle/scrubber/provenance kept with cause; nothing load-bearing removed.
- Power User: scrubber + presets + swipe actions; no buried repeats.
- Dimensions: GF-002 recall→review intact; First Glance density-with-blanks; Scan focal→support→decision→action→peripheral; efficiency (browse 0 taps, open 1); disclosure (scrubber/cited progressive); a11y (VO order, 44pt+ per _app-wide-patterns §1.8); ethics (no dark patterns: delete guarded, blanks honest).
- Mobile ergonomics: ≥44pt targets; no 390pt overflow per _app-wide-patterns §2.1.
No USER OVERRIDE. WF allocation authorized.

---

## §G. Approved Wireframes

### WF-007 — History Timeline (FS-007; Source EI: EI-004; Source UC: UC-006; Source FR: FR-006)
- Archetype: Management. Density: Medium.
- Visual Hierarchy: #1 day-grouped rows → #2 filter bar → #3 calendar toggle → #4 scrubber.
- Content Zones (Management): B actionable list; D filter bar + toggle.
- ASCII layout:
```
+[NavBar §1: History] [cal icon 44]--+
| [pill all][pill tag][🔍 §5.4]      |
| Tue Oct 6                          |
| (row 64: glyph·energy·tags·note ›) |
| Mon Oct 5                          |
| (row ...)                    [scrub]|
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1], [List Row §7.1], [Search Bar §5.4] affordance, [Tab Bar §2], [Badge §8.6].
- Layout Variants: SE hides scrubber under 2 months anyway; iPad 2-column groups per _app-wide-patterns §2.2.
- 7 States: First Visit (starter CTA), Returning (groups), Error (fetch retry header), Default, Loading (skeleton groups), Empty (filter-empty vs never-logged), Disabled (N/A).
- a11y: rows expose full labels §1.1; §1.2 wrap; §1.8 64pt rows; §3 dark pairs.
- Entry/Exit: tab root; month-cell/scroll landings; rows → WF-009; toggle → WF-008; search → WF-010.

### WF-008 — Calendar Heat (FS-008; Source EI: EI-004; Source UC: UC-007; Source FR: FR-007)
- Archetype: Management. Density: Light.
- Visual Hierarchy: #1 day grid → #2 month pager → #3 legend → #4 today button.
- Content Zones: B grid; D pager + legend.
- ASCII layout:
```
+[NavBar §1: October] [<][>]--------+
| Mo Tu We Th Fr Sa Su               |
| __ __ (g)(g) __ (g) __  [cells 44] |
| 18 of 30 days logged               |
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1], [Icon Button §3.4] chevrons.
- Layout Variants: landscape widens cells; AX5 keeps 7 columns with smaller glyphs.
- 7 States: First Visit (blank + starter line), Returning (glyphs), Error (retry row), Default, Loading (skeleton grid), Empty (pre-first-entry), Disabled (chevrons at bounds).
- a11y: cells announce date+emotion/blank §1.1; §1.8 44pt cells.
- Entry/Exit: toggle from WF-007; cell → WF-007 scrolled; toggle back preserves month.

### WF-009 — Entry Detail (FS-009; Source EI: EI-003; Source UC: UC-009; Source FR: FR-009)
- Archetype: Consumption. Density: Medium.
- Visual Hierarchy: #1 hero → #2 context block → #3 toolbar → #4 sync badge.
- Content Zones: A hero; B context + toolbar.
- ASCII layout:
```
+[NavBar §1: Oct 6, 9:41]--[< back]-+
| (glyph 64) Calm · (2) energy [sync]|
| [work][late coffee]                |
| note text wraps 3+ lines [more]    |
| [Edit 48]      [Delete 48 §3.3]    |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Tag/Chip §10.3], [Secondary Button §3.2] Edit, [Destructive Button §3.3] Delete, [Snackbar §8.2] restore toast.
- Layout Variants: cited-mode adds banner row; locked-entry greys edit fields.
- 7 States: First Visit N/A (deep context), Returning (full view), Error (gone notice + pop), Default, Loading (skeleton hero), Empty N/A, Disabled (locked fields).
- a11y: destructive separated + confirmed [Destructive Confirm §1.3]; VO hero-first §1.1.
- Entry/Exit: from WF-007/008/002/010/016; Back pops; delete pops with toast.

### WF-010 — Search and Filter (FS-010; Source EI: EI-004; Source UC: UC-008; Source FR: FR-008)
- Archetype: Management. Density: Medium.
- Visual Hierarchy: #1 results → #2 query field → #3 pickers → #4 apply.
- Content Zones: B results + controls; D scope/apply row.
- ASCII layout:
```
+[NavBar §1: Search]------[Cancel]---+
| [🔍 deadline........ (x)] [§5.4]   |
| (g)(g)(g)(g)(g)  [7d|30d|90d|all]  |
| 23 entries · [Apply to timeline]   |
| (result rows 56 ................ ›)|
+------------------------------------+
```
- Components: [Search Bar §5.4], [Tag/Chip §10.3] glyph cells, [List Row §7.1].
- Layout Variants: SE pickers wrap two rows; iPad results 2-column per _app-wide-patterns §2.2.
- 7 States: First Visit (scope hints), Returning (last query kept), Error (index retry), Default, Loading (shimmer rows), Empty (no-match + Loosen), Disabled (scope floor 1).
- a11y: match highlight + text (never hue-only) §1.1; §1.2 wrap; §1.8 rows 56pt.
- Entry/Exit: from WF-007 affordance/tag drill; rows → WF-009; Apply → filtered WF-007; Close discards.

**Screen value budget, grouping & overload (per-WF, recorded 2026-10-05):**

| WF | Value contract (what the budget protects) | Grouping / containers | Open-space role | Empty / overload strategy |
|----|-------------------------------------------|----------------------|-----------------|---------------------------|
| WF-007 | Rows-first: day-grouped entries dominate | B actionable list; D filter bar + toggle | Inter-day dividers keep density scannable | List scrolls; filter bar sticky; scrubber collapses on short histories |
| WF-008 | Grid-first: month density pattern dominates | B day grid; D pager + legend | Blank cells are honest whitespace, never zero-filled | 6-week grid fixed; pager fixed; legend collapses to one line on compact widths |
| WF-009 | Hero-first: entry summary outranks toolbar | A hero; B context + toolbar | Context whitespace separates provenance from actions | Context scrolls under sticky toolbar; sync badge never pushes actions off-screen |
| WF-010 | Results-first: matches outrank controls | B results + controls; D scope/apply row | Empty-result whitespace carries the log-more CTA | Pickers collapse to a chips row when results grow; apply row sticky |

**Component consistency note**: [List Row §7.1] 60-64pt rows shared WF-007/010; destructive [Destructive Button §3.3] pattern identical to WF-024 delete; search [Search Bar §5.4] single pattern app-wide.
