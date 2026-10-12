# WF-025 — Habit List

**Screen**: `WF-025`

Trace: FS-025 | UC-013 | EI-005 | F-022 | Archetype Management | Importance Core | Density Medium | Group g4.

## §A — Domain + Sources

Domain scope: G4 Habits and Streaks daily routine surface. Source UC: UC-013 (habit check grid with today completion). Source FS: FS-025. Source EI: EI-005 (streak and progress persist as ambient proof and never alarm). Owner function: F-022 Check habit for today.

Selected direction First Glance: progress persists as ambient proof beside actionable controls, never alarming. Structural interpretation: a quiet today-progress header frames the job, checkable rows carry the action, a footer manages membership.

Scan Trace mapping: 1. Focal = today checkboxes; 2. Supporting = today progress header; 3. Decision = check, open detail, or create; 4. Primary action = check for today; 5. Peripheral = create and archive.

Screen Value Contract: primary value is checking off today routine; primary action is the checkbox tap; minimum evidence is rows with today states; supporting information is the progress fraction; deferred information is weekly grids; carrier is the actionable list.

Entry: Habits entry from the More stack; return from WF-026 with scroll kept; evening reminder deep link when checks are open. Exit: row tap opens WF-026; create control opens creation; check-in stays reachable.

## §B — Divergent Composition Concepts

Concept A (check-first): rows with large leading checkboxes dominate, progress header is a quiet one-line caption on top. Composition actionable list; hierarchy control-first; disclosure immediate checks then contextual proof; navigation drill to detail; mental model outcome-centric.

Concept B (progress-hero): progress fraction as hero card with rows beneath. Composition proof-led stack; hierarchy single numeral; disclosure proof before task; navigation same; mental model outcome-centric but celebratory.

Concept C (grouped-sections): habits grouped by cadence sections (daily, weekly) with section headers plus checkboxes. Composition sectioned management list; hierarchy comparison across groups; disclosure grouped disclosure; navigation drill plus filter; mental model object-centric.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-005 fidelity yes (ambient proof beside controls, no alarm); UC-013 fidelity yes (checks plus progress plus create). Pass.

Concept B check: distinct yes; neutral yes; EI-005 fidelity partial (fraction celebrates or shames without offering the next tap); UC fidelity yes. Pass with note.

Concept C check: distinct yes; neutral yes; EI-005 fidelity yes; UC fidelity yes but grouping adds structure most users do not need at three habits. Pass with note.

Candidate selection input: Concept A and Concept C advance to prototype; Concept B is kept as fallback because proof without controls stalls the daily job.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A): quiet header plus check rows plus footer.

Function Visibility Matrix: F-022 today check IMMEDIATE (checkboxes answer the screen); progress header CONTEXTUAL (proof after rows); habit identity rows SECONDARY (names behind the gesture); footer create plus archive PROGRESSIVE (membership after today job).

State Sequence: P0 entry shows list shimmer plus header placeholder; P1 rows plus header fraction render; P2 unchecked tap marks done with spinner then fraction update; P3 checked tap clears with fraction update; P4 row tap (outside checkbox) opens WF-026; P5 no-habits state shows never-created copy with emphasized create; P6 failure returns the checkbox to its prior state with retry.

Task Path: scan unchecked rows (glance), check one (1 tap), confirm fraction (read), open detail when curious (1 tap), create when empty (1 tap). Checkbox and row tap are separate single-pointer targets sharing one row; no gesture path exists.

Function Placement + Disclosure Model: checkboxes always visible at row leading edge; header quiet on top; footer docked; archive behind a text-level link.

Risks: checkbox versus row-tap ambiguity; fraction shaming perception; offline queue expectations.

Prototype-B (from Concept C): cadence sections plus same check mechanics.

Function Visibility Matrix: same function set; section headers SECONDARY (orientation for larger lists); checks IMMEDIATE within each section; footer PROGRESSIVE.

State Sequence: P0 entry renders sections with shimmer; P1 grouped rows plus fraction render; P2 check and uncheck behave as in Prototype-A; P3 section collapse is display-only and never hides unchecked rows by default; P4 failure recovers identically.

Task Path: locate cadence section, check within it, open detail identically. Single-pointer throughout.

Function Placement + Disclosure Model: sections organize but never gate; unchecked rows are never collapsed by default.

Risks: section overhead for short lists; header repetition; small-list users slowed. Related screens referenced here only inside WF-001 to WF-052 range: WF-026, WF-005, WF-034.

## §E — Prototype Comparison

