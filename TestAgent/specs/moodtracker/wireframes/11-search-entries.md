# WF-011 Search Entries

**Screen**: `WF-011`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-011 | Search Entries | FS-011 | UC-022 | EI-006 | F-040 | Discovery | IMMEDIATE: query input; CONTEXTUAL: results plus scope chips; SECONDARY: recent queries; RARE: scope-widening control |

## §A. Domain + Sources

- **Domain scope**: G7 history search companion. Live query over journal text, tags, mood, and energy with mood and tag scope, recent queries for repeat hunts, and zero-result guidance that widens scope instead of dead-ending.
- **Source UC**: UC-022 (timeline and search, PRD Product Truth G7). **Source EI**: EI-006 (empty states show the next action: zero results carry widen plus clear controls). **Owner function**: F-040 search entries.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard starts the hunt at the input: without a query, results would duplicate the timeline exactly.
- **Wireframe structural interpretation**: Focused query input with scope chips headlines; results with snippets follow newest-first; recent queries plus clear plus zero-result guidance close the surface. Keyboard raised on arrival.
- **EI-006 Scan Trace**: 1. Focal (query input) → 2. Supporting (scope chips) → 3. Decision (which entries match) → 4. Primary action (result drill) → 5. Peripheral (recents, widen control).
- **Wireframe compositional mapping**: Query zone realizes steps 1 and 2; results realize steps 3 and 4; assist zone realizes step 5.
- **Screen Value Contract**: Primary value is matching entries in one glance. Minimum evidence is the focused input plus scope chips plus recents. Supporting information is snippets and scope badges. Deferred information is detail (WF-012). Dominant information carrier is a results list with snippets.
- **Entry**: WF-010 search control, optionally carrying the active mood scope. **Exit**: Result row to WF-012 with the query kept; close to WF-010 with timeline state restored.
- **Archetype**: Discovery. **Density**: Light. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Input-led hunt (selected)**: Query input dominates the top with scope chips directly beneath; results fill the remainder; recents show only while the query is empty. Interaction model is type-plus-tap with live results. Hierarchy is question-first. Disclosure is immediate for input, contextual for results, secondary for recents. Navigation is companion modal with query-preserving return. Mental model is hunt-centric (ask, then pick).
- **Concept B — Results-led shelf**: Latest entries dominate with the query as a slim bar; scope chips compress into a filter icon opening a sheet. Interaction model is browse-first with query refinement. Hierarchy is shelf-first. Disclosure is simultaneous for entries, progressive for scope. Navigation matches Concept A. Mental model is shelf-centric (browse, then narrow). Rejected direction: unqueried results duplicate WF-010 exactly, giving search no reason to exist; the product value is matching over journal text, which starts at the input.

## §C. Low-Fi Structural Evidence

- **FS-011 / Concept-A / lowfi**: Checked. Distinctness holds (only input-led live-results surface). Neutrality holds. EI fidelity holds (input wins, zero results carry widen plus clear). UC fidelity holds (120-char query, mood plus tag scope, newest-first snippets, recents, index fallback).
- **FS-011 / Concept-B / lowfi**: Checked. Distinctness holds (shelf-dominant search exists nowhere else). Neutrality holds. EI fidelity is weak (shelf outranks the question). UC fidelity holds mechanically but the value proposition duplicates the timeline.
- **Candidate selection input**: Concept A wins on EI fidelity and product value; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (live query with debounce, dual scope, recents-versus-results switching, zero-result guidance, index-unavailable fallback). Static drawings cannot prove the query-state interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: F-040 query input is IMMEDIATE (without it results duplicate the timeline; frequency is per hunt, importance is value-defining). Results list is CONTEXTUAL (payoff of the query). Scope chips are CONTEXTUAL (narrowing tools secondary to the query). Recent queries are SECONDARY (head start for repeat hunts). Scope-widening control is RARE (zero-result state only).
- **Prototype-A State Sequence**: P0 arrival (focused input, keyboard raised, recents visible, scope carried when present) → P1 typing (live results newest-first with snippets) → P2 drill (result to WF-012, query kept) → P3 return (query plus results restored). Zero-result branch: P1 → P1z guidance with widen plus clear → P1. Failure branches: P1 → P1f retry with query preserved, or index-unavailable fallback redirecting to WF-010 with auto-retry on rebuild.
- **Prototype-A Task Path**: Hunt path is type plus 1 tap to drill; refine path is scope tap; recovery path is widen or clear (1 tap each). All steps are single-pointer taps and typing; no path-based or multipoint gesture exists, so no alternative path is owed. No dead ends: zero results widen inline; failures retry with text intact.
- **Function Placement + Disclosure Model**: Input plus scope always visible above the keyboard; results scroll beneath; recents show only while the query is empty; widen discloses only at zero results.
- **Risks**: Discoverability risk is low (focused input announces purpose). Density risk is low. Power-user cost is low (recents shortcut repeat hunts). Accessibility risk is live-result announcement pacing, mitigated per §G. Implementation complexity is medium (local index with debounce plus fallback).
- **Cross-links**: Results target WF-012; close returns to WF-010; fallback redirects to WF-010. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are question-first order (search earns its existence) and graceful zero-result recovery. Weakness is keyboardabra occupying half the screen on arrival, accepted because typing is the task.
- **Remove 30% Stress Test**: Attempted removal of recent queries and the tag scope row (mood scope only). Result: recents stay (repeat hunts are common in therapy prep) and tag scope stays (tags are the top narrowing axis after text). What improves is compactness; what regresses is repeat-hunt speed and precision, so nothing is removed — instead recents collapse after first typing.
- **Power User Stress Test**: Repeat hunters tap a recent in 1 tap; scope power users combine mood plus tag without retyping; drill-and-return preserves the query exactly. Nothing repeated is buried. Passes.
- **Recommendation**: Approve Prototype-A with collapsing recents.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-011.
- **Research law citations**: Hick-Hyman law (one query plus two scope axes bound the hunt better than a shelf of infinite entries); Fitts law (48pt input plus 44pt chips plus 64pt result rows keep hunt targets near the thumb); Cowan 2001 (input, scope, results read as three groups; recents collapse to protect the cap); Gestalt similarity (uniform result rows with snippets group as one answer set); WCAG SC 2.5.1 (tap-only hunt needs no gesture equivalent); Apple HIG (44pt floors, keyboard-avoidance offset, searchable pattern discipline).
- **No silent override**: Input-first hunt composition realizes EI-006 exactly.

