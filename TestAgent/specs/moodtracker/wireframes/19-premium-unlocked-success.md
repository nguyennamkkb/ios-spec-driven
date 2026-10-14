# WF-019 Premium Unlocked Success — wireframe (mirrors `feature-screens/FS-019-premium-unlocked-success.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Subscription & Paywall · **Owner FS**: `FS-019` · **Source UC**: `UC-015` · **Source EI**: `EI-007` · **Owner F**: `F-041`, `F-042`
- **Archetype**: Consumption · **Density**: Light (2 zones used)
- **First Glance (structural)**: the confirmation header dominates; unlock list and continue bar support. Wireframe interpretation: receipt-first confirmation — facts before festivity.
- **Scan Trace**: 1. Focal (plan + active state) → 2. Supporting (unlock list with destinations) → 3. Decision (tour vs done) → 4. Primary action (tour/done, equal) → 5. Peripheral (receipt details).
- **Screen Value Contract**: primary value = charge certainty + orientation; minimum evidence = exact plan + active state; supporting = capability destinations; deferred = the capabilities themselves; carrier = confirmation header.
- **Entry/Exit**: `WF-018` purchase/restore in (param: plan); `WF-011` rack on tour; host on done; no back into paywall.

## §B. Divergent Composition Concepts

- **Concept-A / receipt-first confirmation (chosen)**: header facts, unlock list with destinations, tour + done bar. Axes: composition facts-first; hierarchy certainty-over-celebration; carrier receipt + directory.
- **Concept-B / celebration-first**: confetti hero with feature carousel and single continue. Axes: composition festivity-first; hierarchy emotion-first; carrier celebration.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-007` comparison resolves into confirmed value) · UC fidelity (`UC-015` confirmation + unlock orientation).
- Concept-B checked; fidelity risk: festivity before facts leaves charge anxiety unanswered (trust failure at the money moment).
- Candidate selection input: Concept-A advances (winner; confirm-then-orient interaction is state-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, receipt-then-orient interaction).
- Function Visibility Matrix: `F-041` confirm = `IMMEDIATE` (header); `F-042` tour = `CONTEXTUAL` (post-certainty); done = `CONTEXTUAL` (equal exit).
- State sequence: P0 verifying (brief) → P1 confirmed header + list → P2 tour to `WF-011` rack or done to host.
- Task path: read (0 taps) → tour/done (1 tap). No gestures. Dead ends: none.
- Function placement: header always visible; list contextual; both exits persistent.
- Risks: verify-failure anxiety (mitigated: inline retry with paywall context preserved, no double-charge path); offline false-confirmation (mitigated: pending state, never false success).
- Navigation targets: `WF-011`, `WF-018` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = anxiety-first ordering, oriented money; weakness = none structural.
- Remove 30%: removing receipt details (plan/price/renewal) regresses verification — kept subordinate; removing tour regresses capability discovery — kept.
- Power User: N/A (one-visit confirmation).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (two equal exits) + Doherty Threshold (verification reserves progress state) + Gestalt proximity (header owns its list) + WCAG SC 2.5.5 (48pt rows). No user override.

## §G. Approved Wireframes

- Screen value sentence: Your money landed — here's what it bought, and where it lives.
- Primary meaning and action: Confirm the plan; tour the unlocks or go use them.
- Minimum evidence visible now: exact plan + active state header.
- Supporting and deferred information: unlock directory supports; capabilities deferred to their surfaces.
- Dominant information carrier: confirmation header.
- Grouping map and relationship type: confirmation stack — header (fact) above directory (orientation) above exits (depth choice); fact-grounds-orientation relationship.
- Container inventory with justification: no cards (header/list/exits read as one receipt; containers would festive-up a trust surface).
- Open-space role: header isolation guarantees certainty-first reading.
- Overload / long-content strategy: directory scrolls between fixed header and exit bar; AX5 holds single column.
- Empty-state value and next action: N/A (valid receipts always yield the full list).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 header → #2 unlock list → #3 tour/done → #4 receipt details.
- Content Zones Map (A/B/C/D): A Hero Media (confirmation) · B Key Info + CTA (list + exits) · C Detailed Content (receipt details) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | plan + active    |  [Component:Text Block]
  | unlock row >     |  [Component:List Row §7.1]
  | unlock row >     |
  | [ Tour ] [Done]  |  [Component:Primary §3.1 / Secondary §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Light ships one layout (directory scrolls on compact).
- 7 States: First Visit shows verifying then confirmed content; Returning N/A (one-visit confirmation); Error shows inline retry with paywall context preserved; Loading shows receipt-verification shimmer; Empty N/A (valid receipts yield full list); Success = tour/done executed; Disabled N/A (both exits always available).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: header announced with plan + state; rows announce capability + destination (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); rows 48pt, exits 52pt/44pt (§1.8).
- Entry / Exit points: `WF-018` in; `WF-011`/host out (matches FS §2).
- Cross-references: Source UC `UC-015` · Source EI `EI-007` · Owner F `F-041`, `F-042` (FR cite back-filled at Stage 6).
- Touch-target row: rows 48pt; tour 52pt; done 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: tour in lower-middle thumb reach; done beside it (equal exits).
- Meaning-group cap: 3 groups (fact, orientation, depth choice), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on tour only (navigation behavior); done uses secondary treatment.
