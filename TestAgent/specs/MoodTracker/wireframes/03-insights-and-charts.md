# 03 — Insights and Charts

> Part of: Wireframes (master: ../Wireframes.md)
> **Design System**: FUNCTIONAL_MINIMALISM
> Source UC: PRD.md §5 (UC-010..UC-014 + GF-003) | Source FR: `functional-requirements/03-insights-and-charts.md` (FR-010..FR-014)
> Source FS: FS-011, FS-012, FS-013, FS-014, FS-015 | Source EI: EI-005

## §A. Domain + Sources

**Domain scope**: Correlation-first charts where the sentence leads and the plot proves — trend, mix, energy linkage, tag ranking, weekly verdict.
**Source UC**: UC-010..UC-014. **Source FS**: FS-011..FS-015.
**Selected direction First Glance**: Patterns surface as readable answers first, explorable charts second.
**Wireframe structural interpretation**: Every chart screen opens with a takeaway sentence in the hero zone; the plot sits below as inspectable evidence; guards replace plots on thin data.
**EI Scan Trace**: 1. Focal (takeaway sentence) → 2. Supporting (chart) → 3. Decision (range/drill) → 4. Primary action (scrub/drill/share) → 5. Peripheral (method, footnote).
**Screen Value Contracts**:
- FS-011: trajectory answered in one sentence; minimum evidence = banner + line; supporting = range; deferred = per-day detail (scrub-gated).
- FS-012: dominance named; minimum evidence = sentence + bars; supporting = range; deferred = history drill.
- FS-013: linkage stated with counted basis; minimum evidence = sentence + scatter; supporting = outliers; deferred = coverage lecture.
- FS-014: movers ranked honestly; minimum evidence = two findings + list; supporting = flags; deferred = method.
- FS-015: the week closed as verdict; minimum evidence = header + cards; supporting = archive; deferred = auto-sharing (forbidden).
**Entry/exit**: Insights tab root FS-011; drills to FS-012/013/014; report FS-015 via notification/shelf; day drills → FS-009.

---

## §B. Divergent Composition Concepts

### FS-011 / Concept-A / lowfi — Sentence-first dashboard
- composition: takeaway banner → range chips → trend card → drill cards
- interaction model: tap + scrub
- hierarchy: single focal (the sentence)
- disclosure: progressive (day detail via scrub only)
- navigation: tab root section
- mental model: outcome-centric (answer, then proof)

### FS-011 / Concept-B / lowfi — Chart-first dashboard
- composition: full-width trend hero → caption sentence → range + drills below
- interaction model: tap + scrub
- hierarchy: single focal (the line)
- disclosure: immediate (everything plotted at once)
- navigation: tab root section
- mental model: object-centric (the data as object)

### FS-011 / Concept-C / lowfi — Question-led dashboard (What changed? Why? What's next?)
- composition: three question cards each with mini-answer + drill link
- interaction model: tap drills
- hierarchy: comparison (three questions side by side in time)
- disclosure: progressive (each card expands)
- navigation: tab root section
- mental model: guided (questions lead)

### FS-013 / Concept-A / lowfi — Sentence + scatter
- composition: linkage sentence → scatter card → coverage footnote
- interaction model: tap outliers
- hierarchy: single focal (sentence); disclosure: progressive; navigation: drill screen; mental model: outcome-centric

### FS-013 / Concept-B / lowfi — Quadrant canvas (low/high energy × low/high mood)
- composition: 2×2 quadrant with day dots + quadrant labels
- interaction model: tap quadrant to filter
- hierarchy: comparison (four quadrants); disclosure: immediate; navigation: drill screen; mental model: spatial

### FS-014 / Concept-A / lowfi — Findings + ranked rows
- composition: two finding lines → ranked tag rows with delta + count + flags
- interaction model: tap rows to prefiltered history
- hierarchy: single focal (findings); disclosure: immediate; navigation: drill screen; mental model: outcome-centric

### FS-014 / Concept-B / lowfi — Impact bars (bidirectional bar chart, negative left / positive right)
- composition: diverging bars centered on zero baseline
- interaction model: tap bars
- hierarchy: comparison (left vs right); disclosure: immediate; navigation: drill screen; mental model: spatial

