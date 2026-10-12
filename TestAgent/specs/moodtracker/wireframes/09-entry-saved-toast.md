# WF-009 Entry Saved Toast

**Screen**: `WF-009`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-009 | Entry Saved Toast | FS-009 | UC-001, UC-015 | EI-001 | F-062 | Consumption | IMMEDIATE: confirmation text; CONTEXTUAL: streak delta readout |

## §A. Domain + Sources

- **Domain scope**: G1 transient save confirmation. Auto-clearing toast over Today reporting the saved entry plus the recomputed streak delta, with no navigation and no user action required.
- **Source UC**: UC-001 (save outcome) plus UC-015 (streak counters), PRD Product Truth G1. **Source EI**: EI-001 (headline numeral logic extends to the delta: certainty of save first, streak bonus beneath). **Owner function**: F-062 confirm saved entry toast.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard celebrates with a single sheet-grade toast: saved-certainty first, streak reward second, never a takeover.
- **Wireframe structural interpretation**: Bottom-anchored toast above the tab bar carrying two lines (Saved plus entry time; streak delta beneath when counters resolve). No buttons, no dismissal gesture needed, no layout shift underneath.
- **EI-001 Scan Trace**: 1. Focal (Saved confirmation) → 2. Supporting (streak delta) → 3. Decision (none) → 4. Primary action (none, auto-clear) → 5. Peripheral (refreshed Today underneath).
- **Wireframe compositional mapping**: Toast element realizes steps 1 and 2; steps 3 and 4 are intentionally absent (transient by design); the Today board underneath realizes step 5.
- **Screen Value Contract**: Primary value is save certainty plus streak reward. Minimum evidence is the Saved line with entry time. Supporting information is the delta line. Deferred information is everything on the refreshed board. Dominant information carrier is a toast object (two-line confirmation).
- **Entry**: Save completion on WF-006 surfacing over WF-005. **Exit**: Auto-clear returning focus to WF-005 with refreshed state; no user-navigated destination.
- **Archetype**: Consumption. **Density**: Light. **Importance**: Commodity.

## §B. Divergent Composition Concepts

Commodity screen with native-convention justification for a single concept: transient confirmations follow one platform grammar (bottom toast, auto-clear, optional reward line), and alternatives (blocking dialog, streak-first takeover) contradict the transient goal and the PRD non-interruption budget directly.

- **Concept A — Bottom two-line toast (selected)**: Bottom-anchored toast above tab bar and home indicator; line one reports Saved plus entry time; line two reports the streak delta when available, hidden otherwise without layout shift. Interaction model is none (non-interactive, auto-clears). Hierarchy is certainty-first, reward-second. Disclosure is immediate for line one, contextual for line two. Navigation is none (floats over Today). Mental model is receipt-centric (proof of save, bonus inside).

## §C. Low-Fi Structural Evidence

- **FS-009 / Concept-A / lowfi**: Checked. Distinctness holds (only transient non-interactive element). Neutrality holds. EI fidelity holds (save certainty outranks streak, matching the chosen anchor). UC fidelity holds (confirmation on every save; delta when counters resolve, hidden gracefully otherwise).
- **Candidate selection input**: Concept A proceeds as the sole candidate. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype skipped with justification: the element is non-interactive with two text lines, one timer, and one conditional line, with no input, no navigation, no gestures, and no placement decisions to prove. Native toast convention covers the structure.

- **Function Visibility Matrix**: Confirmation text is IMMEDIATE (answers did-it-save in the one glance the auto-clear window allows; frequency is per save, importance is trust-defining). Streak delta is CONTEXTUAL (reward beside the confirmation it celebrates; hidden without penalty when unavailable).
- **State Sequence**: P0 save completes → P1 toast visible (line one at once, line two when counters resolve) → P2 auto-clear (focus returns to WF-005 refreshed). Degraded branch: P0 → P1d line one only (delta unavailable, no message, no recovery needed) → P2.
- **Task Path**: Zero taps by design. No gestures, so no single-pointer equivalent is required. No dead ends: the timer always fires; underneath content is never blocked.
- **Function Placement + Disclosure Model**: Toast floats bottom-anchored above the tab bar; never covers the center check-in control; delta discloses beneath line one without shifting line one.
- **Risks**: Discoverability is not applicable (no action offered). Density risk is nil (two lines). Accessibility risk is announcement timing, mitigated per §G. Platform fit is native. Implementation complexity is low.
- **Cross-links**: Surfaces over WF-005 after the WF-006 save handoff. No other screen links are required here.

## §E. Prototype Comparison

