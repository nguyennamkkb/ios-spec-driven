# WF-019 — Mood Count Detail

**Screen**: `WF-019`

Trace: FS-019 | UC-010 | EI-004 | F-014 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights mood distribution review. Source UC: UC-010 (Mood Count plus average with badge-tap filter). Source FS: FS-019. Source EI: EI-004 (verdict-first reading). Owner function: F-014 Review mood counts.

Selected direction First Glance: verdict dominates, evidence below. Structural interpretation: the distribution ring is the verdict shape, the average chip condenses it, badges invite timeline narrowing.

Scan Trace mapping: 1. Focal = distribution ring with counts; 2. Supporting = average chip; 3. Decision = filter the timeline by mood; 4. Primary action = tap a mood badge; 5. Peripheral = open filtered timeline.

Screen Value Contract: primary value is quantifying the month split; primary action is badge filtering; minimum evidence is four counts; supporting information is the average; deferred information is the timeline itself; carrier is the ring visualization with badges.

Entry: Mood Count teaser on WF-014; weekly and monthly report distribution links. Exit: back with badge filter kept; active badge opens the filtered timeline; clear returns to unfiltered.

## §B — Divergent Composition Concepts

Concept A (ring-first): count verdict header, proportion ring with four badges, timeline link at the bottom. Composition vertical stack; hierarchy single focal distribution; disclosure immediate split then progressive filter; navigation drill to timeline; mental model outcome-centric.

Concept B (average-first): average chip as hero with the ring as a compact strip beneath. Composition numeral hero; hierarchy single number; disclosure simultaneous summary; navigation same; mental model outcome-centric but lossy. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (split first, average second); UC-010 fidelity yes (counts plus average plus badge filter). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (one average erases the split — equal parts Great and Down reads the same as all Good); UC fidelity partial. Pass with note.

Selection: Concept A wins because the distribution keeps the truth the average hides.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because badge filtering plus average computation plus timeline handoff is non-trivial contextual interaction): header plus ring plus badges plus timeline link.

Function Visibility Matrix: F-014 count review IMMEDIATE (ring answers the screen); average chip CONTEXTUAL (condenses after the split); mood badges PROGRESSIVE (invite narrowing after understanding); timeline link SECONDARY (follow-through for engaged users).

State Sequence: P0 entry shows chart shimmer plus badge placeholders; P1 counts render ring plus badges plus average; P2 badge tap activates and shows that mood result count; P3 open control drills to the filtered timeline; P4 clear resets to none; P5 failure shows inline retry with badge state kept.

Task Path: read split (glance), condense (average), narrow (1 badge tap), follow through (1 tap to timeline), clear (1 tap). All single-pointer taps; no gesture path exists.

Function Placement + Disclosure Model: ring always visible; average beside the total; badges below the ring; timeline link appears with the result count once a badge is active.

Risks: zero-count badges misread as missing; average misread as the whole story; timeline handoff expectations. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-010, WF-022.

## §E — Prototype Comparison

Prototype-A critique: strength is honest split with direct filter follow-through; weakness is average-chip prominence tempting shortcut reading.

Single-candidate screen: comparison is against rejected Concept B, which loses because one number cannot carry a four-way split.

Remove 30% stress test: remove the average chip and the result-count line. Result: ring plus badges still answers the split; what regresses is comparability and handoff clarity, so the average returns as one compact chip and the link keeps its count line.

Power User stress test: mood filtering is repeated during therapy prep; badges stay visible with sticky active state, timeline opens in one tap, clearing costs one tap, so no disclosure buries the loop.

Recommendation: ship Prototype-A with a compact average chip and a counted timeline link.

## §F — UX Direction Gate

Decision: Approve Concept A ring-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: ring-first order follows Gestalt similarity (four badges as one distribution family); group cap follows Cowan 2001; 44pt badges follow Fitts's law; single recommended path follows the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the count screen quantifies how moods split and narrows the timeline to one mood.
Primary meaning and action: read the split, then filter by badge.
Minimum evidence visible now: four mood counts drawn as ring plus badges.
Supporting and deferred information: average chip and result count are supporting; timeline rows are deferred to the timeline screen.
Dominant information carrier: ring visualization with badge controls.
Grouping map and relationship type: header group (total plus average, common-region quantifiers); distribution group (ring plus badges, similarity siblings in two encodings); link group (result count plus open control, proximity siblings).
Container inventory with justification: verdict header card (one semantic boundary for the range total); ring surface (one boundary for the distribution); timeline link row (one interaction boundary); no nested cards.
Open-space role: space between ring and badges separates reading from acting; space above the link marks follow-through as optional.
Overload / long-content strategy: zero-count badges render dimmed but visible; layout never exceeds one screenful; larger text wraps badge labels.
Empty-state value and next action: zero-entry ranges show the quantify-the-month promise with a Log now control, distinct from a valid split where one mood is simply zero.
Visual Hierarchy #1 → #4 (eye-priority order): 1) distribution ring with counts 2) average chip 3) mood badges 4) timeline link.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (ring), B Engagement (badges), C Discovery (timeline link), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Mood Count       [Component:NavBar] |
| VerdictHeader total     [Component:VerdictHeader] |
| AverageChip             [Component:AverageChip] |
| RingChart 4 counts      [Component:RingChart] |
| BadgeRow 4 badges       [Component:BadgeRow] |
| TimelineLink open       [Component:TimelineLink] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Standard Card _common-components.md §4.1; Tag / Chip _common-components.md §10.3; Primary Button _common-components.md §3.1; Badge _common-components.md §8.6; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant wraps badges to two rows; 200% text variant stacks the average chip below the total without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the ring with coaching caption; Returning restores the active badge; Loading shows shimmer; Empty shows Log now copy; Success shows ring plus badges; Error shows inline retry; Disabled covers the no-permission case where filtering stays local and nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (ring exposes per-mood VoiceOver counts in order), _app-wide-patterns.md §1.8 (badges and chips touch target at 44pt minimum, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large counts 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with badges wrapping).
Entry and exit points: entry from WF-014 and report links; exit back, drill to the filtered timeline, and clear inline.
Cross-references: Source UC UC-010; Source EI EI-004; Owner function F-014.
Touch-target row: every tappable shows its size class — average chip 44pt, badges 44pt, open control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: badges sit in the middle band in thumb reach; open control docks above the tab bar.
Meaning-group cap: 3 groups (header, distribution, link) per Cowan.
Reactions: badge activation [Haptic §3.0 Selection] plus [Toast §2.1]; count render [Haptic §3.1 Light]; offline cached counts [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
