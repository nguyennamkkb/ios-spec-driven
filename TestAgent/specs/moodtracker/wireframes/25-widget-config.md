# WF-025 Widget Config — wireframe (mirrors `feature-screens/FS-025-widget-config.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Integrations & Widgets · **Owner FS**: `FS-025` · **Source UC**: `UC-014` · **Source EI**: `EI-001` · **Owner F**: `F-053`, `F-054`
- **Archetype**: Discovery · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the size gallery with live user-state previews dominates; content choice and entitlement marks support. Wireframe interpretation: home-screen fitting room — see your state in each size before installing.
- **Scan Trace**: 1. Focal (gallery previews) → 2. Supporting (content options + marks) → 3. Decision (confirm vs paywall vs back) → 4. Primary action (confirm) → 5. Peripheral (current choice state).
- **Screen Value Contract**: primary value = a widget chosen with spatial evidence; minimum evidence = live streak+stamp preview per size; supporting = content choice; deferred = the installed widget (OS-owned); carrier = gallery.
- **Entry/Exit**: `WF-016` widget row / gallery deep link in (param: size); `WF-016` on done; `WF-018` on locked size.

## §B. Divergent Composition Concepts

- **Concept-A / live gallery (chosen)**: size previews with user data, content choice, per-size marks, pinned confirm. Axes: composition spatial-evidence grid; hierarchy proof-first; carrier live preview; mental model showroom.
- **Concept-B / name list**: widget names in rows with checkmark + confirm, no preview. Axes: composition list; hierarchy name-first; carrier labels.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-001` capture-outside-the-app proven per size) · UC fidelity (`UC-014` sizes + content + one-free/unlimited-Premium rule).
- Concept-B checked; fidelity risk: blind spatial choices get removed within a day (evidence failure — names cannot carry home-screen decisions).
- Candidate selection input: Concept-A advances (winner; gallery interaction is browse-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, browse-then-instruct interaction).
- Function Visibility Matrix: `F-053` preview = `IMMEDIATE` (gallery); `F-054` confirm = `CONTEXTUAL` (post-preview).
- State sequence: P0 gallery with live previews → P1 size + content choice → P2 confirm (instructs gallery) or locked → `WF-018` (choice preserved).
- Task path: tap size → tap content → tap confirm (3 taps). No gestures. Dead ends: none (locked sizes route, never dead taps).
- Function placement: gallery always visible; content contextual on size; confirm pinned.
- Risks: preview staleness vs installed widget (mitigated: previews render from the same store snapshot); gallery-hand-off confusion (mitigated: confirm states the next step plainly).
- Navigation targets: `WF-016`, `WF-018` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = spatial evidence, honest entitlement; weakness = none structural.
- Remove 30%: removing content choice (size-only) regresses behavior control — kept; removing per-size marks regresses the one-free rule — kept.
- Power User: widget changes stay 3 taps; no burial.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (sizes browsable, commitment staged) + Gestalt similarity (previews share layout for fair comparison) + Fitts's law (confirm pinned at thumb). No user override.

## §G. Approved Wireframes

- Screen value sentence: Know exactly what lands on your home screen before it does.
- Primary meaning and action: Preview each size with your state; confirm or compare Premium.
- Minimum evidence visible now: live preview per size.
- Supporting and deferred information: content choice + marks support; installation deferred to the OS gallery.
- Dominant information carrier: gallery.
- Grouping map and relationship type: showroom grid — sizes (options) with content (behavior) and marks (entitlement) above confirm (instruction); evidence-precedes-instruction relationship.
- Container inventory with justification: preview cells use bounded frames (spatial-evidence boundary: each preview must read as one home-screen sample); no outer cards.
- Open-space role: cell gutters keep sizes comparable without merging.
- Overload / long-content strategy: gallery scrolls; content + confirm fixed; AX5 holds single column.
- Empty-state value and next action: N/A (fixed size inventory; zero-streak previews show honestly).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 gallery → #2 content choice → #3 marks → #4 confirm.
- Content Zones Map (A/B/C/D): A Hero/Featured (gallery lead) · B Main Feed/Grid (size cells) · C Discovery Sections (marks) · D Navigation (back).
- ASCII layout with component references:
  ```
  +------------------+
  | [size][size]     |  [Component:Preview Cell]
  | content options  |  [Component:Radio Group §9.3]
  | [ Confirm      ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Radio §9.3 (content) · Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Medium ships 2-column + AX5 single-column.
- 7 States: First Visit shows gallery with current choice marked; Returning shows applied state; Error keeps previous choice with inline retry; Loading N/A (bundled render); Empty N/A (fixed inventory); Success = gallery instructed + toast; Disabled N/A (locked sizes route to paywall, never disabled controls).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: cells announced with size + content + entitlement (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); cells 44pt+, confirm 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-016`/gallery-link in; `WF-016`/`WF-018` out (matches FS §2).
- Cross-references: Source UC `UC-014` · Source EI `EI-001` · Owner F `F-053`, `F-054` (FR cite back-filled at Stage 6).
- Touch-target row: cells 44pt+; options 48pt; confirm 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: confirm pinned lower-middle thumb reach; gallery scrolls above.
- Meaning-group cap: 3 groups (options, behavior, instruction), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on confirm only (instruction behavior); marks use entitlement treatment, never link color.
