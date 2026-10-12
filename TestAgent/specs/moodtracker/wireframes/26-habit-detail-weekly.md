# WF-026 — Habit Detail Weekly

**Screen**: `WF-026`

Trace: FS-026 | UC-013 UC-014 | EI-005 | F-023 | Archetype Management | Importance Supporting | Density Medium | Group g4.

## §A — Domain + Sources

Domain scope: G4 Habits and Streaks single-habit week review with repair. Source UC: UC-013 (missed-day backfill within 7 days) plus UC-014 (per-habit completion percent and day count). Source FS: FS-026. Source EI: EI-005 (streak and progress persist as ambient proof and never alarm). Owner function: F-023 Backfill missed habit day.

Selected direction First Glance: ambient proof beside a repairable surface, never alarming. Structural interpretation: a quiet habit header quantifies, the seven-cell grid carries repair, a footnote names the 7-day rule.

Scan Trace mapping: 1. Focal = week grid; 2. Supporting = habit header with percent; 3. Decision = repair a missed day; 4. Primary action = tap a missed cell; 5. Peripheral = monthly view link.

Screen Value Contract: primary value is seeing one habit week and repairing misses; primary action is backfill tap; minimum evidence is seven cells with done, missed, and future marks; supporting information is percent plus day count; deferred information is the monthly calendar; carrier is the week grid.

Entry: habit row on WF-025; habit name inside the monthly view; reminder naming the open habit. Exit: back with backfills reflected; sideways to the monthly view; edit opens rename, retarget, and archive.

## §B — Divergent Composition Concepts

Concept A (grid-first): habit header on top, seven day columns in the middle, backfill footnote docked at the bottom. Composition rhythm strip; hierarchy single focal grid; disclosure immediate rhythm then progressive repair; navigation sideways to monthly; mental model object-centric.

Concept B (percent-first): completion percent hero with the grid as a compact strip beneath. Composition numeral hero; hierarchy single number; disclosure summary before surface; navigation same; mental model outcome-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-005 fidelity yes (proof beside the repairable surface, no alarm styling); UC-013 plus UC-014 fidelity yes (grid plus percent plus 7-day window). Pass.

Concept B check: distinct yes; neutral yes; EI-005 fidelity partial; UC fidelity weak (a percent summarizes but cannot be repaired — users still need the missed Tuesday cell). Pass with note.

Selection: Concept A wins because the number without the grid stalls the repair job this screen exists for.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because windowed backfill plus percent recalculation plus monthly handoff is non-trivial state-heavy interaction): header plus grid plus footnote.

Function Visibility Matrix: F-023 backfill plus F-024 statistics shared — week grid IMMEDIATE (rhythm plus repair in one surface); header percent plus day count CONTEXTUAL (proof beside the surface); missed-cell affordance PROGRESSIVE (invites repair after reading); footnote SECONDARY (explains the 7-day rule for older attempts).

State Sequence: P0 entry shows grid shimmer plus header placeholder; P1 seven cells plus percent render; P2 in-window missed tap marks done with spinner and percent recalculation; P3 expired missed tap keeps its mark with the window note; P4 fresh-week state emphasizes today cell; P5 monthly-view control opens the wider history; P6 failure shows inline retry with local backfills preserved.

Task Path: read rhythm (glance), pick a missed cell (1 tap), confirm recalculation (read header), widen to monthly when needed (1 tap). All single-pointer taps; no gesture path exists.

Function Placement + Disclosure Model: grid always visible; header quiet on top; backfill affordance appears on missed cells inside the window; footnote docked.

Risks: expired-window disappointment; future-cell confusion; percent rounding questions. Related screens referenced here only inside WF-001 to WF-052 range: WF-025, WF-027, WF-034.

## §E — Prototype Comparison

Prototype-A critique: strength is repair-in-place with honest window limits; weakness is expired cells inviting repeated taps.

Single-candidate screen: comparison is against rejected Concept B, which loses because summarizing without a surface cannot be acted on.

