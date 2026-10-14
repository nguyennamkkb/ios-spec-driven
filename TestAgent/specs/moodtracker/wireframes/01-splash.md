# WF-001 Splash — wireframe (mirrors `feature-screens/FS-001-splash.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: (system) — launch gate, pre-navigation
- **Owner FS**: `FS-001` · **Source UC**: `UC-011` · **Source EI**: `EI-004` · **Owner F**: `F-001`
- **Archetype**: Consumption · **Density**: Light (2 zones used)
- **First Glance (structural)**: the promise line dominates a quiet field; the activity indicator is subordinate. Wireframe interpretation: single centered column, no competing chrome, no navigation.
- **Scan Trace**: 1. Focal (promise line) → 2. Supporting (indicator) → 3–5. none (no decision, no action, no peripheral on a zero-decision gate).
- **Screen Value Contract**: primary value = trust in the wait; minimum evidence = promise + liveness; supporting = none; deferred = everything (app chrome); carrier = centered editorial line.
- **Entry/Exit**: system cold start in; `WF-002` (first run) or `WF-005` (returning) out; no back.

## §B. Divergent Composition Concepts

- **Concept-A / centered promise (chosen)**: single column, promise line optical-center, indicator below. Structure: linear editorial, zero navigation, zero input.
- Justification for lack of divergence (Commodity): a launch gate has no meaningful structural alternative — any second concept (progress bar variant, brand-mark variant) differs in styling only, which the divergence quota forbids as a concept. Native convention (promise + indicator) leaves no structural axis to vary.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinctness N/A (single candidate by justification) · neutrality holds (no styling decisions) · EI fidelity holds (`EI-004`: value before any ask — the gate asks nothing) · UC fidelity holds (`UC-011`: handoff to first-run intact). Candidate selection input: Concept-A proceeds.

## §D. Functional Prototype Sprint

- Commodity — prototype skipped with justification: zero interaction (system timer only), no state beyond warming, no gesture, no disclosure. Function Visibility Matrix: `F-001` display promise = `IMMEDIATE` (sole element).
- State sequence: P0 cold start → warming (indicator) → P1 handoff to `WF-002` or `WF-005`. No user trigger exists on the path; no single-pointer equivalent is needed (no gesture).
- Function placement: nothing placed (no controls). Risks: none structural; slow-store stall mitigated by silent retry (FS §7).
- Navigation targets: `WF-002`, `WF-005` (both allocated).

## §E. Prototype Comparison

- Single candidate; no comparison applies. Remove 30%: nothing removable (two elements, both load-bearing). Power User: N/A (no repeated action exists).

## §F. UX Direction Gate

- **Decision: Approve.** Evidence: rationale (§A) + Low-Fi (§C) complete; prototype skippable per Commodity rule with recorded justification; matrices present; stress tests addressed. Laws: Apple HIG (launch screens must not block or advertise) + Doherty Threshold (handoff budgeted, skeleton reserved) + WCAG SC 2.5.5 (no input, no target question). No user override.

## §G. Approved Wireframes

- Screen value sentence: The wait feels trustworthy and brief.
- Primary meaning and action: This app is a private 3-second habit; no action is asked.
- Minimum evidence visible now: promise line + liveness indicator.
- Supporting and deferred information: none now; all app chrome deferred past handoff.
- Dominant information carrier: centered editorial line.
- Grouping map and relationship type: single column (promise above indicator, linear reading relationship, no containers — whitespace grouping only).
- Container inventory with justification: no containers (zero card/surface use justified: a gate with two elements needs no boundaries).
- Open-space role: quiet field isolates the promise from chrome that does not exist yet.
- Overload / long-content strategy: N/A (fixed two-element gate; Dynamic Type growth handled by vertical centering, never by scrolling).
- Empty-state value and next action: N/A (a launch gate has no data to be empty of).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 promise line → #2 indicator → #3 none → #4 none.
- Content Zones Map (A/B/C/D): A Hero Media (promise) · B Key Info (indicator) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  |                  |
  |  promise line    |  [Component:Text Block]
  |  (o) warming     |  [Component:Activity Indicator §12.1]
  |                  |
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Activity Indicator §12.1 (text block is unstyled type, no catalog component).
- Layout variants (≥1 for Medium/Dense): Light screens ship one layout (landscape identical, vertically centered).
- 7 States: First Visit shows promise + indicator; Returning identical (no memory); Error keeps indicator with silent retry (no user copy); Loading IS this screen; Empty N/A (no data); Success = handoff executed; Disabled N/A (no controls to disable).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: VoiceOver exposes one summary element (§1.1); Dynamic Type to 200% re-centers without clipping (§1.2); contrast 4.5:1 text / 3:1 non-text (§1.3); Reduce Motion replaces indicator pulse with static mark (§1.4); touch floor N/A (no tappables) with 44pt ladder noted (§1.8).
- Entry / Exit points: cold start in; `WF-002` / `WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-011` · Source EI `EI-004` · Owner F `F-001` (FR cite back-filled at Stage 6).
- Touch-target row: no tappables; ladder noted (44–48pt quick-ref, 24px minimum) for the record.
- Thumb-zone placement: N/A (no CTA); nothing requires reach.
- Meaning-group cap: 1 group (promise + liveness read as one), within the ~4 cap (Cowan).
- Link/CTA color: none used on this screen; app-wide single link color rule acknowledged (same color, same behavior everywhere).
