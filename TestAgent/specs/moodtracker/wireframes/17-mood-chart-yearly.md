# WF-017 — Mood Chart Yearly

**Screen**: `WF-017`

Trace: FS-017 | UC-009 | EI-004 | F-012 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights annual arc review. Source UC: UC-009 (yearly trend review). Source FS: FS-017. Source EI: EI-004 (verdict-first reading). Owner function: F-012 Review yearly trend.

Selected direction First Glance: verdict dominates, evidence below. Structural interpretation: the twelve-point arc is the focal shape, the year summary names the memorable months, the pager frames the year.

Scan Trace mapping: 1. Focal = yearly trend chart; 2. Supporting = best and worst month callouts; 3. Decision = inspect a month or open pixels; 4. Primary action = page years; 5. Peripheral = pixels entry.

Screen Value Contract: primary value is the slow arc of the year at a glance; primary action is paging years; minimum evidence is twelve monthly averages; supporting information is months-logged count; deferred information is daily detail; carrier is the trend visualization.

Entry: yearly teaser on WF-014; sideways arrival from WF-016 past December; report year-context link. Exit: back to WF-014 with year kept; logged-month tap to WF-016; pixels entry to WF-018.

## §B — Divergent Composition Concepts

Concept A (arc-first): year pager, full-width twelve-point chart, summary strip with best and worst months below. Composition vertical stack; hierarchy single focal arc; disclosure immediate shape then contextual extremes; navigation pager plus drill; mental model outcome-centric.

Concept B (extremes-first): best and worst month hero cards on top with the arc as a compact strip beneath. Composition card hero; hierarchy comparison of extremes; disclosure simultaneous peaks; navigation same pager; mental model object-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (arc keeps peaks in proportion); UC-009 fidelity yes (pager plus month drill plus empty state). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (extremes without the arc invite misreading a bad March as a bad year); UC fidelity yes. Pass with note.

Selection: Concept A wins because the yearly job is proportion, not peaks.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because twelve-point inspection plus year paging plus month drill is non-trivial contextual interaction): pager plus trend chart plus summary strip.

Function Visibility Matrix: F-012 yearly review IMMEDIATE (arc answers the screen); summary strip CONTEXTUAL (names best and worst months after the arc); pager SECONDARY (multi-year travel); pixels entry PROGRESSIVE (denser view after the arc is understood).

State Sequence: P0 entry shows chart shimmer plus strip placeholder; P1 year aggregates render twelve points plus strip; P2 pager tap renders the adjacent year; P3 month-point tap opens WF-016 at that month; P4 failed year shows inline retry with position kept.

Task Path: read arc (glance), name extremes (strip), inspect a month (1 tap), open pixels (1 tap). All activation is single-pointer taps; swipe across the chart is an accelerator with pager-arrow equivalents.

Function Placement + Disclosure Model: chart always visible; strip visible after the arc; pager quiet at top; pixels entry docked after the strip.

Risks: sparse years with few logged months misread; month-point precision on narrow screens; pixels entry discoverability. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-016, WF-018.

## §E — Prototype Comparison

Prototype-A critique: strength is proportional annual reading with direct month drill; weakness is sparse-year thinness.

Single-candidate screen: comparison is against rejected Concept B, which loses because extremes-first invites misreading without speeding any task.

Remove 30% stress test: remove the months-logged caption and the pixels entry. Result: arc plus extremes still answers the year; what regresses is completeness checking and dense-view discovery, so completeness returns as a short caption and pixels as one text-level entry.

Power User stress test: multi-year review is occasional but deep; pager persists, year choice is sticky, month drill is one tap, so each year costs one tap with no sheets or modes.

Recommendation: ship Prototype-A with a compact completeness caption and a quiet pixels entry.

## §F — UX Direction Gate

Decision: Approve Concept A arc-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: arc-first order follows Gestalt continuity (twelve points read as one line); group cap follows Cowan 2001; 44pt month hit areas follow Fitts's law; short option set follows the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the yearly screen shows the slow month-to-month arc and names the best and worst months.
Primary meaning and action: read the arc, then page years or inspect a month.
Minimum evidence visible now: twelve monthly averages with trend plus the year label.
Supporting and deferred information: best and worst month callouts plus months-logged caption are supporting; daily dots are deferred to the month screen.
Dominant information carrier: trend visualization with summary strip beneath.
Grouping map and relationship type: pager group (arrows plus year label, common-region travel unit); chart group (twelve points with trend, continuity siblings); strip group (month callouts, similarity siblings).
Container inventory with justification: chart surface (one semantic boundary for the year arc); summary strip card (one boundary for extremes); pixels entry row (one interaction boundary); no nested cards.
Open-space role: space between chart and strip separates shape from memory; space around end months prevents edge clipping.
Overload / long-content strategy: sparse years render neutral gaps; chart stretches in landscape; strip scrolls under a sticky chart.
Empty-state value and next action: zero-entry years show the annual-arc promise with a Log now control.
Visual Hierarchy #1 → #4 (eye-priority order): 1) yearly trend chart 2) best and worst month strip 3) year pager 4) pixels entry.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (arc), B Engagement (strip), C Discovery (pixels entry), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Yearly           [Component:NavBar] |
| Pager < Year >          [Component:Pager] |
| YearChart 12 points     [Component:YearChart] |
| SummaryStrip best/worst [Component:SummaryStrip] |
| PixelsEntry open grid   [Component:TextEntry] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Standard Card _common-components.md §4.1; List Row _common-components.md §7.1; Charts _common-components.md §15; Skeleton _common-components.md §12.4; Badge _common-components.md §8.6.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps end months inside margins; 200% text variant wraps strip callouts without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the current year with coaching caption; Returning restores the selected year; Loading shows shimmer; Empty shows Log now copy; Success shows arc plus strip; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (each month point exposes a VoiceOver value in order), _app-wide-patterns.md §1.8 (pager arrows and month points touch target at 44pt minimum, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large arc labels 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with strip reflowing).
Entry and exit points: entry from WF-014, WF-016, and report link; exit to WF-014, WF-016, and WF-018.
Cross-references: Source UC UC-009; Source EI EI-004; Owner function F-012.
Touch-target row: every tappable shows its size class — pager arrows 44pt, month points 44pt hit areas, strip rows 46pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: month points span the middle band in thumb reach; pager arrows dock at the edges.
Meaning-group cap: 3 groups (pager, chart, strip) per Cowan.
Reactions: page change [Transition §4.3 Fade] plus [Haptic §3.0 Selection]; month inspect [Haptic §3.1 Light]; offline cached year [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
