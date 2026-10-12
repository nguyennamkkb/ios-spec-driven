# WF-001 Splash Launch Gate

**Screen**: `WF-001`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-001 | Splash | FS-001 | UC-025 | EI-007 | F-044 | Action | IMMEDIATE: gate status indicator; SECONDARY: brand mark; RARE: legal footer line |

## §A. Domain + Sources

- **Domain scope**: G8 privacy lock health launch gate. Single-purpose entry-point screen that resolves exactly one onward route before any navigation chrome exists.
- **Source UC**: UC-025 (Face ID lock gate, PRD Product Truth G8). **Source EI**: EI-007 (launch gate resolves to exactly one onward route, status first, never a menu). **Owner function**: F-044 pass launch gate.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard resolves launch as a status-first gate, not a brand hero.
- **Wireframe structural interpretation**: One centered column. Brand mark small and quiet at top-center; gate status indicator is the single focal element at mid-screen; legal footer pinned at the bottom. No navigation, no tab bar, no decision control on the happy path.
- **EI-007 Scan Trace**: 1. Focal (gate status) → 2. Supporting (brand mark) → 3. Decision (none, auto-advance) → 4. Primary action (relaunch retry, only on failure) → 5. Peripheral (legal footer).
- **Wireframe compositional mapping**: Mid-screen zone realizes scan step 1; top-center zone realizes step 2; bottom zone realizes steps 4 and 5; step 3 is intentionally absent because the gate auto-advances.
- **Screen Value Contract**: Primary value is trusted instant entry. Minimum evidence is the live gate status indicator. Supporting information is the brand mark and version line. Deferred information is everything behind the gate (tabs, content). Dominant information carrier is a status object (badge plus progress indicator).
- **Entry**: Cold process start (app icon tap, relaunch after termination). **Exit**: First run to WF-002; returning run with lock off to WF-005; returning run with lock on through device authentication to WF-005.
- **Archetype**: Action. **Density**: Light. **Importance**: Commodity.

## §B. Divergent Composition Concepts

Commodity screen with native-convention justification for a single concept: every platform launch gate follows the same centered-status grammar, and the PRD launch budget forbids dwell, so structural alternatives (menu-first, brand-hero-first) contradict EI-007 directly.

- **Concept A — Centered status column (selected)**: Vertical stack. Brand mark top-center (small), gate status indicator mid-screen (focal), legal footer bottom-pinned. Interaction model is tap-free on the happy path; the only control (relaunch retry) appears contextually on failure. Hierarchy is single-focal. Disclosure is immediate for status, deferred for everything else. Navigation is none (process root). Mental model is gate-centric: the screen answers "am I in yet" and nothing else.

## §C. Low-Fi Structural Evidence

- **FS-001 / Concept-A / lowfi**: Checked. Distinctness holds against sibling screens (no other screen is control-free and chrome-free). Neutrality holds (no styling decisions, structure only). EI fidelity holds (status wins first glance, exactly one onward route). UC fidelity holds (gate reads store plus lock flag, routes without user action).
- **Candidate selection input**: Concept A proceeds as the sole candidate. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype skipped with justification: interaction is trivial (zero controls on the happy path, one retry control on failure), state-light (loading, content, error only), with no progressive disclosure, no gestures, and no contextual placement decisions to prove. Native launch-gate convention covers the structure.

- **Function Visibility Matrix**: F-044 gate check is IMMEDIATE (the screen exists for it; frequency is every launch, importance is blocking). Brand mark is SECONDARY (confirms app identity, carries no decision). Legal footer is RARE (compliance reference, almost never read). Retry control is CONTEXTUAL (exists only in the failure state).
- **State Sequence**: P0 launch (loading: brand mark plus progress indicator) → P1 resolved (content: status badge, routing imminent) → P2 arrived (handoff to WF-002 for first run or WF-005 for returning run). Failure branch: P0 → P1f error (message plus retry) → P0 retry → P1 resolved.
- **Task Path**: Zero taps on the happy path. Failure path is 1 tap (retry). No gestures anywhere, so no single-pointer equivalent is required. No dead ends: retry loops to P0, persistent failure directs to reinstall outside the app.
- **Function Placement + Disclosure Model**: Everything visible at once; nothing to defer on a three-element screen. Retry is the only contextual element.
- **Risks**: Discoverability is not applicable (no choice exists). Density risk is nil (three elements). Accessibility risk is VoiceOver announcement of status changes, mitigated per the §G notes. Platform fit is native. Implementation complexity is low.
- **Cross-links**: Failure recovery handoff targets WF-002 (first run) and WF-005 (returning run). No other screen links are required here.

## §E. Prototype Comparison

