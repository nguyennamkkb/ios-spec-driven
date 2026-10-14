# WF-012 Correlation Detail — wireframe (mirrors `feature-screens/FS-012-correlation-detail.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Insights & Correlations · **Owner FS**: `FS-012` · **Source UC**: `UC-008`, `UC-013` · **Source EI**: `EI-003` · **Owner F**: `F-025`, `F-026`
- **Archetype**: Consumption · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the plain-language verdict dominates; overlay and source rows support. Wireframe interpretation: verdict-first analysis — conclusion hero, proof beneath, plumbing last.
- **Scan Trace**: 1. Focal (verdict sentence) → 2. Supporting (overlay shape) → 3. Decision (switch signal vs connect source) → 4. Primary action (signal switch) → 5. Peripheral (close).
- **Screen Value Contract**: primary value = one actionable conclusion; minimum evidence = the verdict sentence; supporting = overlay proof; deferred = other signals, paywall; carrier = verdict.
- **Entry/Exit**: `WF-011` card / `WF-010` signal link in (param: signal); back to host; `WF-024` connect out.

## §B. Divergent Composition Concepts

- **Concept-A / verdict-first (chosen)**: verdict hero, overlay beneath, source row last. Axes: composition conclusion-first; hierarchy words-over-charts; carrier sentence; mental model advice-slip.
- **Concept-B / matrix wall**: all signals as competing mini-charts with verdicts beneath each. Axes: composition parallel grid; hierarchy flat; carrier multiples.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-003` depth as earned, one verdict at a time) · UC fidelity (`UC-008` plain-language + strength wording; `UC-013` source-state row).
- Concept-B checked; fidelity risk: parallel charts invite spurious-pattern reading and bury the actionable verdict (analytical harm, not just taste).
- Candidate selection input: Concept-A advances (winner; overlay interaction is state-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, single-signal interaction).
- Function Visibility Matrix: `F-025` inspect/switch = `IMMEDIATE` (verdict + switcher); `F-026` connect = `SECONDARY` (only when data missing).
- State sequence: P0 verdict + overlay for the entry signal → P1 switch signal (recompute, position held) → P2 connect via `WF-024` when data missing.
- Task path: read (0 taps) → switch (1 tap) → connect (1 tap). Overlay points explorable by tap-snap with VoiceOver table equivalent (no gesture-only analysis — WCAG SC 2.5.1). Dead ends: none.
- Function placement: verdict always visible; overlay contextual proof; source row conditional.
- Risks: over-trust in weak correlations (mitigated: strength wording capped by engine rules — FR territory, reserved here as verdict copy); sparse-signal emptiness (mitigated: scaffold + log-more guidance).
- Navigation targets: `WF-011`, `WF-024` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = conclusion-first, safe sparsity handling; weakness = none structural.
- Remove 30%: removing per-point values (snap-only) improves glanceability — adopted; removing the source row regresses data-trust — kept.
- Power User: signal switching stays 1 tap; no burial.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Gestalt figure-ground (verdict figure, overlay ground) + Hick's law (one verdict, switcher secondary) + WCAG SC 1.4.1 (overlay paired with table, never color-alone) + Apple HIG (health-data purpose before permission). No user override.

## §G. Approved Wireframes

- Screen value sentence: One signal, one conclusion, its proof beneath.
- Primary meaning and action: Read what sleep (or steps, tags) does to your mood; switch or connect.
- Minimum evidence visible now: plain-language verdict sentence.
- Supporting and deferred information: overlay + source row support; other signals deferred to the switcher.
- Dominant information carrier: verdict sentence.
- Grouping map and relationship type: analysis stack — verdict (conclusion) above overlay (proof) above source (plumbing); proof-substantiates-conclusion relationship.
- Container inventory with justification: no cards (verdict/overlay/source read as one argument; containers would fragment the reasoning chain).
- Open-space role: verdict isolation guarantees conclusion-first reading.
- Overload / long-content strategy: overlay scrolls horizontally with snap on dense series; AX5 holds single column with table equivalent.
- Empty-state value and next action: no-shared-dates scaffold with log-more guidance (data-absent distinguished from compute-failed).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 verdict → #2 overlay → #3 source row → #4 switcher/close.
- Content Zones Map (A/B/C/D): A Hero Media (verdict) · B Key Info + CTA (overlay + switch) · C Detailed Content (point table) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | verdict sentence |  [Component:Text Block]
  | overlay chart    |  [Component:Overlay Chart §15]
  | source row       |  [Component:List Row §7.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Charts §15 (Overlay) · List Row §7.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + sparse-scaffold + AX5 (table equivalent surfaced).
- 7 States: First Visit shows verdict + overlay for the entry signal; Returning restores last signal; Error keeps verdict area with inline retry; Loading shows skeleton overlay; Empty shows scaffold with log-more guidance; Success = signal switched / source connected; Disabled = Health-denied signals show connect prompt (soft-block inline, never a disabled screen).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: verdict announced first, overlay exposed as paired table (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1, never color-alone (§1.3); switcher + connect 44pt+ (§1.8).
- Entry / Exit points: `WF-011`/`WF-010` in; host + `WF-024` out (matches FS §2).
- Cross-references: Source UC `UC-008`, `UC-013` · Source EI `EI-003` · Owner F `F-025`, `F-026` (FR cite back-filled at Stage 6).
- Touch-target row: switcher 44pt; connect 44pt; overlay snap 44pt effective (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: switcher within reach below verdict; source row above bottom edge.
- Meaning-group cap: 3 groups (conclusion, proof, plumbing), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on connect/switch only (navigation behavior); verdict never uses it.
