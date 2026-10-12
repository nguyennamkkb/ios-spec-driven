# WF-010 Timeline Entries

**Screen**: `WF-010`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-010 | Timeline Entries | FS-010 | UC-022 | EI-006 | F-039 | Discovery | IMMEDIATE: day-grouped rows; CONTEXTUAL: mood filter chips; SECONDARY: header; RARE: clear-filter control |

## §A. Domain + Sources

- **Domain scope**: G7 history and export browsing root. Reverse-chron day-grouped entry list with mood filtering and search entry, one step down from Home and always returning to it.
- **Source UC**: UC-022 (timeline and search, PRD Product Truth G7). **Source EI**: EI-006 (empty states show the next action, never blank). **Owner function**: F-039 browse timeline.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard keeps history reachable but off the board: the rows themselves win the glance, filters serve hunters second.
- **Wireframe structural interpretation**: Compact header (count plus search plus filter indicator); mood chip strip; day-grouped newest-first rows with 64pt drill targets. Filters apply in place; search opens the companion.
- **EI-006 plus EI-002 Scan Trace**: 1. Focal (day-grouped rows) → 2. Supporting (headers, counts) → 3. Decision (browse or narrow) → 4. Primary action (row drill, chip filter) → 5. Peripheral (clear control, search entry).
- **Wireframe compositional mapping**: List zone realizes steps 1 and 4; header realizes steps 2 and 5; chip strip realizes steps 3 and 4.
- **Screen Value Contract**: Primary value is what-I-logged newest-first. Minimum evidence is day groups with entry rows. Supporting information is counts and mood badges. Deferred information is detail (WF-012) and search (WF-011). Dominant information carrier is a timeline object (day-grouped list).
- **Entry**: WF-005 timeline card; WF-012 return; WF-011 return; Stats badge-filter entry with preselected mood. **Exit**: Row to WF-012; search control to WF-011; filters apply in place; back restores origin scroll and filters.
- **Archetype**: Discovery. **Density**: Medium. **Importance**: Core.

## §B. Divergent Composition Concepts

- **Concept A — Rows-first list (selected)**: Day-grouped rows dominate from the top; chips sit in a slim strip beneath the header; header carries count plus search. Interaction model is tap (rows drill, chips filter) with vertical scroll. Hierarchy is single-focal on entries. Disclosure is immediate for rows, contextual for filters. Navigation is drill-down with state-preserving return. Mental model is archive-centric (my days, newest first).
- **Concept B — Filter-first console**: Mood chips headline as large segmented controls; list compresses beneath; header merges into the chip band. Interaction model is tap-to-narrow with the list as live result. Hierarchy is narrowing-first. Disclosure is simultaneous. Navigation matches Concept A. Mental model is query-centric (slice my history).
- **Concept C — Calendar-dominant hybrid**: Month mini-grid headlines with day dots; rows beneath reflect the selected day; chips compress to a trailing menu. Interaction model is tap day plus scroll rows. Hierarchy is time-navigation-first. Disclosure is immediate for the grid, contextual for rows. Navigation matches Concept A with day scope. Mental model is calendar-centric (pick the day, read it).

## §C. Low-Fi Structural Evidence

