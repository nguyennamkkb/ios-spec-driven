# WF-023 — Calendar Monthly

**Screen**: `WF-023`

Trace: FS-023 | UC-002 | EI-003 | F-009 | Archetype Discovery | Importance Supporting | Density Medium | Group g7.

## §A — Domain + Sources

Domain scope: G7 History and Export month history surface. Source UC: UC-002 (multi-entry day browsing through the month grid). Source FS: FS-023. Source EI: EI-003 (month grid reads as one surface with the selected day popping). Owner function: F-009 Browse calendar month.

Selected direction First Glance: grid reads as one glanceable surface, selected day pops. Structural interpretation: month pager frames travel, the dot grid is the history surface, the selected-day strip bridges grid and detail.

Scan Trace mapping: 1. Focal = month grid with entry dots; 2. Supporting = selected-day strip; 3. Decision = open the day; 4. Primary action = select a day; 5. Peripheral = month pager.

Screen Value Contract: primary value is seeing which days hold history; primary action is selecting a day; minimum evidence is dots on logged days; supporting information is the selected-day summary; deferred information is entry rows; carrier is the grid surface object.

Entry: Calendar tab in the tab bar; return from WF-024 with day kept; search-result deep link. Exit: logged-day tap opens WF-024; check-in stays reachable through the tab bar.

## §B — Divergent Composition Concepts

Concept A (grid-first): pager header, full month grid with dots, selected-day strip docked above the tab bar. Composition canvas stack; hierarchy single focal surface; disclosure immediate coverage then contextual summary; navigation drill to day; mental model object-centric.

Concept B (agenda-list): compact calendar on top with an agenda-style entry list beneath it. Composition split surface; hierarchy parallel grid plus list; disclosure simultaneous preview; navigation same drill; mental model outcome-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-003 fidelity yes (grid as one surface, selected day pops); UC-002 fidelity yes (month travel plus day drill plus never-logged copy). Pass.

Concept B check: distinct yes; neutral yes; EI-003 fidelity weak (list previews only a handful of days and pushes the month pattern below the fold); UC fidelity yes but coverage-at-once is lost. Pass with note.

Selection: Concept A wins because the dot grid shows coverage for all thirty days at once, which is the doorway job of a history surface.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because month paging plus day selection plus strip bridging is non-trivial state-heavy interaction): pager plus grid plus strip.

Function Visibility Matrix: F-009 calendar browse IMMEDIATE (grid answers the screen); selected-day strip CONTEXTUAL (names count and mood after selection); pager SECONDARY (travel for returning historians); never-logged copy PROGRESSIVE (invites first log only in empty months).

State Sequence: P0 entry shows grid shimmer; P1 month renders with dots plus strip; P2 pager tap renders the adjacent month; P3 day tap emphasizes the cell and names count plus mood; P4 open control drills to WF-024 in time order; P5 empty month shows never-logged copy with Log now; P6 failure shows inline retry with position kept.

Task Path: scan coverage (glance), select a day (1 tap), confirm from strip (read), open detail (1 tap). All single-pointer taps; swipe paging is an accelerator with pager-arrow equivalents.

Function Placement + Disclosure Model: grid always visible; strip docked above the tab bar; pager quiet on top; empty copy replaces the strip only in empty months.

Risks: dot legibility at narrow widths; strip obscuring the last grid row; empty-month orientation. Related screens referenced here only inside WF-001 to WF-052 range: WF-024, WF-010, WF-014.

## §E — Prototype Comparison

Prototype-A critique: strength is thirty-day coverage at one glance with a clear bridge to detail; weakness is the strip competing with the last grid row on short screens.

Single-candidate screen: comparison is against rejected Concept B, which loses because a handful of preview rows cannot replace full-month coverage.

Remove 30% stress test: remove the logged-days indicator and shrink the strip to one line. Result: grid plus one-line strip still answers history; what regresses is month-completeness context, so completeness returns as a short caption inside the pager header.

Power User stress test: history hopping is frequent before therapy; day selection applies in place, month travel is one tap, detail opens in one tap, so each hop costs two taps with no sheets.

Recommendation: ship Prototype-A with a one-line strip and a compact pager caption.

## §F — UX Direction Gate

Decision: Approve Concept A grid-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: grid-first order follows Gestalt common region (one surface, one popping selection); group cap follows Cowan 2001; 44pt day cells follow Fitts's law; minimal travel options follow the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the calendar screen shows which days hold history and opens any day in two taps.
Primary meaning and action: scan the dots, then select and open a day.
Minimum evidence visible now: month grid with entry dots.
Supporting and deferred information: selected-day strip is supporting; entry rows are deferred to the day screen.
Dominant information carrier: grid surface object with popping selection.
Grouping map and relationship type: pager group (arrows plus label, common-region travel unit); grid group (day cells with dots, proximity siblings); strip group (summary plus open control, similarity siblings bridging to detail).
Container inventory with justification: grid surface (one semantic boundary for the month history); strip bar (one interaction boundary bridging grid and detail); pager header (one frame boundary); single container level holds throughout.
Open-space role: space between grid and strip separates coverage from confirmation; margins keep edge cells tappable.
Overload / long-content strategy: grid never scrolls (one month per view); strip docks; larger text wraps the strip summary.
Empty-state value and next action: zero-entry months render dotless grids with never-logged copy plus a Log now control.
Visual Hierarchy #1 → #4 (eye-priority order): 1) month grid with dots 2) selected-day strip 3) month pager 4) never-logged copy.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (grid), B Engagement (strip), C Discovery (pager travel), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Calendar         [Component:NavBar] |
| Pager < Month Year >    [Component:Pager] |
| MonthGrid dots          [Component:MonthGrid] |
| MonthGrid continued     [Component:MonthGrid] |
| DayStrip summary+open   [Component:DayStrip] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; TabBar _common-components.md §2; Icon Button _common-components.md §3.4; List Row _common-components.md §7.1; Banner _common-components.md §8.5; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps all columns inside margins; landscape variant keeps columns reachable without clipping; 200% text variant wraps the strip summary without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the current month with coaching caption; Returning restores month and day; Loading shows grid shimmer; Empty shows never-logged copy with Log now; Success shows dots plus strip; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (each day cell exposes a VoiceOver label with entry state in grid order), _app-wide-patterns.md §1.8 (day cells and pager arrows touch target at 44pt minimum, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large day numerals 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with the strip reflowing).
Entry and exit points: entry from Calendar tab, WF-024 return, and search link; exit drill to WF-024.
Cross-references: Source UC UC-002; Source EI EI-003; Owner function F-009.
Touch-target row: every tappable shows its size class — pager arrows 44pt, day cells 44pt, open control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: day cells fill the middle band in thumb reach; strip docks above the tab bar in the primary thumb zone.
Meaning-group cap: 3 groups (pager, grid, strip) per Cowan.
Reactions: month change [Transition §4.3 Fade] plus [Haptic §3.0 Selection]; day select [Haptic §3.1 Light]; offline cached month [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