### FS-012 — Commodity: skip with justification
Ranked share bars with a dominant-emotion sentence follow the FS-011 sentence-first pattern 1:1; no independent structural question exists. Inherits FS-011 evidence.
### FS-015 — Commodity: skip with justification
Verdict header + two day cards + archive is the FS-011 pattern applied to a week object; share uses the system sheet. No independent structural question; inherits FS-011 evidence.

---

## §C. Low-Fi Structural Evidence

| Concept | Distinctness | Neutrality | EI/UC fidelity | Result |
|---------|--------------|-------------|----------------|--------|
| FS-011 / Concept-A / lowfi | distinct sentence-first | neutral | EI-005 answer-first | complete |
| FS-011 / Concept-B / lowfi | distinct chart-first | neutral | EI-005 inverted: decode-before-knowing | complete |
| FS-011 / Concept-C / lowfi | distinct question-led | neutral | EI-005 split across 3 competing focals | complete |
| FS-013 / Concept-A / lowfi | distinct sentence+scatter | neutral | EI-005 counted basis first | complete |
| FS-013 / Concept-B / lowfi | distinct quadrants | neutral | EI-005 bucketed; small-n quadrants mislead | complete |
| FS-014 / Concept-A / lowfi | distinct findings+rows | neutral | EI-005 ranked answers | complete |
| FS-014 / Concept-B / lowfi | distinct diverging bars | neutral | EI-005 visual-first; flags unreadable on bars | complete |

---

## §D. Functional Prototype Sprint

### FS-011 / Prototype-A / P0 — Sentence-first (from Concept-A)
**Function Visibility Matrix**:
| Function | Class | Frequency | Importance | Context | Reason |
|----------|-------|-----------|------------|---------|--------|
| Takeaway banner | `IMMEDIATE` | daily | critical | always | how am I trending |
| Trend card + scrub | `CONTEXTUAL` | daily | high | always | proof behind sentence |
| Range chips | `CONTEXTUAL` | often | high | always | reframes the question |
| Drill cards | `SECONDARY` | occasional | medium | always | routes to mix/energy/tags |
| Method glyph | `SECONDARY` | rare | low | on tap | methodology |
**State sequence**: P0 entry (banner + line) → P1 range switch (banner rewrites) → P2 scrub (readout + day link) → P3 drill to WF-012/013/014.
**Task path**: read = 0 taps; reframe = 1 tap; inspect = drag; no dead ends.
**Function placement/disclosure**: scrub-gated day detail; drills as cards not tabs.
**Risks**: sentence-generation correctness (template + counted basis); 90-day compute budget; VO table exposure.

### FS-011 / Prototype-B / P0 — Chart-first (from Concept-B)
**Function Visibility Matrix**: chart `IMMEDIATE`; caption `CONTEXTUAL`; range `CONTEXTUAL`; drills `SECONDARY`.
**State sequence**: P0 entry (line dominates) → P1 decode axes → P2 scrub → P3 drill.
**Task path**: +1 cognitive step (decode before knowing) on every visit.
**Function placement/disclosure**: caption below chart fights for attention.
**Risks**: low-data weeks show dramatic-looking noise lines; newcomers bounce.

### FS-013 / Prototype-A / P0 — Sentence + scatter (from Concept-A; single candidate — scatter is the only honest small-n carrier; quadrants rejected at §C)
**Function Visibility Matrix**: sentence `IMMEDIATE`; scatter `CONTEXTUAL`; outliers `PROGRESSIVE`; footnote `SECONDARY`.
**State sequence**: P0 (sentence + points) → P1 outlier tap → P2 FS-009.
### FS-014 / Prototype-A / P0 — Findings + rows (from Concept-A; single candidate — flags need rows, not bars)
**Function Visibility Matrix**: findings `IMMEDIATE`; rows `CONTEXTUAL`; flags `CONTEXTUAL`; sort `SECONDARY`; footnote `SECONDARY`.
**State sequence**: P0 (findings + ranking) → P1 row tap → P2 prefiltered FS-007.

---

## §E. Prototype Comparison

| Candidate | Strengths | Weaknesses | Placement/discoverability | Density/a11y/power-user risk |
|-----------|-----------|------------|---------------------------|------------------------------|
| FS-011 A | answer in 0 taps; honest gaps | sentence templates to maintain | banner unmissable | low risk |
| FS-011 B | visual richness | decode tax; noise looks dramatic | caption fights chart | newcomer + thin-data risk |
| FS-013 A | counted basis; tappable outliers | scatter illegible under 8 points (guarded) | sentence first | low risk with guard |
| FS-014 A | flags legible; rows tappable | longer list | findings first | low risk |

