# WF-018 — Year in Pixels

**Screen**: `WF-018`

Trace: FS-018 | UC-009 | EI-008 | F-013 | Archetype Consumption | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights dense annual picture. Source UC: UC-009 (Year in Pixels grid with highlight and shareable render). Source FS: FS-018. Source EI: EI-008 (object reading is headline-first, evidence below). Owner function: F-013 Explore Year in Pixels.

Selected direction First Glance: year verdict line dominates, the dense grid is the evidence below. Structural interpretation: a compact year header frames completeness, the 365-cell grid is the single hero surface, mood chips filter the glow.

Scan Trace mapping: 1. Focal = pixel grid; 2. Supporting = mood highlight chips; 3. Decision = isolate a mood or open a day; 4. Primary action = highlight by mood; 5. Peripheral = share control and year stepper.

Screen Value Contract: primary value is the whole year as one picture; primary action is mood highlight; minimum evidence is the rendered grid; supporting information is days-logged caption; deferred information is single-day entries; carrier is the grid visualization object.

Entry: pixels teaser on WF-014; pixels entry on WF-017; report year-context link. Exit: back with highlight kept; logged-pixel drill to WF-024; share opens the system share flow.

## §B — Divergent Composition Concepts

Concept A (grid-first): year header on top, full grid in the middle, mood chips docked at the bottom. Composition canvas stack; hierarchy single focal picture; disclosure immediate grid then contextual filter; navigation column travel; mental model object-centric.

Concept B (filter-first): mood chips as the hero control on top with the grid dimmed until a mood is chosen. Composition control-led; hierarchy comparison across moods; disclosure choice before content; navigation same; mental model outcome-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-008 fidelity yes (unfiltered full-year picture first); UC-009 fidelity yes (grid plus highlight plus share). Pass.

Concept B check: distinct yes; neutral yes; EI-008 fidelity weak (asks users to choose before they have seen anything); UC fidelity yes but first impression is an empty dimmed grid. Pass with note.

Selection: Concept A wins because the unfiltered picture earns the highlight interaction, not the reverse.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because 365-cell density plus highlight plus year stepping plus share render is non-trivial state-heavy interaction): header plus grid plus chips.

Function Visibility Matrix: F-013 pixel explore IMMEDIATE (grid answers the screen); mood highlight CONTEXTUAL (isolates one mood after the picture lands); year header with share SECONDARY (frames plus exports); days-logged caption RARE (completeness for sparse years).

State Sequence: P0 entry shows grid shimmer; P1 year averages render 365 cells with neutral gaps; P2 chip tap glows matches and dims the rest; P3 stepper tap re-renders the new year keeping highlight; P4 share tap renders the image and opens the system flow; P5 failure shows inline retry with highlight kept.

Task Path: absorb the year (glance), isolate a mood (1 chip tap), travel years (stepper), open a day (column header tap to WF-024), share (1 tap). Pixel cells are display-only below the touch floor; 44pt month-column headers plus 44pt chips are the single-pointer equivalents, so no gesture-only path exists.

Function Placement + Disclosure Model: grid always visible; chips docked above the tab bar; header quiet on top; share beside the year label.

Risks: grid density on small screens; highlight discoverability; share render latency. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-017, WF-024.

## §E — Prototype Comparison

Prototype-A critique: strength is one-picture annual memory with instant filtering; weakness is small-cell legibility at the narrowest width.

Single-candidate screen: comparison is against rejected Concept B, which loses because leading with filters taxes the first visit without helping returning users.

Remove 30% stress test: remove the days-logged caption and the year stepper label down to arrows only. Result: grid plus chips plus share still answers the year; what regresses is sparse-year orientation, so completeness returns as one short caption line.

Power User stress test: mood isolation is repeated play; chips stay docked with active state sticky across years, highlight applies in place with no sheet, so each isolation costs one tap.

Recommendation: ship Prototype-A with a one-line completeness caption and sticky highlight state.

## §F — UX Direction Gate

Decision: Approve Concept A grid-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: grid-first order follows Gestalt common region (twelve month columns as one surface); capped groups follow Cowan 2001; 44pt chips and headers follow Fitts's law; minimal top options follow the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the pixels screen shows the whole year as one shareable picture with per-mood highlight.
Primary meaning and action: see the year, then isolate one mood or open a day.
Minimum evidence visible now: the 365-cell grid with month columns.
Supporting and deferred information: mood chips and completeness caption are supporting; single-day entries are deferred to the day screen.
Dominant information carrier: grid visualization object.
Grouping map and relationship type: header group (year label plus share, common-region frame); grid group (twelve columns, proximity siblings); chip group (four filters, similarity siblings acting as one control).
Container inventory with justification: grid surface (one semantic boundary for the year object); chip row (one interaction boundary for filtering); header bar (one frame boundary); single container level holds throughout.
Open-space role: space between header and grid marks the grid as the hero; space above chips separates reading from filtering.
Overload / long-content strategy: grid scrolls vertically inside margins; unlogged cells stay neutral; landscape keeps all twelve columns reachable; share renders from cached aggregates.
Empty-state value and next action: zero-entry years show the shareable-picture promise with a Log now control.
Visual Hierarchy #1 → #4 (eye-priority order): 1) pixel grid 2) mood highlight chips 3) year header with share 4) days-logged caption.
Content Zones Map (A/B/C/D): Consumption archetype — A Hero Media (grid), B Key Info plus action (header with share), C Detailed Content (chip-filtered glow), D none (tab bar persists as utility).
ASCII layout with component references:
```
+--------------------------------------+
| YearHeader + Share      [Component:YearHeader] |
| PixelGrid 12 columns    [Component:PixelGrid] |
| PixelGrid continued     [Component:PixelGrid] |
| ChipRow 4 moods         [Component:MoodChips] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Icon Button _common-components.md §3.4; Tag / Chip _common-components.md §10.3; Toast _common-components.md §8.1; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps columns inside margins with vertical scroll; 200% text variant wraps chips to two rows without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the unfiltered grid with coaching caption; Returning restores the highlight mood; Loading shows grid shimmer; Empty shows Log now copy; Success shows the full grid; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (grid exposes month summaries plus per-day values to VoiceOver), _app-wide-patterns.md §1.8 (chips and column headers touch target at 44pt minimum, 8pt spacing, grid cells display-only by documented exception), _app-wide-patterns.md §1.3 (body text 4.5:1, large header 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with chips wrapping).
Entry and exit points: entry from WF-014, WF-017, and report link; exit back, drill to WF-024, and system share.
Cross-references: Source UC UC-009; Source EI EI-008; Owner function F-013.
Touch-target row: every tappable shows its size class — share control 44pt, mood chips 44pt, column headers 44pt; pixel cells are display-only with documented equivalents in the 44 to 48 quick-ref range.
Thumb-zone placement: chips dock above the tab bar in thumb reach; share sits high with the year label as read-only frame.
Meaning-group cap: 3 groups (header, grid, chips) per Cowan.
Reactions: highlight applies in place [Haptic §3.1 Light]; year change [Transition §4.3 Fade]; share confirm [Toast §2.1]; offline cached grid [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