- **Concept A critique**: Strengths are instant legibility (one focal element), zero-tap happy path inside the launch budget, and failure containment (retry without navigation). Weakness is brand quietness, which is deliberate: branding at every launch adds dwell with no decision value.
- **Remove 30% Stress Test**: Attempted removal of the brand mark and the legal footer. Result: the brand mark stays (orientation after authentication handoff needs it) while the legal footer is a keep (compliance reference costs one line). What improves with removal is vertical calm; what regresses is first-run trust, so the final design keeps all three elements — removal is recorded, not applied.
- **Power User Stress Test**: No repeated action exists on this screen (launch happens once per process). Nothing is buried; the test passes trivially with zero disclosure depth.
- **Recommendation**: Approve Concept A as drawn.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus Function Visibility Matrix and state sequence (§D) plus stress tests (§E).
- **Decision**: Approve Concept A, allocate WF-001.
- **Research law citations**: Hick-Hyman law (zero options means zero decision time, which is why the happy path carries no controls); Doherty Threshold (interaction under 400ms unlocks the productivity jump — the gate reserves the loading state for it); WCAG SC 2.5.8 (no tappables on the happy path, so the target ladder is satisfied by absence); Apple HIG (hit region discipline for the failure-only retry control).
- **No silent override**: The composition realizes EI-007 exactly (status first, never a menu).

## §G. Approved Wireframes

Screen value sentence: The splash gate proves entry is resolving and routes the user onward with zero decisions.
Primary meaning and action: Meaning is launch status; action is none on the happy path (auto-advance), retry on failure.
Minimum evidence visible now: Brand mark plus live gate status indicator plus legal footer line.
Supporting and deferred information: Supporting is the resolved lock badge; deferred is all tab content behind the gate.
Dominant information carrier: Status object (badge plus progress indicator).
Grouping map and relationship type: Single centered column; brand mark groups with status by proximity (common region); footer stands apart as peripheral chrome by separation.
Container inventory with justification: Zero cards; the screen uses plain zones only, because no semantic or interaction boundary exists between three stacked elements, and a card here would be decorative wrapping.
Open-space role: Open space isolates the status indicator as the single focal point and keeps the launch calm inside a sub-second budget.
Overload / long-content strategy: No overload possible (three fixed elements); long content cannot occur; Dynamic Type growth wraps the footer line and truncates nothing.
Empty-state value and next action: Not applicable as a collection screen; the analog is First Visit, which shows the same three elements with a first-run status line and auto-advances without action.
Visual Hierarchy #1 → #4 (eye-priority order): #1 gate status indicator; #2 brand mark; #3 resolved lock badge; #4 legal footer line.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (brand mark); Zone B input area plus primary CTA (status indicator; retry control appears here only on failure); Zone C not required; Zone D navigation (none, process root).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:brandMark §10.2]         |
|         centered, small              |
|                                      |
|  [Component:statusBadge §8.6]        |
|  [Component:spinner §12.1]           |
|      Gate resolving...               |
|                                      |
|  [Component:retryButton §3.1]        |
|   (failure state only)               |
|  [Component:legalFootnote §8.5]      |
+--------------------------------------+
```
Component list citing _common-components.md §8.6, §12.1, §3.1, §8.5, §10.2: statusBadge per §8.6 Badge; spinner per §12.1 Activity Indicator; retryButton per §3.1 Primary Button (failure state only); legalFootnote per §8.5 Banner anatomy (static variant); brandMark per §10.2 Image.
Layout variants (≥1 for Medium/Dense): Light density ships one layout; narrow-width variant (320pt) keeps the same column with reduced vertical gaps; landscape variant keeps the mark centered and the footer inside the trailing inset.
State matrix (7 states): First Visit shows the three elements with a first-run status line and auto-advances; Returning shows the same with lock-state badge; Loading shows brand mark plus progress indicator; Error shows the message plus retry control; Empty has no collection meaning here so it renders as content; Success shows the resolved badge at routing instant; Disabled has no gated control here so it renders as content with the retry hidden.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); the happy path has zero tappables by design; the failure-only retry control carries a 48pt-high hit region per _app-wide-patterns.md §1.8 with 8pt separation from the footer.
Thumb-zone placement: No primary CTA exists; the failure-only retry sits in the lower-middle thumb reach with a reachability-safe position above the home indicator.
Meaning-group cap: Three groups maximum (brand, status, footer), within the Cowan 4-chunk limit; no progressive disclosure needed.
Link/CTA discipline: The single app-wide link color appears only on the retry control; never on the brand mark, status text, or footer.
Entry / Exit points: Entry is cold process start; exit is WF-002 (first run) or WF-005 (returning run, after device authentication when lock is on).
Cross-references: Source UC UC-025; Source EI EI-007; Owner function F-044.
a11y notes: VoiceOver announces gate status changes via announcement notification per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 for small text and 3:1 for large text per §1.3; Dynamic Type to 200% per §1.2 with no truncation; Reduce Motion replaces any pulse with a fade per §1.4.
Reactions: Status resolution pairs [Progress Inline §2.7] with [Haptic §3.1 Light]; failure pairs [Inline Error §2.3] with [Recovery §5.2 Retry button] and [Haptic §3.6 Error].
