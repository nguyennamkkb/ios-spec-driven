# Wireframe — WF-028 Habit Create

**Screen**: `WF-028`
**Owner FS**: `FS-028` Habit Create | **Source UC**: UC-013 | **Source EI**: EI-005 | **Owner F**: F-025 | **Archetype**: Action | **Importance**: Supporting | **Density**: Light | **Group**: g4

## §A. Domain + Sources

Domain scope: G4 Habits and Streaks — focused creation task that mints one trackable habit with a weekly target and an optional daily nudge.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-028 | Habit Create | FS-028 | UC-013 | EI-005 | F-025 | Action | IMMEDIATE: save control; CONTEXTUAL: identity section; SECONDARY: goal section; RARE: discard control |

**Selected direction First Glance (from Design_Direction)**: streak and progress persist as ambient proof and never alarm.
**Wireframe structural interpretation**: the save commitment dominates the lower-middle thumb band as a calm promise of future proof; identity and goal sections stack above as quiet inputs; nothing celebrates before the habit exists.

**EI-005 Scan Trace**: 1. Focal (save commitment) → 2. Supporting (identity inputs) → 3. Decision (weekly target) → 4. Primary action (save tap) → 5. Peripheral (discard).
**Wireframe compositional mapping**: Zone B carries the input area plus the primary CTA; Zone A carries the context summary line; Zone D carries navigation chrome only.

**Screen Value Contract**: primary value is a committable new habit in one pass; minimum evidence is the name plus icon plus target preview; supporting information is the reminder time row; deferred information is history and stats (live on WF-027 and WF-034). Dominant carrier is the editor flow ending in the save control.

Entry: from WF-025 Habit List via add control; from the Habits empty state via create-first-habit control. Exit: save navigates to WF-025 with the new row present; cancel returns with nothing created.

## §B. Divergent Composition Concepts

Concept A — Commitment-last form (composition: vertical stack; interaction: tap plus stepper; hierarchy: inputs first, save anchored last in thumb reach; disclosure: goal section contextual after identity; navigation: modal pushed from WF-025; mental model: guided commitment). Icon picker uses a wrapping option row; reminder time is a single row.

Concept B — Card-stepped creator (composition: three staged groups with progressive reveal; interaction: tap with inline validation; hierarchy: one question per stage (identity → goal → confirm); disclosure: progressive — goal appears after a valid name; navigation: same modal origin; mental model: outcome-centric wizard). Differs from A on disclosure (progressive vs full-form), pacing (staged vs simultaneous), and hierarchy (step focal vs whole-form focal).

## §C. Low-Fi Structural Evidence

Concept A check: distinct from B on disclosure and pacing; neutral; EI-005 fidelity holds (calm commitment, no celebration art); UC-013 fidelity holds (name, icon, target, reminder, save in one pass). Pass.

Concept B check: structurally distinct (staged vs stacked); neutral; EI-005 fidelity holds; UC-013 fidelity weakens (staged reveal adds taps to a sub-10s-adjacent task and hides the reminder row from first glance). Pass with cost note.

Candidate selection input: prototype Concept A; Concept B loses because progressive staging taxes a short creation task without adding decision value.

## §D. Functional Prototype Sprint

Prototype: FS-028 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here inline validation plus stepper plus instant icon selection plus keyboard interplay make the commit path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Create habit (F-025) save | IMMEDIATE | medium | high | confirm zone | single commit point of the focus task |
| Identity inputs (name, icon) | CONTEXTUAL | medium | high | top section | define the grid row once saving matters |
| Goal inputs (target, reminder) | SECONDARY | medium | medium | middle section | refine commitment after identity settles |
| Discard draft | RARE | low | low | navigation chrome | infrequent change-of-mind path |

State Sequence: P0 entry blank with defaults (first icon, empty name) → P1 name typed with entered data redisplayed across steps → P2 icon picked with [Haptic §3.0 Selection] → P3 target stepped → P4 save enabled (name non-blank, target in range) → P5 save tap with [Progress Inline §2.7] → P6 navigation to WF-025 with new row plus [Toast §2.1] and [Haptic §3.4 Success]. Save failure keeps values intact with [Inline Error §2.3] and [Recovery §5.2 Retry button].

Task Path: 3 inputs (name, icon, target) → 1 save tap → done. Reminder row optional. Discard path: cancel or system back abandons silently when untouched. No gesture-only step; stepper uses tap buttons (single-pointer native).

Function Placement + Disclosure Model: save stays visible and anchored above the keyboard; identity stays contextual; goal stays secondary; discard stays rare in chrome; no separate screen needed.

Risks: keyboard covering save (mitigated by floating confirm above keyboard); blank-name save attempts (mitigated by disabled state plus inline error); icon grid density (mitigated by wrapping 44pt options).

