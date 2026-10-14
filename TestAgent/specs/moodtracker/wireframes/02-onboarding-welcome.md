# WF-002 Onboarding Welcome — wireframe (mirrors `feature-screens/FS-002-onboarding-welcome.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: (system) — first-run persuasion, pre-value
- **Owner FS**: `FS-002` · **Source UC**: `UC-011`, `UC-017` · **Source EI**: `EI-004` · **Owner F**: `F-002`, `F-003`
- **Archetype**: Action (narrative — Zone C as Proof permitted) · **Density**: Light (3 zones used)
- **First Glance (structural)**: the 3:4 hero illustration dominates; promise and Begin are subordinate. Wireframe interpretation: felt-proof stack — hero feeling first, promise line second, decision last (USER REVISION 2026-10-14: hero replaces the preview strip; live-data proof moves to `WF-029`).
- **Scan Trace**: 1. Focal (hero) → 2. Supporting (promise line) → 3. Decision (Begin vs Skip) → 4. Primary action (Begin) → 5. Peripheral (none).
- **Screen Value Contract**: primary value = belief before commitment; minimum evidence = hero carrying the ascending-week payoff; supporting = promise + pledge; deferred = permissions, account, pricing; carrier = hero illustration (Zone C Proof under Action).
- **Entry/Exit**: `WF-001` handoff in; `WF-029` (Begin) or `WF-005` (Skip) out; no back.

## §B. Divergent Composition Concepts

- **Concept-A / hero-led proof (chosen)**: 3:4 hero, compact promise, pinned Begin, quiet Skip. Axes: composition felt-proof stack; hierarchy illustration-first; disclosure simultaneous (all visible, no paging); mental model outcome-felt (feel the payoff, then start).
- **Concept-B / question-first dialogue**: welcome line as a question ("Ready to see your month?") with Yes/Not-yet answers, hero deferred. Axes: interaction conversational; hierarchy decision-first; pacing progressive (commit, then evidence).

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-004`: value felt before any ask) · UC fidelity (`UC-011`: guided path entry with Skip fast path; `UC-017`: single-screen content rotor-friendly).
- Concept-B checked; fidelity risk: question-first delays felt value past the first screen (weaker `EI-004`).
- Candidate selection input: Concept-A leads on `EI-004` fidelity; B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting-class narrative — winner prototyped; interaction is a two-button decision, state-light).
- Function Visibility Matrix: `F-002` Begin = `CONTEXTUAL` (after proof); `F-003` Skip = `SECONDARY`; hero `AST-002` = `IMMEDIATE` carrier (not a function — evidence illustration per Action-archetype Zone C Proof rule; 3:4 slot, center-safe, promise line neighbors above).
- State sequence: P0 arrival (hero + promise + pair, no scroll) → P1 Begin → `WF-029`, or P1 Skip → `WF-005`. No loading, no error states exist.
- Task path: 1 tap to either outcome; no gestures (no single-pointer equivalent needed); no dead ends (both paths land onward).
- Function placement: both functions visible (decision screen, no disclosure); hero non-interactive.
- Risks: low — hero production quality gates belief (mitigated: `AST-002` brief carries the DD §5 style contract + alt text); illustration-vs-data confusion (mitigated: live-data proof follows immediately on `WF-029`).
- Navigation targets: `WF-005`, `WF-029` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = felt value before commitment, zero-scroll contract; weakness = belief rests on illustration quality (Stage-5 brief + production step own it).
- Remove 30%: removing the pledge line improves focus with negligible trust cost (hero carries trust); removing hero destroys the screen — kept.
- Power User: N/A (one-visit narrative, no repeated action).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A, hero revision).** Evidence: rationale + Low-Fi (2 concepts) + prototype (winner) + matrices + stress tests. Laws: Hick's law (2-option decision, no extra choices) + Gestalt similarity (hero shares the reel's visual language so the promise is legible) + WCAG SC 1.4.10 (no-scroll content) + Apple HIG onboarding (value before permission). User-directed hero revision 2026-10-14 recorded in §A. No user override beyond it.

## §G. Approved Wireframes

- Screen value sentence: Belief before commitment, felt in one screen.
- Primary meaning and action: This is where a filled week takes you; Begin starts yours.
- Minimum evidence visible now: 3:4 hero illustration (`AST-002`).
- Supporting and deferred information: promise + pledge support; permissions, pricing, account deferred past first check-in.
- Dominant information carrier: hero illustration (Zone C Proof under Action).
- Grouping map and relationship type: vertical stack — promise (context) above hero (felt proof) above Begin/Skip (decision); linear dependency relationship (decision depends on proof).
- Container inventory with justification: no containers (whitespace grouping justified: three elements with a strict reading order need no boundaries; any card would compete with the hero).
- Open-space role: separation enforces the proof-before-decision reading order.
- Overload / long-content strategy: fixed content, no-scroll contract on reference phones; AX5 stacks promise above hero without clipping (single layout, Light density).
- Empty-state value and next action: N/A (static narrative has no data to be empty of).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 hero → #2 promise line → #3 Begin → #4 Skip.
- Content Zones Map (A/B/C/D): A Context (promise) · B Input + CTA (Begin/Skip) · C Proof (hero `AST-002`, narrative allowance) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | promise line     |  [Component:Text Block]
  | | hero 3:4   |   |  [Component:Hero Illustration AST-002]
  | |            |   |
  | [ Begin        ] |  [Component:Primary Button §3.1]
  |   Skip           |  [Component:Secondary Button §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Light screens ship one layout (landscape identical; AX5 stacks vertically).
- 7 States: First Visit shows full narrative; Returning N/A (one-visit screen, never revisited); Error N/A (no fallible operation); Loading N/A (bundled static content + produced hero); Empty N/A (static narrative); Success = Begin/Skip transition executed; Disabled N/A (actions always available).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: VoiceOver order hero-summary → promise → Begin → Skip; hero carries alt "Filled week ascending toward morning light" (§1.1); Dynamic Type to 200% without clipping (§1.2); contrast 4.5:1 text (§1.3); no motion to reduce (§1.4); touch floor 44pt both controls, 8pt spacing (§1.8).
- Entry / Exit points: `WF-001` in; `WF-029` / `WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-011`, `UC-017` · Source EI `EI-004` · Owner F `F-002`, `F-003` (FR cite back-filled at Stage 6).
- Touch-target row: Begin 52pt tall full-width; Skip 44pt; gaps 8pt+ (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: Begin pinned lower-middle thumb reach; Skip below it (reachable, subordinate).
- Meaning-group cap: 3 groups (promise, proof, decision), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color used only on Begin/Skip (same behavior: onward navigation); never decorative elsewhere on this screen.
