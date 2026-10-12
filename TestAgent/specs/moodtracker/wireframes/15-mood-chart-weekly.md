# WF-015 — Mood Chart Weekly

**Screen**: `WF-015`

Trace: FS-015 | UC-008 | EI-004 | F-010 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights single-week review. Source UC: UC-008 (weekly line-bar review with pager). Source FS: FS-015. Source EI: EI-004 (verdict-first reading). Owner function: F-010 Review weekly chart.

Selected direction First Glance: Stats verdict dominates, charts are evidence below. Structural interpretation for this screen: the weekly shape is the focal object, the pager is the travel frame, and the day list is the accessible mirror.

Scan Trace mapping: 1. Focal = weekly line-bar chart; 2. Supporting = week label plus logged-days caption; 3. Decision = page or switch encoding; 4. Primary action = page to adjacent week; 5. Peripheral = line-bar toggle.

Screen Value Contract: primary value is spotting a dip within days; primary action is paging weeks; minimum evidence is seven day values; supporting information is the encoding toggle; deferred information is month and year arcs; carrier is the chart visualization.

Entry: weekly teaser on WF-014; weekly insight card citation; evening reminder deep link. Exit: back to WF-014 with week kept; sideways to WF-016 when paging past the newest week.

## §B — Divergent Composition Concepts

Concept A (chart-first): pager header on top, large chart in the middle, day value list below. Composition vertical stack; hierarchy single focal chart; disclosure immediate shape then progressive values; navigation pager drill; mental model outcome-centric.

Concept B (list-led): day value list as the hero with a compact chart strip on top acting as thumbnail. Composition list backbone; hierarchy comparison across days; disclosure simultaneous values; navigation same pager; mental model object-centric. Rejected direction kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (shape first, values below); UC-008 fidelity yes (pager plus toggle plus empty state). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (values before shape taxes the glance); UC fidelity yes but VoiceOver order duplicates the list role. Pass with note.

Selection: Concept A wins; Concept B rejected because seven precise rows demand reading where a shape gives the dip in one glance.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because week paging plus encoding toggle plus VoiceOver mirroring is non-trivial state-heavy interaction): pager header plus chart plus day list.

Function Visibility Matrix: F-010 weekly chart IMMEDIATE (chart answers the screen); pager CONTEXTUAL (travel after reading); day list PROGRESSIVE (precise values plus VoiceOver path); encoding toggle SECONDARY (preference for returning users).

State Sequence: P0 entry shows chart shimmer plus placeholder rows; P1 week aggregates render chart plus list; P2 pager tap renders adjacent week with label update; P3 toggle swaps encoding with values unchanged; P4 failed week shows inline retry over the chart with position kept.

Task Path: read shape (glance), page on suspicion (1 tap or swipe with tap-arrow equivalent), toggle encoding (1 tap), read exact day (scroll list). Every swipe pager path names its single-pointer equivalent (pager arrows), satisfying the gesture rule.

Function Placement + Disclosure Model: chart always visible; pager header persistent but visually quiet; list below the fold; toggle beside the chart title.

Risks: toggle discoverability; partially logged weeks misread as dips; narrow-width chart compression. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-016.

## §E — Prototype Comparison

Prototype-A critique: strength is one-glance dip detection with accessible mirror; weakness is toggle visibility for first-time users.

Single-candidate screen: comparison is against the rejected Concept B list-led direction, which loses on glance cost without helping VoiceOver users.

Remove 30% stress test: remove the encoding toggle and the logged-days caption. Result: chart plus pager plus list still answers the week; what regresses is preference control for returning users, so the toggle returns as a compact segmented control beside the chart title rather than its own toolbar.

Power User stress test: week-over-week comparison is high frequency; pager arrows stay visible with swipe as accelerator, encoding choice persists across weeks, so repeated review costs one tap per week with no sheets.

Recommendation: ship Prototype-A chart-first with persistent encoding choice.

## §F — UX Direction Gate

Decision: Approve Concept A chart-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: chart-first glance follows Gestalt proximity (seven points read as one shape); 4-group cap follows Cowan 2001; pager arrows at 44pt near screen edges follow Fitts's law; reduced options follow the Hick-Hyman law; shimmer states hold the Doherty Threshold contract; labels follow WCAG contrast and Apple HIG target floors.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the weekly screen shows how the last seven days moved and lets the user page across weeks.
Primary meaning and action: read the week shape, then page or toggle encoding.
Minimum evidence visible now: seven day values drawn as chart plus the week label.
Supporting and deferred information: day value list and encoding toggle are supporting; month and year arcs are deferred.
Dominant information carrier: chart visualization with list mirror.
Grouping map and relationship type: pager group (arrows plus label, common-region travel unit); chart group (plot plus toggle, similarity siblings); list group (day rows, proximity siblings).
Container inventory with justification: chart surface (one semantic boundary for the week object); day rows (one interaction boundary per day); toggle segment (one control boundary); no nested cards, so the single-level container rule holds.
Open-space role: space between chart and list separates glance from precise reading.
Overload / long-content strategy: partially logged weeks render gaps honestly; list scrolls under a sticky chart; landscape stretches the chart without clipping.
Empty-state value and next action: zero-entry weeks show the value promise (dip detection after logging) with a Log now control.
Visual Hierarchy #1 → #4 (eye-priority order): 1) weekly chart shape 2) week label 3) day value list 4) encoding toggle.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (chart), B Engagement (pager), C Discovery (day list), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Weekly           [Component:NavBar] |
| Pager < Week label >    [Component:Pager] |
| Chart line-bar          [Component:WeekChart] |
| Toggle line|bar         [Component:SegmentToggle] |
| DayRow Mon value        [Component:DayRow] |
| DayRow Tue value        [Component:DayRow] |
| DayRow Wed value        [Component:DayRow] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Icon Button _common-components.md §3.4; List Row _common-components.md §7.1; Page Indicator _common-components.md §11.2; Charts _common-components.md §15; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant compresses day rows to label plus value; 200% text variant stacks toggle below the chart title with no truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the current week with coaching caption; Returning restores the selected week; Loading shows chart shimmer; Empty shows Log now copy; Success shows chart plus list; Error shows inline retry; Disabled covers the no-permission case where paging stays active and nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (chart exposes per-day VoiceOver values in order), _app-wide-patterns.md §1.8 (pager arrows and toggle touch target at 44pt minimum, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large values 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with rows reflowing).
Entry and exit points: entry from WF-014 teaser, insight citation, and reminder link; exit back to WF-014 and sideways to WF-016.
Cross-references: Source UC UC-008; Source EI EI-004; Owner function F-010.
Touch-target row: every tappable shows its size class — pager arrows 44pt, toggle segments 44pt, day rows 46pt; all meet the 44pt floor within the 44 to 48 quick-ref range.
Thumb-zone placement: pager arrows dock at left and right edges within thumb reach; toggle sits beside the chart title with no reachability fallback needed.
Meaning-group cap: 3 groups (pager, chart, list) per Cowan.
Reactions: page change [Transition §4.3 Fade] plus [Haptic §3.0 Selection]; encoding swap [Haptic §3.1 Light]; offline cached week [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