## §E. Prototype Comparison

Concept A critique: strengths are full-context commitment with save always visible; weakness is a longer first screen, acceptable for a Light form. Concept B critique: strengths are focused steps; weaknesses are hidden reminder row and extra taps before commitment.

Remove 30% stress test: removed the reminder-time row from first glance into a collapsed row and dropped the discard text button to chrome-only; name plus icon plus target plus save remain. Result: creation task intact; reminder setup deferred one tap for the minority that wants it.

Power User stress test: repeat creation (second habit) reuses defaults (first icon, prior target) so only the name changes; save stays in the same thumb position; no sheet or mode switch per habit. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Taps to save | 2–4 | 4–6 |
| Reminder visibility | immediate row | hidden until stage 3 |
| Validation clarity | inline, always visible | per-stage, delayed |

Recommendation: Concept A wins; allocated as WF-028.

Seven-state coverage: First Visit shows blank inputs with defaults; Returning preserves no draft (creation is single-pass, stated plainly); Error keeps values with inline error and Retry; Loading has no skeleton (local constants render instantly, stated); Empty never applies structurally (blank inputs are normal content); Success navigates with toast; Disabled covers save-until-valid.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-028. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Fitts's law (save at 52pt in lower-middle thumb reach); Hick's law (one commit CTA, discard demoted to rare); Cowan cap (3 input groups); Doherty Threshold (save reserves inline progress state); WCAG contrast and touch floors; Apple HIG 44pt inputs. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-028 commits a new habit through name, icon, weekly target, and optional reminder in one focused pass.
Primary meaning and action: the pending commitment is the meaning; the save control is the action.
Minimum evidence visible now: name input, icon options, target stepper, save control.
Supporting and deferred information: supporting is the reminder time row; deferred is habit history and streak proof on WF-027 and WF-034.
Dominant information carrier: editor flow with a terminal commit control.
Grouping map and relationship type: identity section groups name with icon by common region (both define the row); goal section groups target with reminder by similarity (both define the commitment); save stands alone by separation as the commit point.
Container inventory with justification: one container for identity inputs (semantic boundary of row definition) plus one for goal inputs (semantic boundary of the measurable commitment); save is unboxed and anchored, justified because commitment must not read as another input group.
Open-space role: space between goal section and save isolates confirmation from configuration; space above the keyboard keeps the commit reachable.
Overload / long-content strategy: Light density needs no scroll at default text size; Dynamic Type growth scrolls the form with save pinned above the keyboard.
Empty-state value and next action: blank inputs are normal starting content; the next action is typing a name, with save disabled until valid.
Visual Hierarchy #1 → #4 (eye-priority order): #1 save control; #2 name input; #3 icon options; #4 target stepper plus reminder row.
Content Zones Map (A/B/C/D): Action archetype — Zone A Context/Summary (one-line purpose line); Zone B Input Area plus Primary CTA (identity, goal, save); Zone D Navigation (cancel chrome); Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1] with cancel; purpose line; name input [Component:textField §5.1]; icon option row [Component:tag §10.3]; target stepper [Component:stepper §9.4]; reminder row [Component:listRow §7.1]; save control [Component:btnPrimary §3.1]; inline error line [Component:inlineError §8.3]; inline progress on save [Component:progressInline §8.7].
Component list citing _common-components.md §X.Y: navBar §1, textField §5.1, tag §10.3, stepper §9.4, listRow §7.1, btnPrimary §3.1, inlineError §8.3, progressInline §8.7.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where icon options wrap to two rows and the form scrolls with save pinned; compact 375pt keeps all rows full-width without clipping.
State matrix (7 states): First Visit — blank with defaults; Returning — single-pass, no draft kept (stated); Error — values intact with inline error and Retry; Loading — none, instant local render (stated); Empty — not structural, blank is normal content; Success — navigation plus toast; Disabled — save disabled until name valid.
Touch-target row: icon options 44pt minimum; stepper buttons 44pt each; reminder row 44pt; save 52pt minimum; inputs 44pt height; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: save sits in the lower-middle thumb band and floats above the keyboard; cancel lives in top chrome with no reachability duty.
Meaning-group cap: 3 groups (identity, goal, confirm) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on the save control and retry action with identical commit behavior, never decorative.
a11y notes: labels plus hints on all inputs with errors announced per _app-wide-patterns.md §1.1; Dynamic Type to 200% with pinned save per §1.2; text contrast 4.5:1 and large-action contrast 3:1 per §1.3; inputs and controls at 44pt minimum per §1.8 with 8pt spacing.
Entry / Exit points: entry from WF-025 and the Habits empty state; exit to WF-025 on save or cancel.
Cross-references: Source UC UC-013; Source EI EI-005; Owner F F-025.
