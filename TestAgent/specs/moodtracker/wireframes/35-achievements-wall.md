# Wireframe — WF-035 Achievements Wall

**Screen**: `WF-035`
**Owner FS**: `FS-035` Achievements Wall | **Source UC**: UC-028 | **Source EI**: EI-005 | **Owner F**: F-048 | **Archetype**: Discovery | **Importance**: Supporting | **Density**: Medium | **Group**: g9

## §A. Domain + Sources

Domain scope: G9 Motivation System — collectible badge wall: unlocked count header, 22-badge grid in unlocked and locked treatments, family filter row.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-035 | Achievements Wall | FS-035 | UC-028 | EI-005 | F-048 | Discovery | IMMEDIATE: badge grid; CONTEXTUAL: progress header; SECONDARY: filter row |

**Selected direction First Glance (from Design_Direction)**: streak and progress persist as ambient proof and never alarm.
**Wireframe structural interpretation**: the badge collection itself wins first glance as inviting objects; the unlocked count frames quietly above; family filters narrow beneath; locked badges read as next goals with progress hints, never as deficits.

**EI-005 Scan Trace**: 1. Focal (badge grid) → 2. Supporting (unlocked count) → 3. Decision (which badge to open or chase) → 4. Primary action (badge cell tap) → 5. Peripheral (family filter).
**Wireframe compositional mapping**: Zone A carries the hero count line; Zone B carries engagement (grid taps); Zone C carries discovery (family filters plus locked-badge hints); Zone D carries utility navigation.

**Screen Value Contract**: primary value is earned-versus-next proof across 22 badges; minimum evidence is the grid with unlocked states plus the count line; supporting information is family filters; deferred information is per-badge criteria on WF-036. Dominant carrier is the collectible grid object.

Entry: from the More tab via achievements row; from Home via badge celebration control with badge param. Exit: badge tap opens WF-036 with badge param; back returns to origin.

## §B. Divergent Composition Concepts

Concept A — Wall-first collection (composition: slim count header, full badge grid, filter row beneath; interaction: tap cell to drill, tap filter to narrow, pull to refresh; hierarchy: objects first, score second, lens third; disclosure: locked progress hints inline on locked cells; navigation: drill to WF-036; mental model: object-centric collection). Newly earned badges flip treatment within one refresh.

Concept B — Score-first trophy room (composition: large progress ring hero with count, grid below in compact form, filters above grid; hierarchy: score first, objects second; disclosure: criteria preview per cell; navigation: same drill; mental model: outcome-centric scoreboard). Differs from A on hierarchy (ring first vs wall first), carrier (ring numeral vs badge objects), and locked framing (score gap vs inviting next goal).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on object-first hierarchy; neutral; EI-005 fidelity holds (ambient collection, locked as invitation); UC-028 fidelity holds (wall, count, filter, drill placed). Pass.

Concept B check: structurally distinct (ring hero vs wall); neutral; EI-005 fidelity weak (ring celebrates score over objects; locked badges read as missing score); UC fidelity holds but tone fails the ambient-proof thesis. Pass with fidelity failure recorded.

Candidate selection input: prototype Concept A; Concept B loses because score-first reading converts next goals into gaps, which the wall exists to avoid.

## §D. Functional Prototype Sprint

Prototype: FS-035 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here family filtering plus pull-to-refresh plus dual badge treatments plus celebration-entry make the wall state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| View achievement wall (F-048) grid | IMMEDIATE | high | high | wall zone | the collection itself answers the screen |
| Progress header count | CONTEXTUAL | medium | medium | above grid | frames the wall once it has the eye |
| Filter wall by family | SECONDARY | medium | medium | beneath grid | narrows by streak, volume, exploration after full view |
| Refresh wall | PROGRESSIVE | low | medium | pull or appear | flips newly earned badges within one refresh |

State Sequence: P0 entry from More or celebration → P1 Loading (skeletons over header ring and grid) → P2 Success content (header plus grid plus filters) → P3 filter tap re-renders instantly with [Haptic §3.0 Selection] → P4 badge tap drills to WF-036 immediately → P5 appear or pull refreshes counts and treatments. Load failure shows the retry card with [Recovery §5.2 Retry button].

Task Path: browse path is zero taps (wall on appear); filter path is 1 tap; drill path is 1 cell tap. All steps are single-pointer taps; pull-to-refresh pairs with an explicit refresh affordance (single-pointer equivalent per WCAG SC 2.5.1). No dead ends.

Function Placement + Disclosure Model: grid stays visible; header stays contextual; filters stay secondary; refresh stays progressive; criteria detail defers to WF-036; no extra screen needed.

Risks: 22-cell density on compact width (mitigated by 44pt-minimum cells with vertical scroll); locked-treatment confusion (mitigated by distinct unlocked versus locked treatments plus progress hints); celebration-entry context loss (mitigated by landing on the earned badge position).

