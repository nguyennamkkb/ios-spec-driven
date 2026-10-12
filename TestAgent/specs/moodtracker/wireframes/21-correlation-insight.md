# WF-021 — Correlation Insight

**Screen**: `WF-021`

Trace: FS-021 | UC-011 | EI-004 | F-018 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights driver judgment review. Source UC: UC-011 (top-3 correlation callout computed on-device). Source FS: FS-021. Source EI: EI-004 (verdict-first reading). Owner function: F-018 Review correlation insight.

Selected direction First Glance: verdict dominates, evidence below. Structural interpretation: one top-driver verdict, two ranked runners-up, a one-line method note with an evidence door.

Scan Trace mapping: 1. Focal = driver verdict; 2. Supporting = ranked second and third rows; 3. Decision = trust or verify; 4. Primary action = open driver evidence; 5. Peripheral = method footnote.

Screen Value Contract: primary value is the one judgment about what moves the mood; primary action is opening evidence; minimum evidence is the top driver with its delta; supporting information is runners-up plus coverage; deferred information is full bar detail; carrier is the verdict card.

Entry: driver row on WF-020; weekly and monthly report driver sections. Exit: back with ranking intact; driver tap opens WF-020 preselected to that driver.

## §B — Divergent Composition Concepts

Concept A (verdict-first): single top-driver headline card, ranked list below, method footnote docked at the bottom. Composition vertical stack; hierarchy single focal judgment; disclosure immediate verdict then contextual runners-up; navigation drill to evidence; mental model outcome-centric.

Concept B (equal-rank): three equally weighted driver cards in one list with no headline. Composition flat comparison; hierarchy parallel; disclosure simultaneous trivia; navigation same; mental model object-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (one judgment first); UC-011 fidelity yes (ranking with deltas and coverage). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (three equal rows read as trivia, dodges the decision the screen owes); UC fidelity partial. Pass with note.

Selection: Concept A wins because ranking exists to recommend one behavior change.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because ranked judgment plus coverage gating plus evidence handoff is non-trivial contextual interaction): verdict plus ranked list plus footnote.

Function Visibility Matrix: F-018 insight review IMMEDIATE (verdict answers the screen); ranked list CONTEXTUAL (runners-up qualify the verdict); method footnote SECONDARY (trust for skeptics); evidence control PROGRESSIVE (verification after judgment).

State Sequence: P0 entry shows insight shimmer; P1 verdict plus two ranked rows render with deltas; P2 driver tap opens WF-020 preselected; P3 below-threshold row keeps its coverage note instead of navigating; P4 failure shows inline retry with cached ranking kept.

Task Path: read verdict (glance), qualify with runners-up (scroll), verify (1 tap to evidence), add evidence when below threshold (redirect to tagging). All single-pointer taps; no gesture path exists.

Function Placement + Disclosure Model: verdict always visible; runners-up visible after verdict; footnote docked; evidence opens from cache per row.

Risks: verdict over-trust without coverage reading; below-threshold confusion vs failure; evidence handoff expectations. Related screens referenced here only inside WF-001 to WF-052 range: WF-020, WF-014, WF-022.

## §E — Prototype Comparison

Prototype-A critique: strength is one clear recommendation with honest coverage; weakness is skeptical users wanting method detail first.

Single-candidate screen: comparison is against rejected Concept B, which loses because equal weight reads as trivia rather than guidance.

Remove 30% stress test: remove the method footnote and shrink runners-up to one line each. Result: verdict plus two compact rows still answers the screen; what regresses is trust for skeptics, so method returns as a single short line with the evidence control beside it.

Power User stress test: driver verification is occasional; evidence opens in one tap with the driver preselected, no sheet or mode switch, so verification stays cheap.

Recommendation: ship Prototype-A with a one-line method note plus per-row evidence control.

## §F — UX Direction Gate

Decision: Approve Concept A verdict-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: verdict-first order follows Gestalt similarity (one headline family above one ranking family); group cap follows Cowan 2001; 44pt evidence controls follow Fitts's law; one recommendation follows the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the insight screen names the one activity that most moves the mood and proves it with ranked evidence.
Primary meaning and action: read the verdict, then verify a driver.
Minimum evidence visible now: top-driver headline with its delta note.
Supporting and deferred information: second and third drivers plus method note are supporting; full bars are deferred to the activity screen.
Dominant information carrier: verdict card with ranked list beneath.
Grouping map and relationship type: verdict group (headline plus delta, common-region judgment unit); ranking group (two rows, similarity siblings sharing one model); trust group (method note plus evidence control, proximity siblings).
Container inventory with justification: verdict card (one semantic boundary for the judgment); ranked rows (one interaction boundary per driver); evidence control (one control boundary); no nested cards.
Open-space role: space between verdict and ranking separates judgment from qualification; space above the footnote marks trust as optional.
Overload / long-content strategy: ranking never exceeds three rows; footnote docks; larger text wraps delta notes.
Empty-state value and next action: below-threshold states show the driver-ranking promise with a tagging control, distinct from a failed computation.
Visual Hierarchy #1 → #4 (eye-priority order): 1) driver verdict 2) ranked driver rows 3) evidence control 4) method footnote.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (verdict), B Engagement (ranking), C Discovery (evidence door), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Drivers          [Component:NavBar] |
| VerdictCard top driver  [Component:VerdictCard] |
| DriverRow second        [Component:DriverRow] |
| DriverRow third         [Component:DriverRow] |
| Footnote + Evidence     [Component:EvidenceBar] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Standard Card _common-components.md §4.1; List Row _common-components.md §7.1; Primary Button _common-components.md §3.1; Banner _common-components.md §8.5; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps delta notes inside margins; 200% text variant wraps driver rows to two lines without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the verdict with coaching caption; Returning restores the intact ranking; Loading shows shimmer; Empty shows tagging copy; Success shows verdict plus rows; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (verdict and rows expose VoiceOver labels in logical order), _app-wide-patterns.md §1.8 (evidence link touch target 44pt minimum, driver rows 46pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large verdict 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with rows reflowing).
Entry and exit points: entry from WF-020 and report sections; exit back and drill to WF-020 preselected.
Cross-references: Source UC UC-011; Source EI EI-004; Owner function F-018.
Touch-target row: every tappable shows its size class — evidence link 44pt, driver rows 46pt, evidence control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: verdict sits high as read-only; evidence control docks above the tab bar in thumb reach.
Meaning-group cap: 3 groups (verdict, ranking, trust) per Cowan.
Reactions: insight render [Haptic §3.1 Light]; evidence opens [Transition §4.2 Ease]; offline cached ranking [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
