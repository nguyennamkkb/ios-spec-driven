# WF-016 — Mood Chart Monthly

**Screen**: `WF-016`

Trace: FS-016 | UC-008 | EI-004 | F-011 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights single-month review. Source UC: UC-008 (monthly line-bar review with month pager). Source FS: FS-016. Source EI: EI-004 (verdict-first reading). Owner function: F-011 Review monthly chart.

Selected direction First Glance: verdict dominates, charts prove below. Structural interpretation: month summary strip is the verdict, the dot chart is the evidence, the pager is the travel frame.

Scan Trace mapping: 1. Focal = month summary strip; 2. Supporting = monthly dot chart; 3. Decision = highlight a day or page months; 4. Primary action = page to adjacent month; 5. Peripheral = day highlight.

Screen Value Contract: primary value is comparing weeks inside one month; primary action is paging months; minimum evidence is the month average plus logged-day count; supporting information is best and worst day callouts; deferred information is single-day entries; carrier is the verdict strip plus dot visualization.

Entry: monthly teaser on WF-014; sideways arrival from WF-015; monthly report citation. Exit: back to WF-014 with month kept; sideways to WF-017 past December; logged-day tap to WF-024.

## §B — Divergent Composition Concepts

Concept A (verdict-then-dots): summary strip directly under the pager, dot chart below, day highlight inline. Composition vertical stack; hierarchy single focal verdict; disclosure immediate verdict then contextual evidence; navigation pager; mental model outcome-centric.

Concept B (dots-first dense): full-width dot chart as hero with the summary strip as a compact caption docked beneath it. Composition chart backbone; hierarchy comparison across 31 days; disclosure simultaneous density; navigation same pager; mental model object-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (average plus extremes before 31 dots); UC-008 fidelity yes (pager plus empty state plus day drill). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (chart-first buries the verdict under 31 dots); UC fidelity yes but compare-weeks job slows. Pass with note.

Selection: Concept A wins because the compare-weeks job needs the average-plus-extremes verdict before decoding daily detail.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because 31-dot density plus highlight plus month paging is non-trivial state-heavy interaction): pager plus summary strip plus dot chart.

Function Visibility Matrix: F-011 monthly review IMMEDIATE (summary strip answers first); dot chart CONTEXTUAL (proves the verdict); pager SECONDARY (travel for returning comparers); day highlight PROGRESSIVE (curiosity taps rewarded after the glance).

State Sequence: P0 entry shows strip placeholder plus chart shimmer; P1 month aggregates render dots plus strip; P2 pager tap renders the adjacent month; P3 dot tap highlights and names that day value; P4 failed month shows inline retry with position kept.

Task Path: read verdict (glance), scan swing (chart), highlight a day (1 tap), open entries (1 tap to WF-024). Day dots below the touch floor resolve to the nearest logged day within the tapped column, with 44pt column headers carrying coarse travel plus single-tap day rows as the pointer equivalent.

Function Placement + Disclosure Model: strip always visible; chart visible after verdict; highlight appears contextually on tap; pager persistent but quiet.

Risks: dot density on narrow screens; highlight discoverability; partial months misread. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-015, WF-017, WF-024.

## §E — Prototype Comparison

Prototype-A critique: strength is verdict-before-density with honest gaps; weakness is small-dot tapping precision.

Single-candidate screen: comparison is against rejected Concept B, which loses because chart-first buries the verdict under 31 dots without speeding any real task.

Remove 30% stress test: remove best and worst day callouts and the logged-days caption. Result: average plus chart still answers the month; what regresses is week-comparison speed, so best and worst day return as one compact line inside the strip rather than two rows.

Power User stress test: month-over-month comparison is frequent; pager stays visible, month choice persists, highlight needs no sheet, so repeated review costs one tap per month.

Recommendation: ship Prototype-A with a one-line extremes caption inside the strip.

## §F — UX Direction Gate

Decision: Approve Concept A verdict-then-dots.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: strip-first order follows Gestalt common region (one verdict group above one evidence group); capped groups follow Cowan 2001; large pager targets follow Fitts's law; trimmed options follow the Hick-Hyman law; shimmer holds the Doherty Threshold contract; text floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the monthly screen tells whether this was a good or bad month and shows the within-month swing.
Primary meaning and action: read the strip verdict, then page months or highlight a day.
Minimum evidence visible now: month average plus logged-day count with the dot chart.
Supporting and deferred information: best and worst day callouts are supporting; single-day entries are deferred to the day screen.
Dominant information carrier: verdict strip with dot visualization beneath.
Grouping map and relationship type: pager group (arrows plus label, common-region travel unit); strip group (average plus extremes, similarity siblings); chart group (day dots with trend, proximity siblings).
Container inventory with justification: summary strip card (one semantic boundary for the month verdict); chart surface (one boundary for the 31-day evidence); highlight caption (inline, no extra card); single container level holds throughout.
Open-space role: space between strip and chart separates verdict from proof; space around the chart keeps dense dots readable.
Overload / long-content strategy: sparse months render neutral gaps; chart scrolls horizontally only when the narrowest width cannot hold 31 columns, otherwise it compresses; strip stays sticky.
Empty-state value and next action: zero-entry months show the compare-weeks promise with a Log now control.
Visual Hierarchy #1 → #4 (eye-priority order): 1) month summary strip 2) dot chart 3) pager header 4) day highlight caption.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (strip), B Engagement (chart), C Discovery (highlight), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Monthly          [Component:NavBar] |
| Pager < Month Year >    [Component:Pager] |
| SummaryStrip average    [Component:SummaryStrip] |
| DotChart 31 days        [Component:MonthChart] |
| Highlight caption       [Component:CaptionLine] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Icon Button _common-components.md §3.4; Standard Card _common-components.md §4.1; List Row _common-components.md §7.1; Charts _common-components.md §15; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant lets dots compress with column-header travel; 200% text variant wraps strip callouts to two lines without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the current month with coaching caption; Returning restores the selected month; Loading shows strip plus chart shimmer; Empty shows Log now copy; Success shows dots plus strip; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (dots expose per-day VoiceOver values), _app-wide-patterns.md §1.8 (pager arrows touch target 44pt minimum, coarse column headers 44pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large average 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with strip reflowing).
Entry and exit points: entry from WF-014, WF-015, and report citation; exit to WF-014, WF-017, and WF-024.
Cross-references: Source UC UC-008; Source EI EI-004; Owner function F-011.
Touch-target row: every tappable shows its size class — pager arrows 44pt, strip rows 46pt, column headers 44pt; dots are display-only below the floor with documented column-header equivalents in the 44 to 48 quick-ref range.
Thumb-zone placement: pager arrows sit at the edges in thumb reach; strip sits high as read-only verdict.
Meaning-group cap: 3 groups (pager, strip, chart) per Cowan.
Reactions: page change [Transition §4.3 Fade] plus [Haptic §3.0 Selection]; highlight [Haptic §3.1 Light]; offline cached month [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