**Remove 30% result**: FS-011 A without drill cards still answers + proves (kept: drills are the onward journey to mix/energy/tags). FS-013 A without footnote loses the honesty mechanism (kept). FS-014 A without sort control still ranks (kept: analysts need it, cost is one row).
**Power User result**: Range switching + scrub + drills keep 90-day inspection to ~4 taps; chart-first adds a decode step per visit — rejected.
**Recommendation**: FS-011 A, FS-013 A, FS-014 A; FS-012/FS-015 inherit.

---

## §F. UX Direction Gate

**Decision: Approve**.
- concept rationale: Sentence-first across all five chart screens is one structural decision, not five; rejected chart-first/question-led/quadrants/bars on decode-tax and honesty grounds.
- Low-Fi evidence: 7 doc concepts checked complete (§C).
- Prototype evidence: 4 candidates with matrices + sequences (§D).
- Remove 30%: drills/footnote/sort kept with cause.
- Power User: 4-tap inspection path, no buried controls.
- Dimensions: GF-003 curiosity→takeaway intact; First Glance answers-first; Scan sentence→chart→decision→action→method; efficiency (read 0 taps); disclosure (scrub/progressive); a11y (VO data tables per _app-wide-patterns §1.1, hue never alone); ethics (no invented signal on thin data — guards everywhere).
- Mobile ergonomics: ≥44pt points; landscape widens plots per _app-wide-patterns §2.4.
No USER OVERRIDE. WF allocation authorized.

---

## §G. Approved Wireframes

