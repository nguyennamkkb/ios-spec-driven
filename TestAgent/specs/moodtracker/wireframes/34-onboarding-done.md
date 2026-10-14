# WF-034 Onboarding Done — wireframe (mirrors `feature-screens/FS-034-onboarding-done.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-034` · **Source UC**: `UC-011` · **Source EI**: `EI-004` · **Owner F**: `F-072`
- **Archetype**: Action (narrative — Zone C as Proof permitted) · **Density**: Light (3 zones used)
- **First Glance (structural)**: the 3:4 arrival hero dominates; shelf preview and begin bar support. Wireframe interpretation: arrival-felt handoff — the library built for one reader, then the door into Today.
- **Scan Trace**: 1. Focal (hero `AST-005`) → 2. Supporting (shelf preview in trial/free variant) → 3. Decision (begin now — the only motion) → 4. Primary action (Begin) → 5. Peripheral (none).
- **Screen Value Contract**: primary value = arrival that opens a habit instead of closing a process; minimum evidence = hero + truthful shelf state; supporting = variant-correct preview; deferred = the app itself; carrier = hero + preview pair.
- **Entry/Exit**: `WF-033` start/decline/restore in (param: trial state); `WF-005` on Begin with shelf reflected; forward-only (no back into trial).

## §B. Divergent Composition Concepts

- **Concept-A / arrival-felt handoff (chosen)**: 3:4 hero, variant shelf preview, single Begin. Axes: composition arrival-first; hierarchy feeling-first; carrier illustration + live state; mental model library-door.
- **Concept-B / checklist recap**: setup steps ticked with Begin. Axes: composition administrative; hierarchy audit-first; carrier checklist.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-004`: arrival is value — trial state only changes which shelf renders) · UC fidelity (`UC-011`: guided path ends in shelf handoff).
- Concept-B checked; fidelity risk: administrative close breaks the product's visual language at the handoff moment (continuity failure).
- Candidate selection input: Concept-A advances (winner; arrival-state interaction is state-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, arrival-state interaction).
- Function Visibility Matrix: `F-072` begin = `CONTEXTUAL` (post-arrival; the only motion on screen).
- State sequence: P0 hero + variant preview + Begin → P1 Begin → `WF-005` (shelf reflected, trial or free).
- Task path: view (0 taps) → Begin (1 tap). No gestures. Dead ends: none.
- Function placement: hero always visible; preview contextual; Begin pinned.
- Risks: variant mismatch (trial user seeing free shelf — mitigated: state carried as param, rendered exactly); back-into-trial temptation (mitigated: forward-only by design).
- Navigation targets: `WF-005`, `WF-033` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = habit-opening continuity, truthful variants; weakness = none structural.
- Remove 30%: removing the preview regresses arrival truth to pure feeling — kept; removing the hero regresses arrival feeling to pure inventory — kept.
- Power User: N/A (one-visit arrival).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Gestalt similarity (shelf preview continues the product's visual language into Today) + Hick's law (single motion: Begin) + WCAG SC 1.4.10 (no-scroll arrival). No user override.

## §G. Approved Wireframes

- Screen value sentence: Arrived — your shelf is real, Today is open.
- Primary meaning and action: See what the path earned; begin where the habit lives.
- Minimum evidence visible now: 3:4 hero (`AST-005`) + variant-correct shelf preview.
- Supporting and deferred information: variant state supports; the app deferred past Begin.
- Dominant information carrier: hero + preview pair (Zone C Proof under Action).
- Grouping map and relationship type: arrival stack — hero (feeling) above preview (inventory) above Begin (motion); feeling-then-inventory-then-motion relationship.
- Container inventory with justification: no containers (hero/preview/Begin read as one arrival; containers would process-ize a moment that must feel like opening).
- Open-space role: hero isolation guarantees arrival-first reading.
- Overload / long-content strategy: fixed content, no-scroll on reference phones; AX5 stacks without clipping.
- Empty-state value and next action: N/A (both variants always render).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 hero → #2 preview → #3 Begin → #4 none.
- Content Zones Map (A/B/C/D): A Context (arrival) · B Input + CTA (Begin) · C Proof (hero + preview, narrative allowance) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | | hero 3:4   |   |  [Component:Hero Illustration AST-005]
  | |            |   |
  | shelf preview    |  [Component:Shelf Preview]
  | [ Begin in     ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Light ships one layout (identical landscape).
- 7 States: First Visit shows hero + variant preview + Begin; Returning N/A (dissolves permanently — never revisited); Error N/A (no fallible operation); Loading N/A (bundled content); Empty N/A (both variants render); Success = Begin → `WF-005` reflected; Disabled N/A (Begin always live).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: hero alt "Letter shelf filling above an open today card", one summary element; preview next in rotor order (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); Begin 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-033` in; `WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-011` · Source EI `EI-004` · Owner F `F-072` (FR cite back-filled at Stage 6).
- Touch-target row: Begin 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: Begin above tab-bar position in thumb reach (no tab bar on arrival surface).
- Meaning-group cap: 3 groups (feeling, inventory, motion), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on Begin only (handoff behavior); hero/preview never use it.
