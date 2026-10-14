# WF-021 Theme Picker — wireframe (mirrors `feature-screens/FS-021-theme-picker.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Settings & Data · **Owner FS**: `FS-021` · **Source UC**: `UC-016`, `UC-015` · **Source EI**: `EI-007` · **Owner F**: `F-045`, `F-046`
- **Archetype**: Discovery · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the theme gallery with live user-data previews dominates; entitlement marks and apply bar support. Wireframe interpretation: try-with-yours browsing — every option proven on the user's own reel before commitment.
- **Scan Trace**: 1. Focal (gallery previews) → 2. Supporting (entitlement marks) → 3. Decision (apply vs paywall vs back) → 4. Primary action (apply) → 5. Peripheral (current-theme state).
- **Screen Value Contract**: primary value = taste decided with evidence; minimum evidence = your-data preview per theme; supporting = entitlement marks; deferred = the applied theme (lives everywhere); carrier = gallery.
- **Entry/Exit**: `WF-016` theme row / `WF-019` unlock row in; `WF-016` on done; `WF-018` on locked-theme tap.

## §B. Divergent Composition Concepts

- **Concept-A / live-preview gallery (chosen)**: user-data previews per theme, per-cell entitlement marks, pinned apply. Axes: composition evidence-grid; hierarchy proof-first; carrier live preview; mental model dressing-room.
- **Concept-B / name-list dropdown**: theme names in rows, apply on selection, no preview. Axes: composition list; hierarchy name-first; carrier labels.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-007` locked themes as value comparison with live proof) · UC fidelity (`UC-016` theme setting; `UC-015` premium gate with paywall path).
- Concept-B checked; fidelity risk: blind taste decisions produce regret-applies (evidence failure — names cannot carry visual decisions).
- Candidate selection input: Concept-A advances (winner; gallery interaction is browse-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, browse-then-commit interaction).
- Function Visibility Matrix: `F-045` preview = `IMMEDIATE` (gallery); `F-046` apply = `CONTEXTUAL` (post-preview).
- State sequence: P0 gallery with live previews → P1 preview select → P2 apply (theme live) or locked → `WF-018` (choice preserved).
- Task path: tap theme → tap apply (2 taps). No gestures. Dead ends: none (locked cells route, never dead taps).
- Function placement: gallery always visible; apply contextual; marks persistent per cell.
- Risks: preview cost on old devices (mitigated: static previews, no live re-render loop); entitlement confusion (mitigated: per-cell marks + paywall framing).
- Navigation targets: `WF-016`, `WF-018` (both allocated).

## §E. Prototype Comparison

- Concept-A: strengths = evidence-led taste, honest entitlement; weakness = none structural.
- Remove 30%: removing per-theme previews regresses the whole surface to names — refused (load-bearing); removing current-theme state regresses orientation — kept subordinate.
- Power User: theme switching stays 2 taps; no burial.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (gallery browsable, commitment staged) + Gestalt similarity (previews share layout so themes compare fairly) + Jakob's law (gallery picking is the platform convention). No user override.

## §G. Approved Wireframes

- Screen value sentence: See your reel in every theme before choosing one.
- Primary meaning and action: Browse with your data; apply or compare Premium.
- Minimum evidence visible now: live user-data preview per theme.
- Supporting and deferred information: entitlement marks support; the applied theme deferred to the whole app.
- Dominant information carrier: gallery.
- Grouping map and relationship type: dressing-room grid — gallery (options) with per-cell marks (entitlement) above apply (commitment); proof-precedes-commitment relationship.
- Container inventory with justification: preview cells use bounded frames (evidence-boundary justification: each preview must read as one theme sample); no outer cards.
- Open-space role: cell gutters keep themes comparable without merging.
- Overload / long-content strategy: gallery scrolls; apply bar fixed; AX5 holds single column.
- Empty-state value and next action: N/A (fixed theme inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 gallery → #2 marks → #3 apply → #4 current state.
- Content Zones Map (A/B/C/D): A Hero/Featured (gallery lead) · B Main Feed/Grid (theme cells) · C Discovery Sections (locked marks) · D Navigation (back).
- ASCII layout with component references:
  ```
  +------------------+
  | [theme][theme]   |  [Component:Preview Cell]
  | [theme][theme]   |
  | [ Apply        ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Medium ships 2-column + AX5 single-column.
- 7 States: First Visit shows gallery with current theme marked; Returning shows applied state; Error keeps previous theme with inline retry; Loading N/A (bundled render); Empty N/A (fixed inventory); Success = theme live + toast; Disabled N/A (locked cells route to paywall, never disabled controls).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: cells announced with theme name + entitlement + preview summary (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1, marks paired with text (§1.3); cells 44pt+, apply 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-016`/`WF-019` in; `WF-016`/`WF-018` out (matches FS §2).
- Cross-references: Source UC `UC-016`, `UC-015` · Source EI `EI-007` · Owner F `F-045`, `F-046` (FR cite back-filled at Stage 6).
- Touch-target row: cells 44pt+; apply 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: apply pinned lower-middle thumb reach; gallery scrolls above.
- Meaning-group cap: 3 groups (options, entitlement, commitment), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on apply only (commitment behavior); marks use entitlement treatment, never link color.
