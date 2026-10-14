# WF-031 Reminder Time — wireframe (mirrors `feature-screens/FS-031-reminder-time.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-031` · **Source UC**: `UC-010`, `UC-018` · **Source EI**: `EI-004` · **Owner F**: `F-066`, `F-067`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the time stepper with day chips dominates; spoken sentence and continue bar support. Wireframe interpretation: contract-first scheduling — compose the sentence, verify it, commit it.
- **Scan Trace**: 1. Focal (stepper + chips) → 2. Supporting (spoken sentence) → 3. Decision (set vs skip) → 4. Primary action (Continue) → 5. Peripheral (back).
- **Screen Value Contract**: primary value = a nudge tuned before it ever fires; minimum evidence = live sentence matching storage-to-be; supporting = day coverage; deferred = quiet hours (full config later), permission; carrier = stepper + sentence pair.
- **Entry/Exit**: `WF-030` choose/skip in; `WF-003` on set/skip; `WF-005` on skip-all; back to `WF-030`.

## §B. Divergent Composition Concepts

- **Concept-A / sentence-first scheduler (chosen)**: stepper + chips with live sentence, pinned Continue + Skip. Axes: composition contract-first; hierarchy intent-first; carrier spoken sentence; mental model appointment-card.
- **Concept-B / defer-to-Settings**: no timing screen (defaults only, tune later). Axes: composition omission; hierarchy speed-first; carrier none.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on staging axis · neutral · EI fidelity (`EI-004`: relevance asked once, with defaults + Skip) · UC fidelity (`UC-010` time/days stored; `UC-018` defaults + skip + payoff to `WF-020`).
- Concept-B checked; fidelity risk: blind 21:30 defaults misfire across chronotypes and trigger instant opt-outs (relevance failure).
- Candidate selection input: Concept-A advances (winner; staged-commit interaction); B archived (misfire risk).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, staged-commit interaction).
- Function Visibility Matrix: `F-066` set = `IMMEDIATE` (stepper + chips); `F-067` skip = `SECONDARY`.
- State sequence: P0 defaults with matching sentence → P1 adjust (sentence tracks, nothing fires) → P2 Continue (stored) → `WF-003`, or Skip (defaults) → `WF-003`/`WF-005`.
- Task path: adjust → Continue (2–3 taps); Skip (1 tap). Stepper is tap-based (no drag-only control — WCAG SC 2.5.1 satisfied by construction). Dead ends: none.
- Function placement: stepper always visible; sentence contextual confirmation; pair pinned.
- Risks: sentence/storage divergence (mitigated: single source of truth renders both); chronotype edge cases (mitigated: days + later full config at `WF-020`).
- Navigation targets: `WF-003`, `WF-005`, `WF-030` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = contract-visible scheduling, no stray fires; weakness = none structural.
- Remove 30%: removing the sentence regresses the contract to scattered controls — kept; removing Skip would interrogate — kept.
- Power User: N/A (one-visit timing).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (one timing decision with complete defaults) + Gestalt continuity (sentence mirrors storage exactly) + WCAG SC 2.5.1 (tap stepper, no drag-only) + Fitts's law (stepper in thumb zone). No user override.

## §G. Approved Wireframes

- Screen value sentence: The nudge tuned before it ever fires — verified in one sentence.
- Primary meaning and action: Set when it comes; the sentence proves the setting.
- Minimum evidence visible now: live spoken sentence matching the draft schedule.
- Supporting and deferred information: day chips support; quiet hours and permission deferred downstream.
- Dominant information carrier: stepper + sentence pair.
- Grouping map and relationship type: contract stack — stepper (intent) above sentence (proof) above pair (motion); intent-proves-then-moves relationship.
- Container inventory with justification: no cards (stepper/sentence/pair read as one contract; stepper uses position, not a container).
- Open-space role: sentence isolation guarantees contract-first reading.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps the sentence without clipping.
- Empty-state value and next action: N/A (defaults always complete).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 stepper + chips → #2 sentence → #3 Continue → #4 Skip.
- Content Zones Map (A/B/C/D): A Context (timing question) · B Input + CTA (stepper/pair) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | timing question  |  [Component:Text Block]
  | time stepper     |  [Component:Stepper §9.4]
  | day chips        |  [Component:Tag/Chip §10.3]
  | sentence line    |  [Component:Text Block]
  | [ Continue ]     |  [Component:Primary Button §3.1]
  |   Skip           |  [Component:Secondary Button §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Stepper §9.4 · Tag/Chip §10.3 · Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (sentence wraps, controls hold 44pt).
- 7 States: First Visit shows defaults with matching sentence; Returning N/A (one-visit timing — back re-reads); Error N/A (stepper input cannot invalidate; store failure retries silently); Loading N/A (bundled); Empty N/A (defaults complete); Success = stored → `WF-003`; Disabled N/A (Continue always live on defaults).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: stepper value announced per step with sentence confirmation (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); stepper/chips 44pt+, Continue 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-030` in; `WF-003`/`WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-010`, `UC-018` · Source EI `EI-004` · Owner F `F-066`, `F-067` (FR cite back-filled at Stage 6).
- Touch-target row: stepper/chips 44pt+; Continue 52pt; Skip 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: stepper + Continue in lower-middle thumb reach (reference grammar preserved).
- Meaning-group cap: 3 groups (intent, proof, motion), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on Continue/Skip only (onward navigation behavior); stepper/chips use selection cues, never link color.
