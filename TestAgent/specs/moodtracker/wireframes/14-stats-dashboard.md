# WF-014 — Stats Dashboard

**Screen**: `WF-014`

Trace: FS-014 | UC-008 UC-035 | EI-004 | F-063 | Archetype Discovery | Importance Core | Density Dense | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights dashboard root. Source UC: UC-008 (weekly and monthly line-bar review) plus UC-035 (local-model analysis entry). Source FS: FS-014. Source EI: EI-004 (insight cards read verdict-first). Owner function: F-063 Open weekly chart from dashboard.

Selected direction First Glance (from Design Direction): on Stats the verdict dominates and charts are evidence below. Wireframe structural interpretation: one verdict hero zone on top, chart teaser stack in the middle, insight cards at the bottom; nothing outranks the verdict zone.

Scan Trace mapping: 1. Focal = verdict headline; 2. Supporting = chart teasers; 3. Decision = which teaser to open; 4. Primary action = open weekly chart; 5. Peripheral = analysis entry and correlation teaser.

Screen Value Contract: primary value is the week direction answer; primary action is opening a chart detail; minimum evidence is the verdict headline plus one teaser; supporting information is the insight cards; deferred information is full charts and reports; dominant carrier is the verdict card object.

Entry: Stats tab in the tab bar; return from child detail with scroll position restored; deep link from the evening reminder to the verdict hero. Exit: teaser taps to WF-015, WF-016, WF-017, WF-018, WF-019, WF-020; weekly insight card tap to WF-022; center check-in stays reachable.

## §B — Divergent Composition Concepts

Concept A (verdict-stack): single vertical stack — verdict hero, then three chart teasers, then insight cards. Composition vertical stack; hierarchy single focal; disclosure immediate verdict then contextual evidence; navigation drill-down; mental model outcome-centric.

Concept B (evidence-grid): verdict hero on top, teasers in a two-column grid of chart thumbnails, insight list below. Composition grid; hierarchy comparison across time scales; disclosure simultaneous evidence; navigation drill-down; mental model object-centric.

Concept C (guided-rail): verdict hero plus one recommended next teaser emphasized as the suggested path, remaining teasers in a compact rail, insights collapsed behind a section header. Composition guided linear flow; hierarchy progressive; disclosure contextual; navigation guided; mental model outcome-centric with recommendation pacing.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes (no style decisions); EI-004 fidelity yes (verdict first); UC-008 fidelity yes (doors to week and month review). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity partial (grid gives equal weight to all scales, weakens verdict-first); UC fidelity yes. Pass with note.

Concept C check: distinct yes; neutral yes; EI-004 fidelity yes; UC fidelity yes (recommendation does not invent behavior, only orders doors). Pass.

Candidate selection input: Concept A and Concept C advance to prototype; Concept B is kept as fallback because equal-weight evidence grids weaken the verdict-first thesis.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A): verdict hero plus teaser stack plus insight list.

Function Visibility Matrix: F-063 weekly chart entry IMMEDIATE (teaser row, most frequent); monthly and yearly review CONTEXTUAL (teasers below weekly); analysis entry PROGRESSIVE (behind verdict, needs enough entries); correlation teaser SECONDARY (engaged readers); share and export RARE (live on detail screens, never here).

State Sequence: P0 entry renders cached verdict plus skeleton teasers; P1 week aggregates resolve and teasers fill; P2 tap on weekly teaser opens WF-015 at the current week; P3 back returns with scroll position kept; P4 failed aggregation shows inline retry inside the teaser row with cached values kept.

Task Path: decide direction from verdict (1 glance), choose a time scale (1 tap), drill into chart (1 tap), return (system back). Swipe is not required; every pager-equivalent here is a tap, so no gesture-only path exists.

Function Placement + Disclosure Model: verdict always visible; teasers visible after verdict; analysis entry appears contextually once enough entries exist; insight cards stay below the fold for returning readers.

Risks: density risk on small screens (teaser stack plus cards); discoverability risk for the analysis entry; power-user cost low (one tap per scale).

Prototype-B (from Concept C): verdict hero plus recommended teaser plus compact rail plus collapsed insights.

Function Visibility Matrix: same function set; recommended teaser IMMEDIATE; remaining teasers CONTEXTUAL; insight section PROGRESSIVE behind its header; analysis entry SECONDARY.

State Sequence: P0 entry renders verdict plus recommended teaser; P1 rail fills with remaining scales; P2 tap on recommendation opens WF-015; P3 section header expands insights inline; P4 failure shows inline retry with prior state kept.

Task Path: read verdict, follow recommendation or pick from rail, expand insights only when wanted. Single-pointer equivalent holds everywhere (taps only).

Function Placement + Disclosure Model: recommendation earns attention first; rail keeps all scales one tap away; insights deferred behind a header.

Risks: recommendation logic transparency; rail density; header discoverability for insights.

Prototype evidence: both prototypes keep verdict-first order; Prototype-A is simpler, Prototype-B guides new users faster. Related screens referenced here only inside WF-001 to WF-052 range: WF-015, WF-016, WF-017, WF-018, WF-019, WF-020, WF-022.

## §E — Prototype Comparison