## §G. Approved Wireframes

Screen value sentence: Search matches journal words, tags, moods, and energy live, and every miss offers a wider net instead of a wall.
Primary meaning and action: Meaning is which entries match; action is drill the match (or widen, or clear).
Minimum evidence visible now: Focused query input plus scope chips plus recents (empty query) or live results (typed query).
Supporting and deferred information: Supporting is snippets, badges, and guidance; deferred is detail (WF-012).
Dominant information carrier: Results list with matched-text snippets.
Grouping map and relationship type: Input plus scope group by proximity (one question unit); result rows group by similarity (one answer set); recents group by common region while the query is empty; widen plus clear group by proximity as the recovery pair.
Container inventory with justification: No cards; input justifies per _common-components.md §5.4, rows per §7.1, chips per §10.3; cards around result rows would be decorative nesting at list scale.
Open-space role: Open space separates the question (input plus scope) from the answer (results) so typing never visually collides with matching, and cushions 64pt rows against drill mistaps.
Overload / long-content strategy: Results page newest-first with snippet truncation to two lines; recents collapse after typing; Dynamic Type growth to 200% wraps snippets with drill targets intact.
Empty-state value and next action: Zero-result guidance naming the query with widen plus clear controls carries empty value; pre-query recents carry start value; neither state is ever blank.
Visual Hierarchy #1 → #4 (eye-priority order): #1 query input; #2 scope chips; #3 results list with snippets; #4 recents with widen control peripheral.
Content Zones Map (A/B/C/D): Discovery archetype — Zone A hero (query input); Zone B engagement (scope chips); Zone C discovery (results or recents); Zone D utility (close plus preserved-state return).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:searchField §5.4] query_ |
|  [Component:scopeChips §10.3] mood   |
|  [Component:tagScope §7.1] tag row   |
|  [Component:resultRow §7.1] + snip   |
|  [Component:resultRow §7.1] + snip   |
|  [Component:recentRow §7.1] recents  |
|  [Component:widenBar §8.3] 0-result  |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: searchField per §5.4 Search Bar; scopeChips per §10.3 Tag/Chip; tagScope and resultRow and recentRow per §7.1 List Row; widenBar per §8.3 Inline Error anatomy (guidance variant).
Layout variants (≥1 for Medium/Dense): Light density ships one layout; keyboard-up variant keeps input plus one scope row visible above the keyboard with results scrolling; landscape variant keeps input full-width with two-column results.
State matrix (7 states): First Visit shows focused input with recents; Returning restores the prior query plus scope plus results; Loading shows the inline searching indicator; Error shows retry with query preserved or the index fallback redirect; Empty shows zero-result guidance with widen plus clear; Success shows newest-first results with snippets; Disabled is not applicable for local search and renders as content (no permission gates this screen).
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); input is 48pt; chips pad to 44pt; rows are 64pt and 48pt; widen and clear pad to 44pt per _app-wide-patterns.md §1.8.
Thumb-zone placement: Input sits upper-mid with keyboard-avoidance offset; scope chips ride directly beneath within thumb range; results fill the scroll band; no top action needs a fallback.
Meaning-group cap: Three open groups maximum (input-plus-scope, results, assist) within the Cowan limit; recents collapse once results arrive.
Link/CTA discipline: The single app-wide link color appears only on scope affordances, widen, clear, and drill accessories; never on snippets or headers.
Entry / Exit points: Entry is WF-010 search control with optional mood scope; exits are WF-012 (drill, query kept) and WF-010 (close or fallback, state restored).
Cross-references: Source UC UC-022; Source EI EI-006; Owner function F-040.
a11y notes: VoiceOver announces result counts on update ("6 matches") without moving focus and reads rows with snippet context per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with intact drill targets; Reduce Motion uses fades for result updates per §1.4.
Reactions: Typing pairs [Progress Inline §2.7] on large histories with [Transition §4.6 Cross-dissolve]; drill pairs [Haptic §3.1 Light] with [Transition §4.4 Slide]; zero results pair [Inline Error §2.3] guidance anatomy with [Recovery §5.2 Retry button] semantics via widen and clear; index fallback pairs [Banner §2.5] with [Recovery §5.3 Fallback screen].
