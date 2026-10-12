# WF-020 — Monthly Activity Count

**Screen**: `WF-020`

Trace: FS-020 | UC-011 | EI-004 | F-016 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights activity evidence review. Source UC: UC-011 (Monthly Activity Count bars with picker and top-3 callout). Source FS: FS-020. Source EI: EI-004 (verdict-first reading). Owner function: F-016 Review activity correlation.

Selected direction First Glance: verdict dominates, evidence below. Structural interpretation for this screen: default bars answer first, the picker serves switching, the top-3 callout turns counts into candidate drivers.

Scan Trace mapping: 1. Focal = activity bars; 2. Supporting = top-3 callout; 3. Decision = pick a different activity; 4. Primary action = select activity; 5. Peripheral = search field.

Screen Value Contract: primary value is testing whether an activity lifts the mood; primary action is selecting an activity; minimum evidence is default bars with counts; supporting information is the picker; deferred information is the full driver ranking; carrier is the bar visualization.

Entry: activity teaser on WF-014; driver link inside WF-021; weekly report driver section. Exit: back with selection kept; top-3 row opens WF-021.

## §B — Divergent Composition Concepts

Concept A (bars-first): default bars on top with counts, searchable picker below, top-3 callout at the bottom. Composition vertical stack; hierarchy single focal bars; disclosure immediate evidence then contextual switching; navigation drill to ranking; mental model outcome-centric.

Concept B (picker-first): searchable picker as hero with bars rendering only after an explicit choice. Composition control-led; hierarchy choice before content; disclosure selection before evidence; navigation same; mental model object-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (default bars earn the picker); UC-011 fidelity yes (bars plus picker plus top-3). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (asks users to decide before seeing evidence); UC fidelity yes but first view is an empty decision. Pass with note.

Selection: Concept A wins because the default bars prove that activities differ at all before asking for a choice.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because searchable picking plus bar re-render plus top-3 computation is non-trivial state-heavy interaction): picker plus bars plus callout.

Function Visibility Matrix: F-016 activity review IMMEDIATE (bars answer the screen); top-3 callout CONTEXTUAL (candidate drivers after bars); picker SECONDARY (switching for users who want more than the default); search field PROGRESSIVE (helps long lists only).

State Sequence: P0 entry shows bars shimmer plus picker placeholders; P1 default activity bars plus callout render; P2 search narrows the picker list; P3 row tap re-renders bars and marks selection; P4 driver tap opens WF-021; P5 unknown activity falls back to default with a notice; P6 failure shows inline retry with selection kept.

Task Path: read default bars (glance), scan drivers (callout), search and switch (1 query plus 1 tap), verify ranking (1 tap). All single-pointer; search field is a standard text input with a clear control, no gesture path exists.

Function Placement + Disclosure Model: bars always visible; callout visible after bars; picker below bars; search inside the picker header.

Risks: long activity lists overwhelm; search truncation confusion; default-activity choice transparency. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-021, WF-022.

## §E — Prototype Comparison

Prototype-A critique: strength is evidence-before-choice with direct ranking follow-through; weakness is picker position below the fold on small screens.

Single-candidate screen: comparison is against rejected Concept B, which loses because choice-first stalls the first view without helping switchers.

Remove 30% stress test: remove the search field and shrink the picker to a compact selector. Result: bars plus callout still answer the screen; what regresses is long-list narrowing, so search returns as a single compact field that only expands when the list exceeds a short threshold.

Power User stress test: activity switching is repeated during self-experiments; selection applies in place with sticky marking and no sheet, so each switch costs one tap.

Recommendation: ship Prototype-A with a compact expanding search field.

## §F — UX Direction Gate

Decision: Approve Concept A bars-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: bars-first order follows Gestalt proximity (comparable lengths as one family); group cap follows Cowan 2001; 44pt rows follow Fitts's law; default-plus-switch follows the Hick-Hyman law by removing the upfront choice; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the activity screen shows which activities show up most and offers the top drivers behind them.
Primary meaning and action: read the bars, then switch activity or open the ranking.
Minimum evidence visible now: default activity bars with count labels.
Supporting and deferred information: picker plus search plus top-3 callout are supporting; full correlation method is deferred to the ranking screen.
Dominant information carrier: bar visualization with picker control.
Grouping map and relationship type: picker group (search plus rows, common-region control unit); bars group (lengths with labels, proximity siblings); callout group (three driver rows, similarity siblings sharing one ranking).
Container inventory with justification: bar surface (one semantic boundary for the count evidence); picker list (one interaction boundary for switching); callout card (one boundary for the ranking); single container level holds throughout.
Open-space role: space between bars and picker separates reading from switching; space above the callout marks drivers as interpretation.
Overload / long-content strategy: picker scrolls inside its section; bars keep full width at narrow sizes; long lists collapse behind search.
Empty-state value and next action: months with no logged activities show the walk-equals-better-mood promise with a tagging control starting check-in context.
Visual Hierarchy #1 → #4 (eye-priority order): 1) activity bars 2) top-3 callout 3) activity picker 4) search field.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (bars), B Engagement (callout), C Discovery (picker), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Activities       [Component:NavBar] |
| BarRow Walk 9           [Component:BarRow] |
| BarRow Yoga 4           [Component:BarRow] |
| Callout top-3 drivers   [Component:DriverCallout] |
| Picker search + rows    [Component:ActivityPicker] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Search Bar _common-components.md §5.4; List Row _common-components.md §7.1; Standard Card _common-components.md §4.1; Charts _common-components.md §15; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps bar labels inside margins; 200% text variant wraps driver rows to two lines without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows default bars with coaching caption; Returning restores the selected activity; Loading shows shimmer; Empty shows tagging copy; Success shows bars plus callout; Error shows inline retry; Disabled covers the no-permission case where selection stays local.
Accessibility notes cite _app-wide-patterns.md §1.1 (bars expose VoiceOver labels with counts in order), _app-wide-patterns.md §1.8 (bar rows and picker rows touch target at 44pt minimum, driver rows 46pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large counts 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with rows reflowing).
Entry and exit points: entry from WF-014, WF-021, and report section; exit back and drill to WF-021.
Cross-references: Source UC UC-011; Source EI EI-004; Owner function F-016.
Touch-target row: every tappable shows its size class — bar rows 44pt, picker rows 44pt, driver rows 46pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: bars sit in the middle band in thumb reach; picker search docks within reach on narrow screens.
Meaning-group cap: 3 groups (bars, callout, picker) per Cowan.
Reactions: selection applies in place [Haptic §3.0 Selection] plus [Toast §2.1]; bars render [Haptic §3.1 Light]; offline cached bars [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
