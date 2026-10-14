# WF-030 Goal Select — wireframe (mirrors `feature-screens/FS-030-goal-select.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-030` · **Source UC**: `UC-018` · **Source EI**: `EI-004` · **Owner F**: `F-064`, `F-065`
- **Archetype**: Action · **Density**: Light (3 zones used)
- **First Glance (structural)**: the four goal options dominate; payoff line and continue bar support. Wireframe interpretation: single-question profiling — options first, consequence whispered, commitment staged.
- **Scan Trace**: 1. Focal (options) → 2. Supporting (payoff line) → 3. Decision (choose vs skip) → 4. Primary action (Continue) → 5. Peripheral (back).
- **Screen Value Contract**: primary value = downstream relevance earned in one tap; minimum evidence = four legible goals with a preselected default; supporting = payoff consequence; deferred = reminder timing, check-in; carrier = option list.
- **Entry/Exit**: `WF-029` Continue in; `WF-031` on choose/skip; `WF-005` on skip-all; back to `WF-029`.

## §B. Divergent Composition Concepts

- **Concept-A / single-select options (chosen)**: four full rows, payoff whisper, pinned Continue + Skip. Axes: composition decision-list; hierarchy choice-first; disclosure single (no drill); mental model intake-card.
- **Concept-B / multi-select + free text**: checkboxes with an "other" field. Axes: composition rich-profile; hierarchy expressive-first; carrier form.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on cardinality axis · neutral · EI fidelity (`EI-004`: question serves value with defaults + Skip) · UC fidelity (`UC-018` 4 goals, default, payoff, skip all placed).
- Concept-B checked; fidelity risk: multi-profiles blur letter framing; typing breaks the tap-only budget (profiling cost without payoff).
- Candidate selection input: Concept-A advances (winner; single-select interaction); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, single-select interaction).
- Function Visibility Matrix: `F-064` choose = `IMMEDIATE` (options); `F-065` skip = `SECONDARY` (quiet parity).
- State sequence: P0 options with default preselected → P1 select (payoff line confirms consequence) → P2 Continue → `WF-031`, or Skip → defaults → `WF-031`/`WF-005`.
- Task path: tap option → tap Continue (2 taps); Skip (1 tap). No gestures. Dead ends: none.
- Function placement: options always visible; payoff contextual; pair pinned.
- Risks: default-bias toward patterns (accepted: default is the honest majority; Skip costs nothing); payoff vagueness (mitigated: payoff names the letter framing concretely).
- Navigation targets: `WF-005`, `WF-029`, `WF-031` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = one-tap relevance, honest defaults; weakness = none structural.
- Remove 30%: removing the payoff line regresses answer-earning honesty — kept; removing Skip would interrogate — kept.
- Power User: N/A (one-visit profiling).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (4 options, default preselected) + WCAG SC 3.3.2 (payoff labels the consequence) + Gestalt proximity (payoff grouped with options) + ethical-retention screen (Skip parity — no interrogation pattern). No user override.

## §G. Approved Wireframes

- Screen value sentence: One tap tells the app why you came; everything downstream listens.
- Primary meaning and action: Choose your goal — or skip and keep the default.
- Minimum evidence visible now: four goal options with the default marked.
- Supporting and deferred information: payoff line supports; timing and check-in deferred downstream.
- Dominant information carrier: option list.
- Grouping map and relationship type: intake stack — question (ask) above options (choice) above payoff (consequence) above pair (motion); ask-enables-choice-earns-motion relationship.
- Container inventory with justification: rows use dividers (sequence grouping justified: goals compare as parallel options; cards would isolate what must compare).
- Open-space role: option separation keeps four goals scannable without merging.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps without clipping.
- Empty-state value and next action: N/A (fixed option inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 options → #2 payoff → #3 Continue → #4 Skip.
- Content Zones Map (A/B/C/D): A Context (question) · B Input + CTA (options/Continue) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | question line    |  [Component:Text Block]
  | goal row (x4)    |  [Component:List Row §7.1]
  | payoff line      |  [Component:Text Block]
  | [ Continue ]     |  [Component:Primary Button §3.1]
  |   Skip           |  [Component:Secondary Button §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Light ships one layout (identical landscape).
- 7 States: First Visit shows options with default preselected; Returning N/A (one-visit profiling — back re-reads, never new); Error N/A (selection-only input cannot invalidate; store failure retries silently); Loading N/A (bundled options); Empty N/A (fixed inventory); Success = choice/skip → `WF-031`; Disabled N/A (Continue always live on the default).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: options announced with name + selected state; payoff announced as consequence (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); options 48pt, Continue 52pt thumb zone, Skip 44pt (§1.8).
- Entry / Exit points: `WF-029` in; `WF-031`/`WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-018` · Source EI `EI-004` · Owner F `F-064`, `F-065` (FR cite back-filled at Stage 6).
- Touch-target row: options 48pt; Continue 52pt; Skip 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: Continue pinned lower-middle thumb reach; Skip below it.
- Meaning-group cap: 3 groups (ask, choice, motion), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on Continue/Skip only (onward navigation behavior); options use selection cues, never link color.
