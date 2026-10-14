# WF-020 Reminder Config — wireframe (mirrors `feature-screens/FS-020-reminder-config.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Engagement & Reminders · **Owner FS**: `FS-020` · **Source UC**: `UC-010` · **Source EI**: `EI-004` · **Owner F**: `F-043`, `F-044`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the time-and-days picker dominates; quiet-hours and permission lines support. Wireframe interpretation: sentence-first scheduling — the spoken schedule ("Daily at 21:30") is the contract on screen.
- **Scan Trace**: 1. Focal (picker + spoken sentence) → 2. Supporting (quiet window) → 3. Decision (save vs back) → 4. Primary action (save) → 5. Peripheral (permission footer).
- **Screen Value Contract**: primary value = a nudge that arrives exactly as composed; minimum evidence = the spoken schedule sentence; supporting = quiet window + permission state; deferred = notification content; carrier = picker.
- **Entry/Exit**: `WF-016` row / `WF-004` re-grant / `WF-026` manage in; host on save; OS settings on denied guidance.

## §B. Divergent Composition Concepts

- **Concept-A / sentence-first scheduler (chosen)**: stepper + days with the live spoken sentence, quiet-hours below, permission footer. Axes: composition contract-first; hierarchy intent-first; carrier spoken sentence; mental model appointment-card.
- **Concept-B / live-apply controls**: every change schedules immediately with no save step. Axes: composition instant-first; hierarchy control-first; disclosure none (no staging).

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on staging axis · neutral · EI fidelity (`EI-004` configuration after value, never threatening) · UC fidelity (`UC-010` time/days/quiet/DND + permission honesty).
- Concept-B checked; fidelity risk: mid-edit states fire stray nudges (live schedule diverges from the sentence composed — safety failure).
- Candidate selection input: Concept-A advances (winner; staged commit interaction); B archived (stray-fire risk).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, staged-commit interaction).
- Function Visibility Matrix: `F-043` schedule/save = `IMMEDIATE` (picker); `F-044` quiet hours = `CONTEXTUAL` (restraint after intent).
- State sequence: P0 stored sentence → P1 edit (sentence updates live, nothing fires) → P2 save (schedule live) or back (last-saved kept).
- Task path: set time/days → save (2–3 taps); set quiet window (2 taps). Stepper is tap-based (no drag-only control — WCAG SC 2.5.1 satisfied by construction). Dead ends: none (invalid states correct inline, saved schedule never disturbed).
- Function placement: picker always visible; quiet contextual; permission footer conditional.
- Risks: time-in-quiet-hours confusion (mitigated: inline correction naming the fix); denied-permission dead feeling (mitigated: honesty footer with OS path).
- Navigation targets: `WF-016` (allocated; OS settings external).

## §E. Prototype Comparison

- Concept-A: strengths = sentence-schedule identity, no stray fires; weakness = none structural.
- Remove 30%: removing the spoken sentence regresses the contract to scattered controls — kept (load-bearing); removing quiet-hours would drop the respect-half — kept.
- Power User: schedule edits stay 3 taps; no burial.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (one sentence, staged save) + Gestalt continuity (sentence mirrors stored schedule exactly) + WCAG SC 3.3.1 (validation errors identified with correction) + Fitts's law (stepper in thumb zone per reference grammar). No user override.

## §G. Approved Wireframes

- Screen value sentence: The nudge arrives exactly as composed — never otherwise.
- Primary meaning and action: Set when it comes and when it stays silent; save once.
- Minimum evidence visible now: spoken schedule sentence matching storage.
- Supporting and deferred information: quiet window + permission state support; notification content deferred to the nudge itself.
- Dominant information carrier: picker with live sentence.
- Grouping map and relationship type: contract stack — picker (intent) above quiet-hours (restraint) above permission (honesty); restraint-qualifies-intent relationship.
- Container inventory with justification: no cards (intent/restraint/honesty read as one contract; stepper uses position, not a container).
- Open-space role: sentence isolation guarantees contract-first reading.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps the sentence without clipping.
- Empty-state value and next action: N/A (defaults always render a complete sentence; off-state is a toggle state, not emptiness).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 picker + sentence → #2 quiet-hours → #3 save → #4 permission footer.
- Content Zones Map (A/B/C/D): A Context (current sentence) · B Input + CTA (picker/save) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | Daily at 21:30   |  [Component:Text Block]
  | time stepper     |  [Component:Stepper §9.4]
  | day chips        |  [Component:Tag/Chip §10.3]
  | quiet row        |  [Component:Switch §9.1]
  | [ Save         ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Stepper §9.4 · Tag/Chip §10.3 · Switch §9.1 · Primary Button §3.1 · Inline Error §8.3 (corrections).
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (sentence wraps, controls hold 44pt).
- 7 States: First Visit shows defaults with the spoken sentence; Returning shows stored sentence; Error corrects inline with saved schedule intact; Loading N/A (synchronous local reads); Empty N/A (defaults complete); Success = saved + toast; Disabled = save disabled until valid (explained inline, never silent).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: sentence announced as one contract; stepper value announced per step; errors announced (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); stepper/chips/toggle 44pt+, save 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-016`/`WF-004`/`WF-026` in; host/OS-settings out (matches FS §2).
- Cross-references: Source UC `UC-010` · Source EI `EI-004` · Owner F `F-043`, `F-044` (FR cite back-filled at Stage 6).
- Touch-target row: stepper/chips/toggle 44pt+; save 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: stepper + save in lower-middle thumb reach (reference grammar preserved).
- Meaning-group cap: 3 groups (intent, restraint, honesty), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on save only (commitment behavior); stepper/chips use selection cues, never link color.
