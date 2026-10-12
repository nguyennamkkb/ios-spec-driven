# Wireframe — WF-031 Sleep Stress Log

**Screen**: `WF-031`
**Owner FS**: `FS-031` Sleep Stress Log | **Source UC**: UC-005 | **Source EI**: EI-008 | **Owner F**: F-061 | **Archetype**: Action | **Importance**: Supporting | **Density**: Light | **Group**: g2

## §A. Domain + Sources

Domain scope: G2 Context Enrichment — dedicated backfill editor for sleep duration and stress level on a chosen past date.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-031 | Sleep Stress Log | FS-031 | UC-005 | EI-008 | F-061 | Action | IMMEDIATE: save control; CONTEXTUAL: sleep section, stress section; RARE: discard control |

**Selected direction First Glance (from Design_Direction)**: object reading is headline-first — the current log state dominates, entry controls sit below.
**Wireframe structural interpretation**: the date plus current-values headline leads; sleep stepper and stress selector stack beneath as equal halves; the save commit anchors the thumb band; discard stays rare chrome.

**EI-008 Scan Trace**: 1. Focal (date plus current-state headline) → 2. Supporting (sleep and stress inputs) → 3. Decision (duration and level) → 4. Primary action (save tap) → 5. Peripheral (discard).
**Wireframe compositional mapping**: Zone A carries the context summary (date plus existing values); Zone B carries the input area plus the primary CTA; Zone D carries navigation only.

**Screen Value Contract**: primary value is a committed sleep-stress backfill for one date; minimum evidence is the stepper, the five-level selector, and save; supporting information is the date row; deferred information is correlation insight on WF-021. Dominant carrier is the two-half editor flow.

Entry: from the More tab via sleep-and-stress row; from WF-012 Entry Detail via backfill-context control with date param. Exit: save returns to origin with values reflected; cancel returns unchanged.

## §B. Divergent Composition Concepts

Concept A — Headline-state editor (composition: headline date-plus-values line, then sleep half, then stress half, then anchored save; interaction: stepper taps plus five-option selector; hierarchy: state first, inputs second, commit last; disclosure: all inputs visible, discard rare; navigation: modal from More or WF-012; mental model: object-centric log record). Prefill shows existing values when the date already holds them.

Concept B — Stepped halves wizard (composition: sleep step then stress step with a progress marker; interaction: same controls but staged; hierarchy: one half focal at a time; disclosure: progressive — stress appears after sleep is set; navigation: same origin; mental model: guided task). Differs from A on disclosure (progressive vs simultaneous), pacing (staged vs one screen), and comparison cost (halves never visible together).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on simultaneity; neutral; EI-008 fidelity holds (headline state first, controls below); UC-005 fidelity holds (both halves committable in one pass). Pass.

Concept B check: structurally distinct (staged halves); neutral; EI-008 fidelity holds per step but breaks the side-by-side comparison users need when repairing a week (sleep without stress context); UC-005 costs extra taps. Pass with cost note.

Candidate selection input: prototype Concept A; Concept B loses because splitting quantitative and qualitative halves hides their joint meaning, which UC-005 exists to capture together.

## §D. Functional Prototype Sprint

Prototype: FS-031 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here half-hour stepping with range clamping plus future-date gating plus prefill-merge make the commit path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Log sleep-stress backfill (F-061) save | IMMEDIATE | medium | high | confirm zone | single commit of the focus task |
| Sleep duration input | CONTEXTUAL | medium | high | quantitative half | the measurable half the save commits |
| Stress level input | CONTEXTUAL | medium | high | qualitative half | the felt half alongside sleep |
| Discard backfill | RARE | low | low | chrome | infrequent abandon path |

State Sequence: P0 entry with date defaulting to today → P1 content with prefill when values exist → P2 stepper taps adjust in half-hour steps with [Haptic §3.0 Selection], clamped at range ends → P3 stress option tapped → P4 save enabled (both set, date not future) → P5 save tap with [Progress Inline §2.7] → P6 return with values stored plus [Toast §2.1] and [Haptic §3.4 Success]. Invalid input shows [Inline Error §2.3] with save disabled; save failure keeps values with [Recovery §5.2 Retry button].

Task Path: set sleep → set stress → save (3 steps); date pick optional via date row; discard via chrome. Stepper uses tap buttons (single-pointer native); stress uses single taps. No dead ends; future dates disable save with guidance.

Function Placement + Disclosure Model: headline stays visible; both halves stay contextual and simultaneous; save stays anchored; discard stays rare; no separate screen needed.

