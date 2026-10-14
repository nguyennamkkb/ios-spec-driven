# WF-026 Notification Landing — wireframe (mirrors `feature-screens/FS-026-notification-landing.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Engagement & Reminders · **Owner FS**: `FS-026` · **Source UC**: `UC-010`, `UC-001` · **Source EI**: `EI-001` · **Owner F**: `F-055`, `F-056`
- **Archetype**: Action · **Density**: Light (2 zones used)
- **First Glance (structural)**: the zero-preamble stamp dominates; pending-state line and quiet exits support. Wireframe interpretation: bridge-as-capture — the landing IS the stamp, not a path to it.
- **Scan Trace**: 1. Focal (anchors) → 2. Supporting (pending-day line) → 3. Decision (seal vs dismiss) → 4. Primary action (anchor tap) → 5. Peripheral (manage link).
- **Screen Value Contract**: primary value = the nudge honored in one tap; minimum evidence = live pending-day line (today unsealed, streak at stake); supporting = manage path; deferred = full Today; carrier = anchors.
- **Entry/Exit**: notification / cold widget tap in (param: today); dissolves to `WF-005` on seal/dismiss; `WF-006` enrich; `WF-020` manage.

## §B. Divergent Composition Concepts

- **Concept-A / bridge-as-capture (chosen)**: live anchors with pending line, quiet dismiss + manage. Axes: composition transient-bridge; hierarchy action-only; pacing zero-preamble; mental model doorway-that-acts.
- Justification for lack of divergence (Commodity): a transient bridge has no meaningful structural alternative — landing on Home first (the only alternative) breaks the nudge's promise and was rejected as the Counter Hypothesis, not a peer concept; native convention fixes the composition.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinctness N/A (single candidate by justification) · neutrality holds · EI fidelity (`EI-001` capture dominates with zero preamble) · UC fidelity (`UC-010` deep-link target enters the entry surface; `UC-001` seal path intact). Candidate selection input: Concept-A proceeds.

## §D. Functional Prototype Sprint

- Commodity — prototype skipped with justification: tap-to-seal with immediate dissolve, no state beyond pending/sealed, no gesture, no disclosure. Function Visibility Matrix: `F-055` seal = `IMMEDIATE` (anchors); `F-056` dismiss = `SECONDARY`.
- State sequence: P0 pending anchors → P1 seal → dissolve to `WF-005`, or dismiss → `WF-005` unsealed, or manage → `WF-020`.
- Task path: 1 tap to seal; 1 tap to dismiss. No gestures. Dead ends: none (sealed-day taps dissolve to Today, never re-stamp).
- Function placement: anchors always interactive on arrival; exits quiet.
- Risks: cold-start render delay past the 1s budget (mitigated: bundled options paint before store read completes); accidental-tap seals (mitigated: one-tap seal is the nudge's promise — undo via `WF-009` amend path exists).
- Navigation targets: `WF-005`, `WF-006`, `WF-020` (all allocated).

## §E. Prototype Comparison

- Single candidate. Remove 30%: removing the pending line regresses purpose proof ("why am I here") — kept; removing manage regresses nudge control — kept. Power User: N/A (transient bridge, no repeated action).

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi + Commodity justification + matrices. Laws: Fitts's law (anchors first-paint, thumb-sized) + Doherty Threshold (tappable capture within 1s of foreground) + Hick's law (seal-or-dismiss binary). No user override.

## §G. Approved Wireframes

- Screen value sentence: The nudge kept its promise — tap, sealed, home.
- Primary meaning and action: Seal today from the notification with nothing between.
- Minimum evidence visible now: pending-day line + live anchors.
- Supporting and deferred information: manage path supports; full Today deferred past dissolve.
- Dominant information carrier: anchors.
- Grouping map and relationship type: bridge column — pending line (purpose) above anchors (action) with quiet exits (escape); purpose-enables-action relationship.
- Container inventory with justification: no containers (a bridge must not look like a destination; any card would suggest staying).
- Open-space role: minimal chrome proves transience (this surface dissolves by design).
- Overload / long-content strategy: fixed content, no-scroll; AX5 holds without clipping.
- Empty-state value and next action: N/A (anchors are fixed inventory; sealed-day taps dissolve, never empty).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 anchors → #2 pending line → #3 dismiss → #4 manage.
- Content Zones Map (A/B/C/D): A Context (pending line) · B Input + CTA (anchors) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | today unsealed   |  [Component:Text Block]
  | [a][a][a][a]     |  [Component:Option Grid]
  | dismiss  manage  |  [Component:Text Row]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: (bridge uses native option + text rows bound at UI application; no catalog component redefined).
- Layout variants (≥1 for Medium/Dense): Light ships one layout (identical cold/warm).
- 7 States: First Visit shows pending anchors (every notification arrival is a first visit — no memory); Returning N/A (bridge never revisited — it dissolves); Error shows inline retry with choice kept; Loading N/A (bundled paint before store read); Empty N/A (fixed inventory); Success = sealed → dissolve to `WF-005`; Disabled N/A (anchors always live; sealed-day taps dissolve instead of disabling).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: anchors labeled with action + day state; pending line announced first (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); anchors 44pt, exits 44pt (§1.8).
- Entry / Exit points: notification/widget in; `WF-005`/`WF-006`/`WF-020` out (matches FS §2).
- Cross-references: Source UC `UC-010`, `UC-001` · Source EI `EI-001` · Owner F `F-055`, `F-056` (FR cite back-filled at Stage 6).
- Touch-target row: anchors 44pt; exits 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: anchors centered in thumb arc on arrival; exits reachable without stretch.
- Meaning-group cap: 2 groups (purpose, action), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color unused here (anchors use selection behavior; exits use text treatments — no commitment CTA on a bridge).
