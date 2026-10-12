# WF-022 — Weekly Report

**Screen**: `WF-022`

Trace: FS-022 | UC-012 | EI-004 | F-019 | Archetype Discovery | Importance Supporting | Density Medium | Group g3.

## §A — Domain + Sources

Domain scope: G3 Charts and Insights Monday story review. Source UC: UC-012 (weekly insight generated on-device every Monday when 4 or more entries exist). Source FS: FS-022. Source EI: EI-004 (verdict-first reading). Owner function: F-019 View weekly insight report.

Selected direction First Glance: verdict dominates, evidence below. Structural interpretation: one report verdict card tells the week moral, best-day and driver sections prove it.

Scan Trace mapping: 1. Focal = report verdict card; 2. Supporting = best-day evidence; 3. Decision = open the week or the driver; 4. Primary action = open best-day week; 5. Peripheral = method caption.

Screen Value Contract: primary value is absorbing the week story in one pass; primary action is opening week evidence; minimum evidence is best day plus direction; supporting information is the top driver; deferred information is full charts; carrier is the verdict card set.

Entry: weekly insight card on WF-014; Monday reminder deep link; reports history entry. Exit: back with week kept; best-day link to WF-015; driver link to WF-021.

## §B — Divergent Composition Concepts

Concept A (story-first): verdict card on top, best-day section below, driver section last. Composition vertical narrative stack; hierarchy single focal moral; disclosure immediate claim then contextual proof; navigation drill to evidence; mental model outcome-centric.

Concept B (evidence-side-by-side): best-day and driver sections as equal twin cards with the verdict as a thin caption on top. Composition parallel proof; hierarchy comparison; disclosure simultaneous evidence; navigation same; mental model object-centric. Kept for divergence evidence.

## §C — Low-Fi Structural Evidence

Concept A check: distinct yes; neutral yes; EI-004 fidelity yes (takeaway first, confirmation second); UC-012 fidelity yes (threshold plus cadence plus evidence links). Pass.

Concept B check: distinct yes; neutral yes; EI-004 fidelity weak (proof before the claim reads as homework); UC fidelity yes but Monday glance slows. Pass with note.

Selection: Concept A wins because the verdict-first card delivers the takeaway and lets evidence serve confirmation.

## §D — Functional Prototype Sprint

Prototype-A (from Concept A, built because threshold gating plus week evidence plus driver handoff is non-trivial state-heavy interaction): verdict plus two evidence sections.

Function Visibility Matrix: F-019 report review IMMEDIATE (verdict answers the screen); best-day evidence CONTEXTUAL (proves with the week own data); top-driver evidence CONTEXTUAL (explains alongside); method caption RARE (trust for first-time readers only).

State Sequence: P0 entry shows report shimmer; P1 verdict plus both evidence sections render for a qualifying week; P2 best-day tap opens WF-015 at the reported week; P3 driver tap opens WF-021; P4 below-threshold week shows Log now copy; P5 missing week keeps the archive note; P6 failure shows inline retry with week kept.

Task Path: read moral (glance), confirm with best day (1 tap), explain with driver (1 tap), return (system back). All single-pointer taps; no gesture path exists.

Function Placement + Disclosure Model: verdict always visible; both evidence sections visible after verdict; method caption as one quiet line; links open from cache.

Risks: threshold confusion vs failure; aged-out week links; driver section duplicating the ranking screen. Related screens referenced here only inside WF-001 to WF-052 range: WF-014, WF-015, WF-021.

## §E — Prototype Comparison

Prototype-A critique: strength is one-pass Monday story with direct proof doors; weakness is below-threshold disappointment for sparse weeks.

Single-candidate screen: comparison is against rejected Concept B, which loses because assembling the story from twin proof cards taxes every Monday.

Remove 30% stress test: remove the method caption and shrink the driver section to one line with its link. Result: verdict plus best day still tells the story; what regresses is driver context, so the driver returns as a single compact line rather than a full section.

Power User stress test: Monday reading is weekly, not daily; both evidence doors stay one tap away with no sheets, so the occasional deep read costs two taps total.

Recommendation: ship Prototype-A with a compact one-line driver row.