Risks: range overflow on stepper (mitigated by clamping plus error line); future-date selection (mitigated by disabled save plus guidance); keyboard overlap (mitigated by floating confirm).

## §E. Prototype Comparison

Concept A critique: strengths are joint visibility of both halves with one commit; weakness is a taller form, fine at Light density. Concept B critique: strengths are per-half focus; weaknesses are hidden comparison and extra taps.

Remove 30% stress test: removed the quick-pick duration shortcuts and the discard text button (chrome back covers abandon); stepper plus selector plus date plus save remain. Result: backfill intact; shortcut convenience deferred without losing reachability.

Power User stress test: nightly backfill for several dates repeats date-pick plus values plus save with the date row retaining last position; no sheet or mode switch per date. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Halves visible together | yes | no |
| Taps to save | 3–4 | 5–6 |
| Prefill comparison | immediate | staged |

Recommendation: Concept A wins; allocated as WF-031.

Seven-state coverage: First Visit shows defaults with a one-line purpose; Returning shows last-used date position; Error keeps values with inline error and Retry; Loading has no skeleton (local defaults render instantly, stated); Empty never applies structurally (unset values are normal content); Success returns with toast; Disabled covers save-until-valid and future dates.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-031. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt similarity (five stress options share one treatment); Hick's law (one commit, discard rare); Cowan cap (3 groups: headline, halves, confirm); Fitts's law (stepper buttons 44pt, save 52pt in thumb band); WCAG touch and contrast floors; Apple HIG input minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-031 backfills sleep hours and stress level for one date in a single headline-led editor.
Primary meaning and action: the date's log state is the meaning; the save control is the action.
Minimum evidence visible now: date headline, sleep stepper with readout, five-level stress selector, save control.
Supporting and deferred information: supporting is the prefilled existing values; deferred is correlation insight on WF-021.
Dominant information carrier: two-half editor flow with terminal commit.
Grouping map and relationship type: headline groups date with current values by common region; sleep half groups stepper with readout by connectedness; stress options group by similarity as one scale; save stands alone by separation.
Container inventory with justification: one container per half (semantic boundary between quantitative and qualitative input) plus no container for the headline (framing text); save unboxed and anchored.
Open-space role: space between the halves marks the measure-versus-feel boundary; space above save isolates commitment.
Overload / long-content strategy: Light density fits without scroll at default size; large text wraps stress options to two rows and scrolls with save pinned.
Empty-state value and next action: unset values are normal starting content; the next action is setting sleep, with save disabled until both halves are valid.
Visual Hierarchy #1 → #4 (eye-priority order): #1 date plus current-state headline; #2 sleep stepper readout; #3 stress selector; #4 save control.
Content Zones Map (A/B/C/D): Action archetype — Zone A Context/Summary (date plus existing values); Zone B Input Area plus Primary CTA (halves plus save); Zone D Navigation (discard chrome); Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; headline line; date row [Component:listRow §7.1]; sleep stepper [Component:stepper §9.4]; stress options [Component:radio §9.3]; save [Component:btnPrimary §3.1]; inline error [Component:inlineError §8.3]; inline progress [Component:progressInline §8.7].
Component list citing _common-components.md §X.Y: navBar §1, listRow §7.1, stepper §9.4, radio §9.3, btnPrimary §3.1, inlineError §8.3, progressInline §8.7.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where stress options wrap and the form scrolls with save pinned above the keyboard.
State matrix (7 states): First Visit — defaults plus purpose line; Returning — last date position kept; Error — values intact with inline error and Retry; Loading — none, instant local render (stated); Empty — not structural (stated); Success — return plus toast; Disabled — save-until-valid, future-date gate.
Touch-target row: stepper buttons 44pt each; stress options 44pt minimum; date row 44pt; save 52pt; quick-pick rows 44pt where present; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: save in the lower-middle thumb band above the keyboard; stepper and selector centered for both grips; discard in top chrome only.
Meaning-group cap: 3 groups (headline, halves, confirm) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on save and retry with identical commit behavior, never decorative.
a11y notes: inputs carry labels plus hints with errors announced per _app-wide-patterns.md §1.1; Dynamic Type to 200% with pinned save per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all controls at 44pt minimum with 8pt spacing per §1.8.
Entry / Exit points: entry from the More tab and WF-012; exit to origin on save or discard.
Cross-references: Source UC UC-005; Source EI EI-008; Owner F F-061.
