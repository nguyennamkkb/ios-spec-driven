# WF-029 Value Reel — wireframe (mirrors `feature-screens/FS-029-value-reel.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-029` · **Source UC**: `UC-011` · **Source EI**: `EI-004` · **Owner F**: `F-062`, `F-063`
- **Archetype**: Action (narrative — Zone C as Proof permitted) · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the 3:4 hero dominates; live counts and continue bar support. Wireframe interpretation: felt-proof second beat — scatter-to-order illustration first, verifiable counts second, forward motion last.
- **Scan Trace**: 1. Focal (hero `AST-003`) → 2. Supporting (live counts) → 3. Decision (continue vs skip) → 4. Primary action (Continue) → 5. Peripheral (none).
- **Screen Value Contract**: primary value = proof that survives skepticism; minimum evidence = hero + verifiable counts side by side; supporting = skip honesty; deferred = personalization, permissions; carrier = hero + counts pair.
- **Entry/Exit**: `WF-002` Begin in; `WF-030` on Continue; `WF-005` on Skip; no back beyond Welcome.

## §B. Divergent Composition Concepts

- **Concept-A / hero-plus-counts (chosen)**: 3:4 hero, live-count strip beneath, pinned Continue + Skip. Axes: composition felt-plus-verified; hierarchy feeling-first, numbers-second; carrier illustration + data; mental model proof-with-receipt.
- **Concept-B / statistics wall**: retention percentages and streak averages as heroes with a small illustration. Axes: composition argument-first; hierarchy number-first; carrier statistics.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-004`: proof before any ask — felt and verified) · UC fidelity (`UC-011`: guided proof step with Skip fast path intact).
- Concept-B checked; fidelity risk: arguing numbers deepen abandoner skepticism (claims without feeling — weaker `EI-004`).
- Candidate selection input: Concept-A advances (winner; proof-state interaction is state-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, proof-state interaction).
- Function Visibility Matrix: `F-062` absorb proof = `IMMEDIATE` (hero + counts); `F-063` continue = `CONTEXTUAL` (post-proof).
- State sequence: P0 hero + counts + pair → P1 Continue → `WF-030`, or Skip → `WF-005` day-zero.
- Task path: view (0 taps) → Continue/Skip (1 tap). No gestures. Dead ends: none.
- Function placement: proof always visible; pair contextual-post-read; hero non-interactive with `AST-003` (3:4 slot, center-safe, counts neighbor below).
- Risks: hero/data mismatch impression (mitigated: counts labeled as community aggregates beside the illustration); belief without understanding (mitigated: personalization next explains the mechanism).
- Navigation targets: `WF-002`, `WF-005`, `WF-030` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = felt + verified proof pair; weakness = none structural.
- Remove 30%: removing counts regresses verifiability to pure feeling — kept; removing Skip regresses the fast path — kept.
- Power User: N/A (one-visit proof).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Gestalt similarity (hero shares the reel's visual language) + Hick's law (binary Continue/Skip) + WCAG SC 1.4.10 (no-scroll proof) + ethical-retention screen (counts labeled aggregates, never fabricated personal data). No user override.

## §G. Approved Wireframes

- Screen value sentence: Proof you feel first and can verify second.
- Primary meaning and action: Scattered days become a clear pattern — continue to make it yours.
- Minimum evidence visible now: 3:4 hero (`AST-003`) + live aggregate counts.
- Supporting and deferred information: Skip honesty supports; personalization and permissions deferred downstream.
- Dominant information carrier: hero + counts pair (Zone C Proof under Action).
- Grouping map and relationship type: proof stack — hero (felt) above counts (verified) above pair (motion); feeling-then-verification-then-motion relationship.
- Container inventory with justification: no containers (hero/counts/pair read as one proof; containers would stage-manage belief).
- Open-space role: hero isolation guarantees feeling-first reading.
- Overload / long-content strategy: fixed content, no-scroll on reference phones; AX5 stacks without clipping.
- Empty-state value and next action: N/A (proof inventory fixed).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 hero → #2 counts → #3 Continue → #4 Skip.
- Content Zones Map (A/B/C/D): A Context (proof headline) · B Input + CTA (Continue/Skip) · C Proof (hero + counts, narrative allowance) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | proof headline   |  [Component:Text Block]
  | | hero 3:4   |   |  [Component:Hero Illustration AST-003]
  | |            |   |
  | counts strip     |  [Component:Text Block]
  | [ Continue ]     |  [Component:Primary Button §3.1]
  |   Skip           |  [Component:Secondary Button §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (single column held).
- 7 States: First Visit shows full proof; Returning N/A (one-visit proof — back re-reads, never revisits as new); Error N/A (no fallible operation); Loading N/A (bundled content); Empty N/A (fixed inventory); Success = Continue/Skip transition executed; Disabled N/A (both always available).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: hero alt "Scattered days resolving into an ordered monthly field", one summary element; pair next in rotor order (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); Continue 52pt thumb zone, Skip 44pt (§1.8).
- Entry / Exit points: `WF-002` in; `WF-030`/`WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-011` · Source EI `EI-004` · Owner F `F-062`, `F-063` (FR cite back-filled at Stage 6).
- Touch-target row: Continue 52pt; Skip 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: Continue pinned lower-middle thumb reach; Skip below it.
- Meaning-group cap: 3 groups (proof, verification, motion), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on Continue/Skip only (onward navigation behavior); hero/counts never use it.
