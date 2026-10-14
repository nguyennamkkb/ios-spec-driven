# WF-010 Trends — wireframe (mirrors `feature-screens/FS-010-trends.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: History & Calendar · **Owner FS**: `FS-010` · **Source UC**: `UC-006` · **Source EI**: `EI-002` · **Owner F**: `F-021`, `F-022`
- **Archetype**: Consumption · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the average/volatility shape dominates; range control and streak readout support. Wireframe interpretation: chart-first analysis — shape hero, period switcher fixed, reward tail last.
- **Scan Trace**: 1. Focal (shape) → 2. Supporting (range position) → 3. Decision (change range vs drill to month) → 4. Primary action (range switch) → 5. Peripheral (streak link).
- **Screen Value Contract**: primary value = the period's shape understood; minimum evidence = average line + volatility band; supporting = streak readout; deferred = letters, day repair; carrier = chart shape.
- **Entry/Exit**: History switcher / `WF-008` / `WF-011` in (param: range); `WF-008` month out; tabs out.

## §B. Divergent Composition Concepts

- **Concept-A / shape-first chart (chosen)**: large shape area, fixed range control, streak tail. Axes: composition visualization-first; hierarchy shape-dominant; carrier chart; mental model outcome-centric.
- **Concept-B / stat-table first**: averages, deviations, streaks as rows with mini-bars. Axes: composition tabular; hierarchy numeral-first; carrier table.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-002` glanceable pattern, numerals subordinate) · UC fidelity (`UC-006` average, volatility, streak all placed).
- Concept-B checked; fidelity risk: table reading contradicts the glance promise (weaker `EI-002`).
- Candidate selection input: Concept-A advances (winner; chart interaction is state-light but range switching justifies a single prototype); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, range-switch interaction).
- Function Visibility Matrix: `F-021` review shape = `IMMEDIATE`; `F-022` switch range = `CONTEXTUAL` (period precedes shape, control quiets after).
- State sequence: P0 default range shape → P1 range switch (recompute, position held) → P2 drill to `WF-008` via streak row.
- Task path: tap segment (1 tap); tap streak row (1 tap). No gestures. Dead ends: none (recompute failure keeps previous range).
- Function placement: range control fixed (charts never jump position); shape always visible.
- Risks: recompute jank on large histories (mitigated: skeleton + previous-range hold); sparse-range emptiness (mitigated: scaffold + widen-range guidance).
- Navigation targets: `WF-008` (allocated).

## §E. Prototype Comparison

- Concept-A: strengths = glanceable shape, stable control position; weakness = none structural.
- Remove 30%: removing the streak tail regresses reward linkage cheaply kept — kept; removing per-point values (nearest-snap instead) improves glanceability — adopted.
- Power User: range switching stays 1 tap; no burial.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Gestalt similarity (shape reads as one object) + Doherty Threshold (recompute reserves skeleton state) + WCAG SC 1.4.1 (shape paired with table equivalent for VoiceOver, never color-alone). No user override.

## §G. Approved Wireframes

- Screen value sentence: The period's shape, stable controls, honest sparsity.
- Primary meaning and action: See how the period went; change range; visit the month.
- Minimum evidence visible now: average shape with volatility band.
- Supporting and deferred information: streak readout supports; letters and repair deferred to their surfaces.
- Dominant information carrier: chart shape.
- Grouping map and relationship type: analysis stack — range (period) above shape (answer) above streak (reward); period-scopes-answer relationship.
- Container inventory with justification: no cards (chart needs full width; the control uses position, not a container, for stability).
- Open-space role: chart breathing room preserves shape reading; control separation prevents position jumps.
- Overload / long-content strategy: sparse ranges show the scaffold variant (never blank axes); AX5 keeps single-column shape.
- Empty-state value and next action: fewer than 3 sealed days → scaffold with logging CTA + widen-range guidance (filter-empty vs never-created distinguished); empty-state illustration `AST-001` shown beside the CTA.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 shape → #2 range control → #3 streak readout → #4 tabs.
- Content Zones Map (A/B/C/D): A Hero Media (shape) · B Key Info + CTA (range + streak) · C Detailed Content (point values via snap) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | [week|month]     |  [Component:Segmented Control]
  |  /\  shape       |  [Component:Line Chart §15]
  |_/--\_ band       |
  | streak row       |  [Component:List Row §7.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Charts §15 (Line Chart).
- Layout variants (≥1 for Medium/Dense): Medium ships standard + sparse-scaffold + AX5 (single column held).
- 7 States: First Visit shows default-range shape (or scaffold when sparse); Returning restores last range; Error keeps previous range with inline retry; Loading shows skeleton charts matching layout; Empty shows scaffold with logging CTA; Success = range switched / month opened; Disabled = future ranges unavailable (marked, explained).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: charts exposed as data tables to VoiceOver with snap values announced (§1.1); Dynamic Type to 200% single-column (§1.2); contrast 4.5:1 labels, 3:1 large shape accents, never color-alone (§1.3); segments 44pt, streak row 44pt (§1.8).
- Entry / Exit points: switcher/`WF-008`/`WF-011` in; `WF-008`/tabs out (matches FS §2).
- Cross-references: Source UC `UC-006` · Source EI `EI-002` · Owner F `F-021`, `F-022` (FR cite back-filled at Stage 6).
- Touch-target row: segments 44pt; points 44pt via snap; streak row 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: range control upper (stable position beats reach — deliberate exception recorded); streak row above tab bar in reach.
- Meaning-group cap: 3 groups (period, answer, reward), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on streak row only (navigation behavior); shape uses data hues, never link color.