## §F — UX Direction Gate

Decision: Approve Concept A story-first.

Evidence: 2 Low-Fi concepts checked; 1 functional prototype with state sequence; visibility matrix; Remove 30% and Power User results recorded.

Rationale citing research law: story-first order follows Gestalt common region (one moral group above two proof groups); group cap follows Cowan 2001; 44pt links follow Fitts's law; single moral follows the Hick-Hyman law; shimmer holds the Doherty Threshold contract; floors follow WCAG and Apple HIG.

No silent override of the selected direction. No new behavior invented.

## §G — Approved Wireframe

Screen value sentence: the weekly report tells what the week story was and links each claim to its chart.
Primary meaning and action: read the moral, then open the week or the driver.
Minimum evidence visible now: week headline with best day and average direction.
Supporting and deferred information: best-day values plus driver delta are supporting; full charts are deferred to chart screens.
Dominant information carrier: verdict card set in narrative order.
Grouping map and relationship type: verdict group (headline alone, single moral unit); best-day group (values plus open control, proximity siblings); driver group (note plus link, similarity siblings).
Container inventory with justification: verdict card (one semantic boundary for the moral); best-day section card (one boundary for proof); driver row (one interaction boundary); no nested cards.
Open-space role: space between verdict and proof separates claim from confirmation; space above the caption marks method as peripheral.
Overload / long-content strategy: sections scroll under a sticky verdict; landscape keeps driver note beside its link; larger text wraps values.
Empty-state value and next action: below-threshold weeks show the Monday-story promise with a Log now control, distinct from a failed generation.
Visual Hierarchy #1 → #4 (eye-priority order): 1) report verdict card 2) best-day evidence 3) top-driver evidence 4) method caption.
Content Zones Map (A/B/C/D): Discovery archetype — A Hero (verdict), B Engagement (best day), C Discovery (driver), D Utility (tab bar).
ASCII layout with component references:
```
+--------------------------------------+
| NavBar Weekly Report    [Component:NavBar] |
| VerdictCard week moral  [Component:VerdictCard] |
| BestDay values + open   [Component:BestDayBlock] |
| DriverRow delta + link  [Component:DriverRow] |
| MethodCaption           [Component:CaptionLine] |
| TabBar                  [Component:TabBar] |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: NavBar _common-components.md §1; Standard Card _common-components.md §4.1; List Row _common-components.md §7.1; Tag / Chip _common-components.md §10.3; Banner _common-components.md §8.5; Skeleton _common-components.md §12.4.
Layout variants (≥1 for Medium/Dense): Medium default above; narrow-width variant stacks values above controls; 200% text variant wraps verdict and values without truncation.
States covered: First Visit, Returning, Error, Loading, Empty, Success, Disabled. First Visit shows the story with cadence caption; Returning restores the reported week; Loading shows shimmer; Empty shows below-threshold copy with Log now; Success shows verdict plus evidence; Error shows inline retry; Disabled covers the no-permission case where nothing is gated.
Accessibility notes cite _app-wide-patterns.md §1.1 (verdict, values, and links expose VoiceOver labels in narrative order), _app-wide-patterns.md §1.8 (best-day link and driver link touch target 44pt minimum, open control 48pt, 8pt spacing), _app-wide-patterns.md §1.3 (body text 4.5:1, large headline 3:1), _app-wide-patterns.md §1.2 (Dynamic Type to 200% with values reflowing).
Entry and exit points: entry from WF-014, reminder link, and history; exit back, to WF-015, and to WF-021.
Cross-references: Source UC UC-012; Source EI EI-004; Owner function F-019.
Touch-target row: every tappable shows its size class — best-day link 44pt, driver link 44pt, open-week control 48pt; all meet the 44pt floor in the 44 to 48 quick-ref range.
Thumb-zone placement: evidence links sit in the middle band in thumb reach; verdict sits high as read-only.
Meaning-group cap: 3 groups (verdict, best day, driver) per Cowan.
Reactions: report render [Haptic §3.1 Light]; week opens [Transition §4.2 Ease]; offline cached story [Banner §2.5]; failure recovery uses the retry control pattern [Recovery §5.2 Retry button].