Prototype-A strengths: simplest structure, every scale one tap away, cheapest to build. Weaknesses: new users face six equal doors with no guidance.

Prototype-B strengths: recommendation shortens the first decision; collapsed insights reduce initial load. Weaknesses: recommendation needs explanation; rail plus header adds one more concept to learn.

Remove 30% stress test: remove the correlation teaser and collapse the insight list behind one header. Result: verdict plus three chart teasers still answer the screen; what regresses is driver discovery for engaged users, so the correlation door returns as a single row inside insights rather than its own teaser.

Power User stress test: weekly review is a daily habit; both prototypes keep every scale at one tap with no sheets or mode switches, so repeated checking costs one tap per scale. Collapsing insights does not bury power-user paths because chart doors stay visible.

Comparison table: simplicity A wins; guidance B wins; density A wins; power-user cost tie; build cost A wins. Recommendation: ship Prototype-A structure with the Prototype-B recommendation expressed as ordering (weekly teaser first) without extra machinery.

## §F — UX Direction Gate

Decision: Approve Concept A with ordered teasers (weekly first).

Evidence: Low-Fi substance complete for 3 concepts; 2 functional prototypes with state sequences; visibility matrices; Remove 30% and Power User results recorded.

Rationale citing research law: verdict-first order follows Gestalt similarity and proximity (one verdict group, one evidence group); capping visible groups near 4 follows Cowan 2001 working-memory limits; one-tap scale doors follow Fitts's law (large 48pt rows near the thumb); keeping options to a short ordered stack follows the Hick-Hyman law; skeleton teasers hold the Doherty Threshold response contract; contrast and target floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the dashboard answers which direction the week is heading and offers one-tap doors into every time scale.
Primary meaning and action: read the verdict, then open one chart detail.
Minimum evidence visible now: verdict headline with best day plus week direction, and the weekly teaser.
Supporting and deferred information: monthly and yearly teasers, insight cards, and the analysis entry are supporting; full charts and reports are deferred to detail screens.
Dominant information carrier: verdict card object with teaser list beneath.
Grouping map and relationship type: verdict hero group (headline plus analysis entry, common-region siblings); teaser group (parallel doors, proximity siblings); insight group (takeaway cards, similarity siblings).
Container inventory with justification: verdict card (one semantic boundary for the verdict question); teaser rows (one interaction boundary per scale, no nested cards); insight cards (one boundary per takeaway); each container maps to exactly one question, so no decorative wrapper exists.
Open-space role: space between verdict and teasers separates judgment from evidence; space above insights marks them as optional reading.
Overload / long-content strategy: teasers keep fixed order and collapse gracefully; insight list scrolls while verdict and tab bar stay put; beyond six cards the list pages with the verdict sticky.
Empty-state value and next action: first-run copy names the value (direction after a few logs) with a Log now control starting check-in.
Visual Hierarchy #1 → #4 (eye-priority order): 1) verdict headline 2) weekly teaser 3) remaining teasers 4) insight cards.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (verdict), B Engagement (teaser stack), C Discovery (insight cards), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Stats            [Component:NavBar] |
| VerdictCard headline    [Component:VerdictCard] |
|  analysis pill          [Component:PillButton] |
| TeaserRow weekly        [Component:TeaserRow] |
| TeaserRow monthly       [Component:TeaserRow] |
| TeaserRow yearly        [Component:TeaserRow] |
| InsightCard weekly      [Component:InsightCard] |
| InsightCard drivers     [Component:InsightCard] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; TabBar _common-components.md §2; Primary Button _common-components.md §3.1; Standard Card _common-components.md §4.1; List Row _common-components.md §7.1; Banner _common-components.md §8.5; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Dense default above; narrow-width variant stacks teaser thumbnail above its label; landscape variant keeps verdict leading with teasers beside it; 200% text variant wraps teaser labels to two lines without clipping.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows verdict plus empty teasers with coaching copy; Returning restores scroll position; Loading shows skeleton blocks; Empty shows first-run copy with Log now; Success shows verdict plus teasers; Error shows inline retry with cached values; Disabled covers the no-permission-gate case where the analysis entry stays inactive until enough entries exist.
Accessibility notes cite _app-wide-patterns.md §1.1 (verdict and teasers expose labels in logical reading order), _app-wide-patterns.md §1.8 (every touch target at least 44pt, analysis pill 48pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large headline 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with no truncation).
Entry and exit points: entry from Stats tab, child back, and reminder deep link; exit to WF-015, WF-016, WF-017, WF-018, WF-019, WF-020, WF-022.
Cross-references: Source UC UC-008 and UC-035; Source EI EI-004; Owner function F-063.
Touch-target row: every tappable shows its size class — analysis pill 48pt, teaser rows 48pt, insight cards 48pt; all meet the 44pt floor with the quick-ref 44 to 48 range and ideal near 9 to 10mm.
Thumb-zone placement: weekly teaser sits in the lower-middle thumb reach; top verdict is read-only so no reachability fallback is needed.
Meaning-group cap: 4 groups maximum (verdict, teasers, insights, tab bar) per Cowan.
Reactions: open detail [Transition §4.2 Ease] plus [Haptic §3.1 Light]; cached offline state [Banner §2.5]; save confirmation [Toast §2.1]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