## §E. Prototype Comparison

Concept A critique: strengths are inviting objects with quiet framing; weakness is grid length, handled by scroll. Concept B critique: strengths are fast score read; weaknesses are deficit framing and demoted objects.

Remove 30% stress test: removed the progress ring visual (kept the count as a text line) and the per-cell criteria preview (kept on WF-036); grid plus count plus filters remain. Result: collection intact with less chrome; ring ornament deferred without losing proof.

Power User stress test: repeat visits land on the refreshed wall in one appear; filter switching is one tap with instant re-render; drill-to-detail-to-back preserves filter state. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Object dominance | grid first | ring first |
| Locked framing | invitation | score gap |
| Drill cost | 1 tap | 1 tap |

Recommendation: Concept A wins; allocated as WF-035.

Seven-state coverage: First Visit shows the wall with a one-line orientation; Returning restores the last family filter; Error shows the retry card; Loading shows header plus grid skeletons; Empty never applies structurally (locked badges render as the collection-to-come); Success is the full wall; Disabled covers no interactive gating beyond loading (stated).

## §F. UX Direction Gate

Decision: Approve Concept A as WF-035. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt similarity (unlocked versus locked treatments consistent per state); Cowan cap (3 groups: header, grid, filters); Hick's law (three family filters, one drill action per cell); Fitts's law (cells and filters 44pt minimum); WCAG touch and contrast floors; Apple HIG grid minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-035 shows 22 badges as an inviting wall with a quiet count line and family filters, locked badges reading as next goals.
Primary meaning and action: earned-versus-next proof is the meaning; the badge cell tap is the action.
Minimum evidence visible now: badge grid with unlocked states plus the unlocked count line.
Supporting and deferred information: supporting is family filters; deferred is per-badge criteria and dates on WF-036.
Dominant information carrier: collectible grid object.
Grouping map and relationship type: badge cells group by proximity into one wall; unlocked versus locked treatments group by similarity into two readable sets; header frames by common region; filters attach beneath by connectedness as the lens.
Container inventory with justification: one container for the badge wall (semantic boundary of the collection) plus one row container for filters (interaction boundary of the lens); header unboxed as framing text; no nesting.
Open-space role: space between header and grid lets the count frame without competing; space before filters marks objects-versus-lens.
Overload / long-content strategy: Medium density scrolls the grid vertically; filters ride beneath the header zone; Dynamic Type growth expands hint lines without overlap.
Empty-state value and next action: no structural empty state — locked badges with progress hints are the collection-to-come; the next action is opening any badge.
Visual Hierarchy #1 → #4 (eye-priority order): #1 badge grid; #2 unlocked count line; #3 locked-badge progress hints; #4 family filter row.
Content Zones Map (A/B/C/D): Discovery archetype — Zone A Hero (count line); Zone B Engagement (grid taps); Zone C Discovery (family filters plus locked hints); Zone D Utility (navigation).
ASCII layout with component references: top bar [Component:navBar §1]; count header with ring [Component:progressRing §12.3]; badge grid cells [Component:tag §10.3]; filter controls [Component:checkbox §9.2]; skeletons [Component:skeleton §12.4]; pull-to-refresh affordance [Component:pullToRefresh §7.3].
Component list citing _common-components.md §X.Y: navBar §1, progressRing §12.3, tag §10.3, checkbox §9.2, skeleton §12.4, pullToRefresh §7.3.
Layout variants (≥1 for Medium/Dense): compact 375pt uses a 3-column grid with vertical scroll; regular width uses 4 columns; Dynamic Type 200% keeps cells tappable with hints wrapping.
State matrix (7 states): First Visit — wall plus orientation; Returning — last filter kept; Error — retry card; Loading — header plus grid skeletons; Empty — none structurally, locked-as-coming (stated); Success — full wall; Disabled — none beyond loading (stated).
Touch-target row: badge cells 44pt minimum; filter controls 44pt minimum; header read-only with adjacent 44pt controls as minima; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: grid center-screen for thumb reach; filters in the reachable band beneath the header; drill target is the cell itself, no top-only action.
Meaning-group cap: 3 groups (header, grid, filters) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on retry with consistent behavior; badge states differ by treatment plus label, never by color alone.
a11y notes: badge cells carry labels announcing earned state and name per _app-wide-patterns.md §1.1; Dynamic Type to 200% with wrapping hints per §1.2; text contrast 4.5:1 and graphic contrast 3:1 per §1.3; all tappables at 44pt minimum per §1.8.
Entry / Exit points: entry from the More tab and Home celebration; exit to WF-036 on cell tap, back to origin otherwise.
Cross-references: Source UC UC-028; Source EI EI-005; Owner F F-048.