Remove 30% stress test: remove the day-count line and shrink the footnote to one short sentence. Result: grid plus percent still answers the week; what regresses is window-rule clarity, so the rule returns as a single short line with the monthly-view control beside it.

Power User stress test: weekly repair is frequent on weekends; backfill applies in place with sticky recalculation and local queueing, no sheet or confirm step, so each repair costs one tap.

Recommendation: ship Prototype-A with a one-line window rule plus monthly-view control.

## §F — UX Direction Gate

Decision: Approve Concept A grid-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: grid-first order follows Gestalt proximity (seven cells as one rhythm); group cap follows Cowan 2001; 44pt cells follow Fitts's law; single repair gesture follows the Hick-Hyman law; inline spinners hold the Doherty Threshold contract; calm proof follows WCAG non-alarm guidance and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the habit week screen shows one habit rhythm and repairs missed days inside the window.
Primary meaning and action: read the week, then tap a missed cell to repair it.
Minimum evidence visible now: seven cells with done, missed, and future marks.
Supporting and deferred information: percent plus day count plus window rule are supporting; the monthly calendar is deferred to the monthly view.
Dominant information carrier: week grid with header proof.
Grouping map and relationship type: header group (name plus percent plus count, common-region identity unit); grid group (seven cells, proximity siblings sharing one rhythm); rule group (footnote plus monthly control, similarity siblings traveling together).
Container inventory with justification: header strip (one semantic boundary identifying the habit); grid surface (one interaction boundary for the repairable week); footnote bar (one explanatory boundary); single container level holds throughout.
Open-space role: space between header and grid separates proof from action; space above the footnote marks the rule as reference.
Overload / long-content strategy: seven cells always fit one row; footnote docks; larger text wraps the header without clipping the grid.
Empty-state value and next action: fresh weeks with no checks show the fresh-week copy with today cell emphasized.
Visual Hierarchy #1 → #4 (eye-priority order): 1) week grid 2) habit header with percent 3) missed-cell affordance 4) backfill footnote.
Content Zones Map (A/B/C/D): Management archetype — A none, B Actionable List (week grid with repair), C none, D Navigation plus filter plus edit bar (monthly-view and edit controls).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Habit Name       [Component:NavBar] |
| HabitHeader percent     [Component:HabitHeader] |
| WeekGrid 7 cells        [Component:WeekGrid] |
| Footnote 7-day rule     [Component:RuleFootnote] |
| MonthlyView control     [Component:MonthlyControl] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; List Row _common-components.md §7.1; Primary Button _common-components.md §3.1; Progress Inline _common-components.md §8.7; Toast _common-components.md §8.1; Banner _common-components.md §8.5.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps seven cells inside margins; 200% text variant wraps the header and footnote without truncating cells.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the grid with window coaching; Returning restores backfilled cells; Loading shows shimmer; Empty shows fresh-week copy; Success shows marked grid plus percent; Error shows inline retry; Disabled covers archived habits where cells stay inactive with an explanatory note.
Accessibility notes cite _app-wide-patterns.md §1.1 (each cell exposes a VoiceOver label with day and state in order), _app-wide-patterns.md §1.8 (missed-day cells touch target at 44pt minimum, monthly control 48pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large percent 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with header reflowing).
Entry and exit points: entry from WF-025, monthly view, and reminder link; exit back to WF-025, sideways to the monthly view, and to edit.
Cross-references: Source UC UC-013 and UC-014; Source EI EI-005; Owner function F-023.
Touch-target row: every tappable shows its size class — missed-day cells 44pt, edit control 44pt, monthly-view control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: grid sits in the middle band in thumb reach; monthly control docks above the tab bar.
Meaning-group cap: 3 groups (header, grid, rule) per Cowan.
Reactions: backfill marks done [Haptic §3.4 Success] plus [Toast §2.1]; statistics render [Haptic §3.1 Light]; offline queued backfill [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
