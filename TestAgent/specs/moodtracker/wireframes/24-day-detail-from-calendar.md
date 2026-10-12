# WF-024 — Day Detail From Calendar

**Screen**: `WF-024`

Trace: FS-024 | UC-002 | EI-003 | F-008 | Archetype Consumption | Importance Supporting | Density Light | Group g7.

## §A — Domain + Sources

Domain scope: G7 History and Export single-day entry review. Source UC: UC-002 (multi-entry day with count and time order). Source FS: FS-024. Source EI: EI-003 (day entries read as one ordered list under the popped day header). Owner function: F-008 Browse multi-entry day.

Selected direction First Glance: selected day pops, entries read as one ordered list beneath. Structural interpretation: a compact day header frames count and tone, the time-ordered list is the hero, a same-day add control docks at the bottom.

Scan Trace mapping: 1. Focal = day entry list; 2. Supporting = day header; 3. Decision = open an entry or add one; 4. Primary action = open entry; 5. Peripheral = adjacent-day stepper.

Screen Value Contract: primary value is keeping morning and evening entries separate; primary action is opening an entry; minimum evidence is entries in time order; supporting information is count plus dominant mood; deferred information is full entry detail; carrier is the ordered list.

Entry: selected-day strip on WF-023; pixel column on WF-018; best-day link resolving to a single day. Exit: back with day kept; entry tap opens entry detail; add control starts same-day check-in.

## §B — Divergent Composition Concepts

Concept A (list-first): day header on top, time-ordered entry rows in the middle, add control docked at the bottom. Composition vertical stack; hierarchy single focal list; disclosure immediate entries then contextual header; navigation drill to entry; mental model object-centric.

Concept B (header-first): day summary hero with entries collapsed behind expandable rows. Composition summary backbone; hierarchy single summary; disclosure summary before rows; navigation same; mental model outcome-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-003 fidelity yes (ordered list under the popped header); UC-002 fidelity yes (count plus time order plus add path). Pass.

Concept B check: distinct yes; neutral yes; EI-003 fidelity weak (summary hides the morning-versus-evening split this screen exists to preserve); UC fidelity partial. Pass with note.

Selection: Concept A wins because a summary collapses the exact split multi-entry days must keep.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because time-ordered rows plus removed-entry refresh plus same-day add is non-trivial state-heavy interaction): header plus list plus add control.

Function Visibility Matrix: F-008 day browse IMMEDIATE (list answers the screen); day header CONTEXTUAL (frames with count and tone); add control SECONDARY (gap logging after reading); adjacent-day stepper PROGRESSIVE (travel after absorption).

State Sequence: P0 entry shows list shimmer plus header placeholder; P1 header plus entries render in time order; P2 entry tap opens entry detail from cache; P3 removed entry shows its note and the list refreshes with corrected count; P4 add tap starts same-day check-in; P5 blank day shows never-logged copy with add emphasized; P6 failure shows inline retry with day kept.

Task Path: read order (scroll), open one entry (1 tap), add for this date (1 tap), step to neighbor (1 tap). All single-pointer taps; no gesture path exists.

Function Placement + Disclosure Model: list always visible; header persistent but quiet; add control docked above the tab bar; stepper inside the header.

Risks: removed-entry confusion; blank-day orientation; stepper discoverability. Related screens referenced here only inside WF-001 to WF-052 range: WF-023, WF-018, WF-010.

## §E — Prototype Comparison

Prototype-A critique: strength is honest time order with a visible repair path; weakness is thin single-entry days looking sparse.

Single-candidate screen: comparison is against rejected Concept B, which loses because collapsing rows defeats the reason this screen separates from the grid.

Remove 30% stress test: remove the adjacent-day stepper and shrink the header to one line. Result: header plus list plus add still answers the day; what regresses is neighbor travel, so stepping returns as two compact arrows inside the header line rather than its own control.

Power User stress test: therapy review hops across days; entry opens cost one tap, add costs one tap, stepping costs one tap, with no sheets in the read path.

Recommendation: ship Prototype-A with a one-line header carrying compact steppers.

## §F — UX Direction Gate

Decision: Approve Concept A list-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: list-first order follows Gestalt proximity (one chronological family); group cap follows Cowan 2001; 48pt rows follow Fitts's law; single read path follows the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the day screen shows everything logged on one date in time order and opens any entry.
Primary meaning and action: read the order, then open or add an entry.
Minimum evidence visible now: entry rows in time order under a count header.
Supporting and deferred information: dominant mood plus stepper are supporting; full entry detail is deferred to the entry screen.
Dominant information carrier: ordered list with header frame.
Grouping map and relationship type: header group (date plus count plus tone, common-region frame); list group (rows in time order, proximity siblings); write group (add control apart, separate interaction family because it writes rather than reads).
Container inventory with justification: header bar (one semantic boundary framing the day); entry rows (one interaction boundary per entry); add control (one write boundary); no nested cards.
Open-space role: space between header and list separates frame from content; space above the add control marks writing as distinct from reading.
Overload / long-content strategy: Light density — lists rarely exceed a few rows; longer days scroll with the header sticky and the add control docked.
Empty-state value and next action: blank days show the never-logged copy with the add control emphasized.
Visual Hierarchy #1 → #4 (eye-priority order): 1) day entry list 2) day header 3) add control 4) adjacent-day stepper.
Content Zones Map (A/B/C/D): Consumption archetype — A Hero Media (none, list is the hero surface), B Key Info plus action (header with add control), C Detailed Content (entry rows), D none (tab bar persists as utility).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Day Detail       [Component:NavBar] |
| DayHeader count+mood    [Component:DayHeader] |
| EntryRow morning        [Component:EntryRow] |
| EntryRow evening        [Component:EntryRow] |
| AddControl same-day     [Component:AddControl] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; List Row _common-components.md §7.1; Primary Button _common-components.md §3.1; Tag / Chip _common-components.md §10.3; Banner _common-components.md §8.5; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Light default above (Medium/Dense rule still documented); narrow-width variant keeps mood marks beside timestamps; 200% text variant wraps rows to two lines without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the list with orientation caption; Returning restores the same day; Loading shows shimmer; Empty shows never-logged copy with emphasized add; Success shows header plus rows; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (rows expose VoiceOver labels with mood, tags, and time in order), _app-wide-patterns.md §1.8 (entry rows and add control touch target at 48pt, stepper 44pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large header 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with rows reflowing).
Entry and exit points: entry from WF-023, WF-018, and best-day links; exit back, drill to entry detail, and start check-in.
Cross-references: Source UC UC-002; Source EI EI-003; Owner function F-008.
Touch-target row: every tappable shows its size class — stepper 44pt, entry rows 48pt, add control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: add control docks above the tab bar in the primary thumb zone; rows fill the middle band.
Meaning-group cap: 3 groups (header, list, add) per Cowan.
Reactions: day render [Haptic §3.1 Light]; entry opens [Transition §4.2 Ease]; offline cached day [Banner §2.5]; removed-entry refresh uses the inline update pattern [Progress Inline §2.7]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