### WF-011 — Trend Dashboard (FS-011; Source EI: EI-005; Source UC: UC-010; Source FR: FR-010)
- Archetype: Discovery. Density: Medium.
- Visual Hierarchy: #1 takeaway banner → #2 trend card → #3 range chips → #4 drill cards.
- Content Zones (Discovery): A hero = banner; B engagement = chart; C discovery = drills; D utility = range.
- ASCII layout:
```
+[NavBar §1: Insights]---------------+
| Steadier than last week — 5/7 days |
| [7d|30d|90d]  logged-days only (o) |
| +--trend card [ChartCard §4.1]---+ |
| |  /\  gaps on missing days      | |
| +--------------------------------+ |
| [mix →][energy →][tags →]          |
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1 large title], [Standard Card §4.1], [Tag/Chip §10.3] chips, [Tab Bar §2].
- Layout Variants: landscape full-width plot with frozen banner; AX5 stacks drills vertically.
- 7 States: First Visit (helper), Returning (banner+line), Error (card retry), Default, Loading (shimmer), Empty (starter CTA under 5), Disabled (N/A).
- a11y: chart exposes data table §1.1; takeaway is heading; §1.8 scrub targets 44pt.
- Entry/Exit: tab root; drills → WF-012/013/014; scrub link → WF-009.

### WF-012 — Emotion Distribution (FS-012; Source EI: EI-005; Source UC: UC-011; Source FR: FR-011)
- Archetype: Discovery. Density: Light.
- Visual Hierarchy: #1 mix sentence → #2 share bars → #3 range → #4 footnote.
- Content Zones: A sentence; B bars; D range/footnote.
- ASCII layout:
```
+[NavBar §1: < back Mix]-------------+
| Calm led your month — 12 of 30     |
| (g) Calm    ████████ 12            |
| (g) Happy   █████ 8  [rows 52]     |
| ... 5 rows, hollow when zero       |
+------------------------------------+
```
- Components: [NavBar §1 standard], [List Row §7.1] bars.
- Layout Variants: AX5 bars stack count below label.
- 7 States: First Visit/Returning (sentence+bars), Error (retry), Default, Loading, Empty (guard CTA), Disabled N/A.
- a11y: bars announce emotion+share+count §1.1.
- Entry/Exit: drill from WF-011; row → filtered WF-007; Back restores range.

### WF-013 — Energy Correlation (FS-013; Source EI: EI-005; Source UC: UC-012; Source FR: FR-012)
- Archetype: Discovery. Density: Medium.
- Visual Hierarchy: #1 linkage sentence → #2 scatter → #3 outliers → #4 footnote.
- Content Zones: A sentence; B plot; D footnote.
- ASCII layout:
```
+[NavBar §1: < back Energy]----------+
| High-energy days lean Happy — 8/10 |
| +--scatter [ChartCard §4.1]------+ |
| |  ·   ·  (o) ← outlier tappable | |
| 72% of entries include energy      |
+------------------------------------+
```
- Components: [NavBar §1 standard], [Standard Card §4.1].
- Layout Variants: landscape widens plot.
- 7 States: First Visit/Returning, Error (retry), Default, Loading, Empty (nudge CTA under 5), Disabled N/A.
- a11y: outliers list alternative in VO table §1.1; 44pt outlier hits §1.8.
- Entry/Exit: drill from WF-011; outlier → WF-009; Back → WF-011.

### WF-014 — Tag Correlation (FS-014; Source EI: EI-005; Source UC: UC-013; Source FR: FR-013)
- Archetype: Discovery. Density: Medium.
- Visual Hierarchy: #1 findings → #2 ranked rows → #3 sort → #4 footnote.
- Content Zones: A findings; B rows; D sort/footnote.
- ASCII layout:
```
+[NavBar §1: < back Tags]------------+
| ↑ morning walk +0.6 (14)           |
| ↓ late coffee −0.8 (9)             |
| walk +0.6 · 14   [low-conf flags]  |
| coffee −0.8 · 9  [rows 56 →]       |
+------------------------------------+
```
- Components: [NavBar §1 standard], [List Row §7.1].
- Layout Variants: AX5 wraps delta below tag name.
- 7 States: First Visit/Returning, Error (retry, last good kept), Default, Loading, Empty (guard CTA), Disabled N/A.
- a11y: flags announced as text §1.1; rows 56pt §1.8.
- Entry/Exit: drill from WF-011; row → prefiltered WF-007; Back → WF-011.

### WF-015 — Weekly Report (FS-015; Source EI: EI-005; Source UC: UC-014; Source FR: FR-014)
- Archetype: Consumption. Density: Medium.
- Visual Hierarchy: #1 verdict header → #2 day cards → #3 share → #4 archive.
- Content Zones: A header; B cards; (C/D unused).
- ASCII layout:
```
+[NavBar §1: Week 40]----[share 44]-+
| Oct 5–11 · Calm avg · 6/7 days     |
| [Best: Sat Calm →] [Worst: Tue →]  |
| Past weeks: W39 W38 W37 ...        |
+--[TabBar §2]-----------------------+
```
- Components: [NavBar §1], [Standard Card §4.1], [Icon Button §3.4] share.
- Layout Variants: shortfall variant replaces verdict with note + log CTA.
- 7 States: First Visit (first report onboarding line), Returning, Error (retry, previous kept), Default, Loading (Monday compute), Empty (shortfall note), Disabled N/A.
- a11y: verdict is heading; share labeled §1.1.
- Entry/Exit: notification/shelf; cards → WF-009; share sheet; archive swaps inline.

**Screen value budget, grouping & overload (per-WF, recorded 2026-10-05):**

| WF | Value contract (what the budget protects) | Grouping / containers | Open-space role | Empty / overload strategy |
|----|-------------------------------------------|----------------------|-----------------|---------------------------|
| WF-011 | Banner-first: takeaway sentence outranks chart chrome | A hero banner; B chart; C drills; D range | Banner whitespace separates answer from exploration | Drills paginate below fold; range chips sticky; thin-data shows log-more CTA |
| WF-012 | Sentence-first: mix sentence outranks bars | A sentence; B bars; D range/footnote | Sentence whitespace frames the verdict | Bars scroll; footnote collapses; hollow rows for zero-count emotions |
| WF-013 | Sentence-first: linkage sentence outranks scatter | A sentence; B plot; D footnote | Plot whitespace keeps outliers readable | Outlier list sits below fold; VO table alternative always present |
| WF-014 | Findings-first: ranked impacts outrank sort controls | A findings; B rows; D sort/footnote | Row whitespace separates ranked impacts | Ranked rows scroll; sort row sticky; low-confidence flags stay inline |
| WF-015 | Verdict-first: week verdict outranks day cards | A header; B cards; C/D unused | Header whitespace marks the week boundary | Day cards scroll; archive swaps inline; share stays secondary |

**Component consistency note**: Sentence-first header pattern and [Standard Card §4.1] chart containers identical across WF-011/012/013/014; drill rows reuse [List Row §7.1] from domain 02.