- **Concept A critique**: Strengths are zero-interruption certainty and graceful delta absence (no flicker, no placeholder). Weakness is streak subtlety on milestone days, accepted because certainty is the universal need and milestones surface on the board underneath.
- **Remove 30% Stress Test**: Attempted removal of the streak delta line and the entry-time fragment. Result: the delta stays (retention reward needs its moment) and the time fragment stays (same-day multi-entry users need disambiguation). What improves is minimalism; what regresses is reward and clarity, so both stay — the toast remains two lines maximum.
- **Power User Stress Test**: High-frequency loggers see the toast per save without tapping anything away; nothing accumulates, nothing queues, nothing requires dismissal. Passes trivially.
- **Recommendation**: Approve Concept A as drawn.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus Function Visibility Matrix and state sequence (§D) plus stress tests (§E).
- **Decision**: Approve Concept A, allocate WF-009.
- **Research law citations**: Hick-Hyman law (zero options means zero decision time, which is why the toast carries no buttons); Doherty Threshold (instant render on save preserves the sub-400ms perception of success); Cowan 2001 (two lines stay within one chunk, readable in a single glance); Gestalt proximity (two stacked lines read as one receipt); WCAG announcement discipline (status changes announced once, per the §G notes); Apple HIG (toast clears the 44pt tab targets and home indicator by position).
- **No silent override**: Certainty-first transient composition extends EI-001 exactly.

## §G. Approved Wireframes

Screen value sentence: The saved toast proves the entry landed and names the streak reward without interrupting anything.
Primary meaning and action: Meaning is save certainty plus streak bonus; action is none (auto-clear).
Minimum evidence visible now: Saved line with entry time plus delta line when counters resolve.
Supporting and deferred information: Supporting is the delta line; deferred is the refreshed Today board underneath.
Dominant information carrier: Toast object (two-line receipt).
Grouping map and relationship type: Two lines group by proximity into one receipt; the toast separates by elevation and distance from the board so it never reads as content; the board underneath groups unchanged.
Container inventory with justification: One toast surface justified as the interaction boundary (transient over content, auto-clearing); no cards beneath are added or altered; nesting is absent by design per _common-components.md §8.1.
Open-space role: Open space around the toast isolates the receipt from tab targets so the confirmation never invites a tap, and preserves the center check-in clearance.
Overload / long-content strategy: Two fixed lines cannot overload; long entry times wrap to the second fragment without growing the toast; Dynamic Type growth to 200% keeps the toast above the tab bar.
Empty-state value and next action: No collection exists; the analog is First Visit (first-save toast with streak-start delta) versus Returning (standard delta); both auto-clear identically.
Visual Hierarchy #1 → #4 (eye-priority order): #1 Saved line with entry time; #2 streak delta line; #3 refreshed hero numeral underneath; #4 remainder of the Today board.
Content Zones Map (A/B/C/D): Consumption archetype — Zone A hero media equivalent (toast surface, full attention briefly); Zone B key info (Saved line); Zone C detailed content (delta line); Zone D not required (no navigation).
ASCII layout with component references:
```
+--------------------------------------+
|   (Today board underneath, live)     |
|                                      |
|  [Component:savedToast §8.1]         |
|   Saved 8:42 PM  [Component:ok §8.4] |
|   streak 12, +1 [Component:delta §8.6|
|  [Component:tabBar §2] untouched     |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: savedToast per §8.1 Toast; ok mark per §8.4 Inline Success; delta readout per §8.6 Badge (numeric variant); tabBar per §2 Tab Bar (untouched underneath).
Layout variants (≥1 for Medium/Dense): Light density ships one layout; narrow-width variant wraps the time fragment beneath Saved; landscape variant keeps the toast bottom-centered inside the bottom inset.
State matrix (7 states): First Visit shows the first-save toast with streak-start delta; Returning shows the standard toast; Loading is not applicable (renders at once) and shows content; Error is not applicable (save errors surface before this element) and shows content; Empty is not applicable and shows content; Success is the visible toast with both lines and success haptic; Disabled is not applicable (non-interactive) and shows content with the delta hidden when unavailable.
Touch target notes: Non-interactive by design, so the touch-target ladder imposes zero tappables; the toast position clears all 44pt tab targets plus the home indicator per _app-wide-patterns.md §1.8, and carries no 24px-minimum obligation because nothing is tappable.
Thumb-zone placement: No CTA exists; bottom anchoring above the tab bar keeps the thumb zone fully usable during visibility; nothing requires a reachability fallback.
Meaning-group cap: One group (the receipt), far within the Cowan limit.
Link/CTA discipline: The single app-wide link color appears nowhere here (no interactive element); the success mark uses the semantic success treatment, never the link color.
Entry / Exit points: Entry is WF-006 save completion over WF-005; exit is auto-clear to WF-005 refreshed with no user action.
Cross-references: Source UC UC-001 plus UC-015; Source EI EI-001; Owner function F-062.
a11y notes: VoiceOver announces the receipt once via announcement notification ("Saved, streak 12") per _app-wide-patterns.md §1.1 without moving focus; position clearance per §1.8; contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with no tab overlap; Reduce Motion uses a fade for appear and clear per §1.4.
Reactions: Appearance pairs [Toast §2.1] with [Haptic §3.4 Success] and [Transition §4.3 Fade]; delta arrival updates inline with [Transition §4.6 Cross-dissolve]; no failure reaction exists here by design.
