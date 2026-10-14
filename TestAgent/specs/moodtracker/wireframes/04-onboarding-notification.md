# WF-004 Onboarding Notification — wireframe (mirrors `feature-screens/FS-004-onboarding-notification.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Onboarding · **Owner FS**: `FS-004` · **Source UC**: `UC-011`, `UC-010` · **Source EI**: `EI-004` · **Owner F**: `F-006`, `F-007`
- **Archetype**: Action · **Density**: Light (2 zones used)
- **First Glance (structural)**: the timing rationale dominates; Allow and Not-now share the decision band equally. Wireframe interpretation: reason-first stack with a symmetric decision pair (no dark-pattern focus trap).
- **Scan Trace**: 1. Focal (rationale line) → 2. Supporting (none — rationale is self-contained) → 3. Decision (Allow vs Not-now) → 4. Primary action (Allow, equal weight) → 5. Peripheral (none).
- **Screen Value Contract**: primary value = an informed permission decision; minimum evidence = the one-line why; supporting = both choices equally; deferred = schedule tuning (belongs to Reminder Config); carrier = rationale line.
- **Entry/Exit**: `WF-003` seal in; `WF-005` out on either choice; no back.

## §B. Divergent Composition Concepts

- **Concept-A / reason-first symmetric pair (chosen)**: rationale line hero, Allow + Not-now stacked equal weight. Structure: linear reason-then-decision, zero hierarchy tricks.
- Justification for lack of divergence (Commodity): a two-choice permission prompt has no meaningful structural alternative — variants (side-by-side buttons, Allow-only with dismiss) differ in ethics or styling, not structure; native convention plus the equal-weight ethics rule fixes the composition.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinctness N/A (single candidate by justification) · neutrality holds · EI fidelity (`EI-004`: ask arrives post-value with its reason stated) · UC fidelity (`UC-011`: post-seal timing; `UC-010`: local-reminder scope honest). Candidate selection input: Concept-A proceeds.

## §D. Functional Prototype Sprint

- Commodity — prototype skipped with justification: two local actions, no state, no gesture, no disclosure. Function Visibility Matrix: `F-006` Allow = `CONTEXTUAL`; `F-007` defer = `SECONDARY`.
- State sequence: P0 rationale + pair → P1 Allow → OS prompt → `WF-005`, or P1 Not-now → `WF-005`. Denial resolves to the defer path (no error branch).
- Task path: 1 tap to either outcome; no gestures. Dead ends: none (denial is a valid outcome, not a failure).
- Function placement: both visible (decision screen). Risks: none structural; reflex-denial mitigated by the rationale line (FS evidence).
- Navigation targets: `WF-005` (allocated).

## §E. Prototype Comparison

- Single candidate. Remove 30%: removing the rationale line regresses opt-in (the lever UC-010 depends on) — rejected. Power User: N/A (one-visit prompt).

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi + Commodity justification + matrices. Laws: Apple HIG (request permission with purpose, after value) + Hick's law (binary choice) + ethical-retention screen (no nagging/false-hierarchy — equal-weight pair). No user override.

## §G. Approved Wireframes

- Screen value sentence: An informed yes or a guilt-free later.
- Primary meaning and action: One quiet nudge keeps the reel complete; allow it or defer.
- Minimum evidence visible now: the one-line timing rationale.
- Supporting and deferred information: both choices support; schedule tuning deferred to Reminder Config.
- Dominant information carrier: rationale line.
- Grouping map and relationship type: vertical stack — rationale (reason) above decision pair (choice); reason-enables-choice relationship.
- Container inventory with justification: no containers (whitespace grouping justified: reason plus two stacked controls need no boundaries).
- Open-space role: separation keeps the rationale readable before the decision.
- Overload / long-content strategy: fixed content, no-scroll contract; AX5 wraps rationale to two lines max.
- Empty-state value and next action: N/A (decision screens have no data).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 rationale → #2 Allow → #3 Not-now → #4 none.
- Content Zones Map (A/B/C/D): A Context (rationale) · B Input + CTA (decision pair) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | rationale line   |  [Component:Text Block]
  | [ Allow        ] |  [Component:Primary Button §3.1]
  | [ Not now      ] |  [Component:Secondary Button §3.2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Secondary Button §3.2.
- Layout variants (≥1 for Medium/Dense): Light screens ship one layout (identical landscape).
- 7 States: First Visit shows rationale + pair; Returning N/A (re-entry from Settings shows the same content — treated as the same state, not a new visit); Error N/A (denial resolves to defer, never an error); Loading N/A (no data); Empty N/A (decision screen); Success = choice recorded → `WF-005`; Disabled N/A (both choices always available).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: VoiceOver order rationale → Allow → Not-now (§1.1); Dynamic Type to 200% without clipping (§1.2); contrast 4.5:1 (§1.3); both controls 52pt stacked in thumb reach (§1.8).
- Entry / Exit points: `WF-003` in; `WF-005` out (matches FS §2).
- Cross-references: Source UC `UC-011`, `UC-010` · Source EI `EI-004` · Owner F `F-006`, `F-007` (FR cite back-filled at Stage 6).
- Touch-target row: Allow 52pt; Not-now 52pt; gaps 8pt+ (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: both controls stacked in lower-middle thumb reach, Allow first.
- Meaning-group cap: 2 groups (reason, decision), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on Allow only (commitment behavior); Not-now uses the secondary treatment, never link color.
