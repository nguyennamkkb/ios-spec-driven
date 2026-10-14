# WF-028 Empty Home — wireframe (mirrors `feature-screens/FS-028-empty-home.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Logging Core · **Owner FS**: `FS-028` · **Source UC**: `UC-001`, `UC-005` · **Source EI**: `EI-004`, `EI-002` · **Owner F**: `F-059`, `F-060`
- **Archetype**: Action (narrative — Zone C as Proof permitted) · **Density**: Light (3 zones used)
- **First Glance (structural)**: the sample reel preview dominates; invitation and first-seal CTA support. Wireframe interpretation: proof-before-first-tap — show the filled week, then ask for today.
- **Scan Trace**: 1. Focal (sample preview) → 2. Supporting (invitation contract) → 3. Decision (log now vs browse tabs) → 4. Primary action (first-seal CTA) → 5. Peripheral (tabs).
- **Screen Value Contract**: primary value = skepticism converted to a first tap; minimum evidence = sample filled week; supporting = 3-second contract line; deferred = full capture, history; carrier = sample preview.
- **Entry/Exit**: `WF-005` position on zero entries / `WF-002` Skip on fresh accounts in; `WF-006` on CTA; dissolves to `WF-005` normal on first seal.

## §B. Divergent Composition Concepts

- **Concept-A / sample-proof invitation (chosen)**: invitation line, sample preview, first-seal CTA. Axes: composition evidence-led invitation; hierarchy proof-first; carrier sample reel; mental model open-house.
- **Concept-B / blank CTA**: single "Log your first mood" button on an empty home. Axes: composition demand-first; hierarchy action-only; carrier button.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-004` value before ask — proof precedes the tap; `EI-002` pattern promise previewed) · UC fidelity (`UC-001` day-zero seal; `UC-005` sample shows what history becomes).
- Concept-B checked; fidelity risk: repeats the cold start that failed abandoners elsewhere (demands effort before showing payoff — weaker `EI-004`).
- Candidate selection input: Concept-A advances (winner; trivial interaction, single prototype for the invitation state); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, invitation-state interaction).
- Function Visibility Matrix: `F-060` sample preview = `IMMEDIATE` (proof); `F-059` first seal = `CONTEXTUAL` (path once payoff is believed).
- State sequence: P0 invitation + sample + CTA → P1 CTA to `WF-006` → P2 first seal → dissolve to `WF-005` normal (this surface never reappears).
- Task path: view proof (0 taps) → tap CTA (1 tap). No gestures. Dead ends: none (tabs browsable, CTA always live).
- Function placement: proof always visible; CTA contextual-post-proof.
- Risks: sample mistaken for real data (mitigated: marked illustrative, one summary element to VoiceOver); CTA blindness post-proof (mitigated: CTA pinned in thumb zone).
- Navigation targets: `WF-005`, `WF-006` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = doubt converted with shown evidence; weakness = none structural.
- Remove 30%: removing the invitation line regresses the habit contract — kept one line; removing sample regresses belief — kept.
- Power User: N/A (one-visit surface by design).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (one path: log) + Gestalt similarity (sample mirrors the real reel layout so the promise is legible) + ethical-retention screen (no streak-anxiety on day zero — invitation, not pressure). No user override.

## §G. Approved Wireframes

- Screen value sentence: See the filled week first — then start yours.
- Primary meaning and action: Three seconds today, a clear picture in two weeks — log the first one.
- Minimum evidence visible now: sample filled-week preview (marked illustrative).
- Supporting and deferred information: invitation contract supports; full capture and history deferred past the first seal.
- Dominant information carrier: sample preview (Zone C Proof under Action).
- Grouping map and relationship type: invitation stack — contract (promise) above sample (proof) above CTA (path); proof-earns-path relationship.
- Container inventory with justification: no cards (invitation/sample/path read as one open house; the sample frame is an evidence boundary, not a card).
- Open-space role: sample isolation guarantees proof-first reading.
- Overload / long-content strategy: fixed content, no-scroll on reference phones; AX5 stacks without clipping.
- Empty-state value and next action: this surface IS the empty answer (never its own empty sub-state).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 sample → #2 invitation → #3 CTA → #4 tabs.
- Content Zones Map (A/B/C/D): A Context (invitation) · B Input + CTA (first seal) · C Proof (sample preview, narrative allowance) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | invitation line  |  [Component:Text Block]
  | [sample week]    |  [Component:Illustrated Sample]
  | [ Log today    ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Light ships one layout (identical landscape).
- 7 States: First Visit shows invitation + sample + CTA (the day-zero arrival); Returning N/A (dissolves permanently on first seal — never revisited); Error N/A (no fallible operation; capture failures belong to `WF-006`); Loading N/A (bundled content); Empty = this surface (the empty answer itself); Success = first seal → `WF-005` normal; Disabled N/A (CTA always live).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: sample exposed as one illustrative summary element, CTA next in rotor order (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); CTA 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-005`/`WF-002` in; `WF-006`/dissolve out (matches FS §2).
- Cross-references: Source UC `UC-001`, `UC-005` · Source EI `EI-004`, `EI-002` · Owner F `F-059`, `F-060` (FR cite back-filled at Stage 6).
- Touch-target row: CTA 52pt; sample non-interactive (marked illustrative, no dead taps) (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: CTA above tab bar in thumb reach; sample centered for viewing.
- Meaning-group cap: 3 groups (promise, proof, path), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on CTA only (commitment behavior); sample/invitation never use it.