- **FS-010 / Concept-A / lowfi**: Checked. Distinctness holds (only day-grouped newest-first list). Neutrality holds. EI fidelity holds (rows win, filters serve, empties carry CTAs). UC fidelity holds (day groups, same-day time order, counts, mood filter, search entry).
- **FS-010 / Concept-B / lowfi**: Checked. Distinctness holds (filter-dominant console exists nowhere else). Neutrality holds. EI fidelity is partial (filters tax every open-ended browser for occasional hunters). UC fidelity holds mechanically.
- **FS-010 / Concept-C / lowfi**: Checked. Distinctness holds (grid-plus-rows hybrid exists nowhere else). Neutrality holds. EI fidelity is partial (grid duplicates the Calendar tab's job one level up). UC fidelity holds mechanically but scope confusion rises.
- **Candidate selection input**: Concepts A and B advance (browse-led versus narrow-led is the genuine discovery question); Concept C archived for duplicating Calendar territory. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Core screen: two mandatory candidates, each with matrix, state sequence, task path, placement, and risks.

- **Prototype-A (Concept A) Function Visibility Matrix**: F-039 day-grouped rows are IMMEDIATE (answer what-did-I-log for browsers and hunters alike; frequency is per review visit, importance is therapy-prep-defining). Mood chips are CONTEXTUAL (power tool meaningless before the list it narrows). Header is SECONDARY (orientation chrome). Clear control is RARE (visible only while filtered).
- **Prototype-A State Sequence**: P0 resolving (row placeholders) → P1 content (day groups newest-first) → P2 narrowing (chip filters in place) or P2d drill (row to WF-012) → P3 return (scroll plus filters preserved). Empty branches: P0 → P1e never-created card with log CTA, or P2 → P2f filter-empty copy with clear control. Failure branch: P0 → P1f message plus retry → P1.
- **Prototype-A Task Path**: Browse path is scroll plus 1 tap to drill; filter path is 1 tap plus clear; search path is 1 tap to WF-011. Delete-with-undo returns from WF-012 with the list updated and an undo affordance. All steps are single-pointer taps; swipe-to-reveal rows carry explicit tap-accessible equivalents beside them. No dead ends: filter-empty clears inline; missing entries redirect to origin.
- **Prototype-A Function Placement + Disclosure Model**: Rows always visible; chips ride a horizontal strip; clear discloses only while filtered; search lives one tap away (never inline, preserving list room).
- **Prototype-A Risks**: Discoverability risk is low (chips plus search labeled). Density risk is medium (long histories) contained by day grouping plus counts. Power-user cost is low (1-tap filter, preserved return state). Accessibility risk is group announcement order, mitigated per §G. Implementation complexity is medium (grouping plus preserved state).
- **Prototype-B (Concept B) Function Visibility Matrix**: Mood chips are IMMEDIATE (narrowing thesis); rows are CONTEXTUAL (live result of the narrow); header merges into the chip band as SECONDARY; clear is CONTEXTUAL (frequent here).
- **Prototype-B State Sequence**: P0 resolving → P1 narrowed-or-all (chip band plus live list) → P2 drill or re-narrow → P3 return. Empty and failure branches mirror Prototype-A with the filter-empty state as the common case.
- **Prototype-B Task Path**: Filter-first path is 1 tap before any reading; browse-all requires releasing the default narrow. Single-pointer throughout with the same swipe-equivalent rule as Prototype-A.
- **Prototype-B Function Placement + Disclosure Model**: Chip band pins under the header; list is the live result surface; clear stays visible.
- **Prototype-B Risks**: Browser tax is high (every open-ended visit pays a narrowing decision first); filter-empty frequency rises; all other risks match Prototype-A.
- **Cross-links**: Rows target WF-012; search targets WF-011; returns arrive from WF-012 and WF-011; entry arrives from WF-005. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are zero-cost browsing (most visits are open-ended: therapy prep, reminiscing) and hunter support without browser tax. Weakness is one extra tap for hunters versus a filter-first layout.
- **Prototype-B critique**: Strengths are fastest narrowing for hunters. Weaknesses are the browser tax on every visit and duplicated Stats badge-filter entry.
- **Remove 30% Stress Test**: Attempted removal of the chip strip and the header count from Prototype-A. Result: chips stay (hunter path needs in-place narrowing) and the count stays (orientation for long histories). What improves is row room; what regresses is hunter speed and orientation, so both stay — instead the clear control compresses into the active chip.
- **Power User Stress Test**: Hunters filter in 1 tap with preserved return state; browsers scroll with day-group anchors; search power users hop to WF-011 in 1 tap with the mood scope carried. Neither candidate buries repetition; Prototype-A additionally costs browsers nothing.
- **Comparison table**: Browse cost favors A; narrow speed slightly favors B; empty-state clarity ties; return-state preservation ties; Calendar duplication risk favors A.
- **Recommendation**: Approve Prototype-A.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus two prototype state evidences with matrices (§D) plus stress tests and comparison (§E).
- **Decision**: Approve Prototype-A, allocate WF-010.
- **Research law citations**: Cowan 2001 (day groups chunk long histories into about-four visible groups, justifying grouping over flat lists); Hick-Hyman law (four mood chips plus clear bound the narrowing set); Fitts law (64pt rows plus 44pt chips keep drill and filter targets near the thumb); Gestalt common region (day headers bound their rows; uniform chips group as one narrowing tool); Doherty Threshold (row placeholders reserve the sub-400ms perception budget); WCAG contrast and announcement discipline; Apple HIG (44pt floors, search as explicit control, swipe rows paired with tap equivalents).
- **No silent override**: Rows-first composition realizes EI-006 exactly (actionable empties, never blank).

## §G. Approved Wireframes

Screen value sentence: Timeline renders every logged day newest-first with in-place narrowing and one-tap search and detail.
Primary meaning and action: Meaning is what I logged; action is drill, filter, or search.
Minimum evidence visible now: Header count plus search plus chips plus day-grouped rows.
Supporting and deferred information: Supporting is counts, badges, and filter state; deferred is detail (WF-012) and search indispensables (WF-011).
Dominant information carrier: Timeline object (day-grouped list).
Grouping map and relationship type: Day headers bound their rows by common region; rows group by proximity within the day in time order; chips group by similarity as one narrowing tool; header separates by distance as orientation chrome.
Container inventory with justification: No cards; rows justify per _common-components.md §7.1 with full-row tap areas; day headers are static text (no container); chips justify per §10.3; a card per entry would be decorative nesting at list scale.
Open-space role: Open space separates day groups so time boundaries read without lines everywhere, and cushions 64pt rows against drill mistaps.
Overload / long-content strategy: Day grouping plus lazy rows absorb long histories; counts orient position; filter narrows in place; Dynamic Type growth to 200% wraps row text with drill targets intact.
Empty-state value and next action: Never-created card ("No entries yet, log your first mood") with log CTA carries empty value; filter-empty copy ("No Great entries") with clear control carries narrow value.
Visual Hierarchy #1 → #4 (eye-priority order): #1 day-grouped entry rows; #2 mood filter chips; #3 header count with search; #4 clear-filter control (when active).
Content Zones Map (A/B/C/D): Discovery archetype — Zone A hero (header count); Zone B engagement (chips plus search); Zone C discovery (day-grouped rows); Zone D utility (back plus preserved-state return).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navBar §1] Timeline back |
|  [Component:headerRow §7.1] count    |
|   + [Component:searchBtn §5.4]       |
|  [Component:chipStrip §10.3] moods   |
|  [Component:dayHeader] Tue Oct 7     |
|  [Component:entryRow §7.1] (xN)      |
|  [Component:dayHeader] Mon Oct 6     |
|  [Component:entryRow §7.1] (xN)      |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: navBar per §1 Nav Bar (standard variant); headerRow and entryRow per §7.1 List Row; searchBtn per §5.4 Search Bar; chipStrip per §10.3 Tag/Chip.
Layout variants (≥1 for Medium/Dense): Medium ships a default plus a compact variant (single-line rows with badges trailing) plus a 200% Dynamic Type variant (rows wrap to two lines, chips scroll horizontally, headers pin).
State matrix (7 states): First Visit with zero entries shows the never-created card with log CTA; Returning shows groups with preserved scroll and filters; Loading shows row placeholders; Error shows the message plus retry; Empty shows never-created or filter-empty variants with live next actions; Success shows populated groups with counts; Disabled is not applicable for browsing and renders as content (no permission gates history).
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); rows are 64pt; chips pad to 44pt; search is 48pt; clear pads to 44pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Chips plus search sit upper-mid within reach; rows fill the scroll band; the header pins with no top action needing a fallback (back is system-provided and large).
Meaning-group cap: Four groups maximum (header, chips, current day, trailing days) within the Cowan limit; older days disclose on scroll, never as new groups.
Link/CTA discipline: The single app-wide link color appears only on the search control, active chip affordance, clear control, and row drill accessories; never on day headers or counts.
Entry / Exit points: Entry is WF-005 card, WF-012 return, WF-011 return, Stats badge-filter entry; exits are WF-012 (row drill), WF-011 (search), and back with preserved state.
Cross-references: Source UC UC-022; Source EI EI-006; Owner function F-039.
a11y notes: VoiceOver announces day headers as group labels with row position ("Row 2 of 5, Tuesday") per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with intact drill targets; Reduce Motion uses fades for filter changes per §1.4.
Reactions: Chip filter pairs [Haptic §3.0 Selection] with [Transition §4.6 Cross-dissolve]; row drill pairs [Haptic §3.1 Light] with [Transition §4.4 Slide]; failures pair [Inline Error §2.3] with [Recovery §5.2 Retry button]; delete-undo arrivals pair [Snackbar §2.2] with [Recovery §5.1 Undo toast].