Prototype-A strengths: fastest daily job, zero grouping overhead, clearest checkbox targets. Weaknesses: long lists lose orientation past a dozen habits.

Prototype-B strengths: orientation for long lists. Weaknesses: section chrome taxes the common three-habit case.

Remove 30% stress test: remove section headers and the archived-habits link from the first view. Result: checks plus fraction plus create still answer the routine; what regresses is long-list orientation, so grouping returns only as an automatic rule once the list grows, never as default chrome.

Power User stress test: daily checking is the highest-frequency habit loop; checkboxes stay exposed with inline spinners and immediate fraction updates, no sheets or confirm steps, so each check costs one tap.

Comparison table: speed A wins; orientation B wins for long lists; simplicity A wins; build cost A wins; power-user cost tie. Recommendation: ship Prototype-A flat list with automatic grouping deferred until list length demands it.

## §F — UX Direction Gate

Decision: Approve Concept A check-first flat list.

Evidence: 3 Low-Fi concepts checked; 2 functional prototypes with state sequences; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: check-first order follows Gestalt similarity (identical row gesture family); flat cap near 4 visible rows follows Cowan 2001 with disclosure for longer lists; 44pt checkboxes follow Fitts's law; one primary gesture follows the Hick-Hyman law; inline spinners hold the Doherty Threshold contract; ambient proof follows WCAG non-alarm guidance and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the habit list lets the user check off today routine in one tap per habit with quiet proof.
Primary meaning and action: see what is open today, then check it.
Minimum evidence visible now: habit rows with today checkbox states.
Supporting and deferred information: progress fraction plus names are supporting; weekly grids are deferred to detail.
Dominant information carrier: actionable list with leading controls.
Grouping map and relationship type: header group (fraction plus caption, common-region proof unit); rows group (names plus checkboxes, similarity siblings sharing one gesture); footer group (create plus archive, proximity siblings managing membership).
Container inventory with justification: header strip (one semantic boundary framing the daily job); habit rows (one interaction boundary per habit); footer bar (one management boundary); no nested cards.
Open-space role: space between header and rows separates proof from task; space above the footer separates today job from membership.
Overload / long-content strategy: rows scroll with the header sticky and footer docked; automatic grouping only past a long-list threshold; archived habits live behind a text-level link.
Empty-state value and next action: no active habits show the never-created copy with the create control emphasized, distinct from a day where all habits are unchecked.
Visual Hierarchy #1 → #4 (eye-priority order): 1) today checkboxes 2) today progress header 3) habit names with history marks 4) footer create plus archive.
Content Zones Map (A/B/C/D): Management archetype — A none, B Actionable List (rows with checks), C none, D Navigation plus filter plus edit bar (footer with create).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Habits           [Component:NavBar] |
| ProgressHeader fraction [Component:ProgressHeader] |
| HabitRow [x] Walk       [Component:HabitRow] |
| HabitRow [ ] Yoga       [Component:HabitRow] |
| HabitRow [ ] Swim       [Component:HabitRow] |
| Footer create+archive   [Component:ListFooter] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; TabBar _common-components.md §2; Checkbox _common-components.md §9.2; List Row _common-components.md §7.1; Primary Button _common-components.md §3.1; Toast _common-components.md §8.1; Progress Inline _common-components.md §8.7.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant keeps checkbox plus name on one line; 200% text variant wraps names to two lines with checkboxes fixed at the leading edge.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows rows with coaching caption; Returning restores checkbox states; Loading shows shimmer; Empty shows never-created copy; Success shows rows plus fraction; Error shows inline retry with prior state kept; Disabled covers locked habits where the checkbox stays inactive with an explanatory note.
Accessibility notes cite _app-wide-patterns.md §1.1 (each checkbox exposes a VoiceOver label with habit name and state), _app-wide-patterns.md §1.8 (checkboxes expanded to touch target 44pt minimum, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large fraction 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with rows reflowing).
Entry and exit points: entry from More stack, WF-026 return, and reminder link; exit to WF-026 and creation.
Cross-references: Source UC UC-013; Source EI EI-005; Owner function F-022.
Touch-target row: every tappable shows its size class — today checkboxes 44pt, habit rows 48pt tall, create control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: checkboxes sit at the leading edge of the middle band in thumb reach; create docks above the tab bar.
Meaning-group cap: 3 groups (header, rows, footer) per Cowan.
Reactions: check marks done [Haptic §3.4 Success] plus [Toast §2.1]; uncheck [Haptic §3.1 Light]; offline queued check [Banner §2.5]; row opens detail [Transition §4.2 Ease]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
