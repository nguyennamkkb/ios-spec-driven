# WF-011 Insights — wireframe (mirrors `feature-screens/FS-011-insights.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Insights & Correlations · **Owner FS**: `FS-011` · **Source UC**: `UC-007`, `UC-008` · **Source EI**: `EI-003` · **Owner F**: `F-023`, `F-024`
- **Archetype**: Discovery · **Density**: Medium (4 zones used)
- **First Glance (structural)**: the letter shelf dominates; correlation rack and vessel support. Wireframe interpretation: shelf-first feed — earned sequence on top, depth below, countdown only while locked.
- **Scan Trace**: 1. Focal (newest letter) → 2. Supporting (shelf order + dates) → 3. Decision (read vs drill vs unlock more) → 4. Primary action (letter open) → 5. Peripheral (tabs, locked previews).
- **Screen Value Contract**: primary value = the earned reward read; minimum evidence = newest letter masthead; supporting = rack + vessel; deferred = signal detail, paywall; carrier = letter sequence.
- **Entry/Exit**: tab Insights in; `WF-005` teaser / `WF-019` tour in (param: letter); `WF-012` drill, `WF-008` evidence-date, `WF-018` locked-preview out; tab root.

## §B. Divergent Composition Concepts

- **Concept-A / shelf-first feed (chosen)**: dated letters newest-first, rack below, vessel only while locked. Axes: composition feed; hierarchy earned-first; carrier letters; pacing progressive (free letter proves, depth follows).
- **Concept-B / dashboard tiles**: letters, correlations, vessel, streak as equal tiles. Axes: composition grid; hierarchy flat; carrier tiles.
- **Concept-C / single-letter focus**: newest letter full-screen with archive behind a control. Axes: composition immersive; hierarchy one-thing; disclosure gated.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-003` earned reward, never interruption) · UC fidelity (`UC-007` free letter + countdown; `UC-008` rack with locked previews).
- Concept-B checked; fidelity risk: tiles let upsell match the reward's weight (hierarchy failure).
- Concept-C checked; fidelity risk: archive behind a control hides the shelf accumulation story (weaker earned-sequence reading).
- Candidate selection input: A and B advance (top 2); C archived (accumulation hidden).

## §D. Functional Prototype Sprint

- Candidates: Concept-A (shelf) and Concept-B (tiles).
- Function Visibility Matrix: `F-023` read letter = `IMMEDIATE` (newest); older letters = `CONTEXTUAL`; `F-024` correlation = `PROGRESSIVE` (after free proof); vessel = `CONTEXTUAL` (while locked).
- State sequence: P0 shelf with newest letter → P1 read in place (expand) → P2 drill to `WF-012` or unlock via `WF-018`. Locked users: P0 vessel + first-letter countdown → P1 log via `WF-005`.
- Task path: tap letter (1 tap); tap rack card (1 tap); no gestures. Dead ends: none (locked previews route to paywall, never dead taps).
- Function placement: letters always visible; rack progressive; vessel contextual (removed on unlock).
- Risks: A — shelf staleness between letters (mitigated: vessel/countdown keeps progress visible); B — upsell equivalence (mitigated: none found — reason B loses).
- Navigation targets: `WF-005`, `WF-008`, `WF-012`, `WF-018` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = earned sequence reads as accumulation; weakness = none structural.
- Concept-B: strengths = dense overview; weakness = reward/upsell equivalence violates `EI-003`.
- Remove 30%: removing older-letter excerpts (mastheads only) sharpens the shelf — adopted; removing locked previews regresses Premium discovery — kept subordinate.
- Power User: letter archive stays one scroll; rack drill stays 1 tap.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (3) + prototypes (2) + matrices + stress tests. Laws: Hick's law (one newest letter, archive ordered) + Gestalt common-region (shelf vs rack separation) + ethical-retention screen (no false-hierarchy: locked previews marked, never masquerading) + WCAG SC 2.5.5 (44pt+ rows). No user override.

## §G. Approved Wireframes

- Screen value sentence: What your logging earned, newest first, depth below.
- Primary meaning and action: Read your letter; drill where curious.
- Minimum evidence visible now: newest letter masthead (dominant mood + signal).
- Supporting and deferred information: rack + vessel support; signal detail and paywall deferred to drill/unlock.
- Dominant information carrier: letter sequence.
- Grouping map and relationship type: shelf over rack — letters (reward) above correlations (depth) above vessel (countdown, conditional); reward-earns-depth relationship.
- Container inventory with justification: letter rows use list-row dividers, not cards (sequence grouping justified: dividers preserve the shelf reading; cards would fragment it into tiles).
- Open-space role: shelf breathing room lets each letter read as an arrival, not a feed item.
- Overload / long-content strategy: archive scrolls with masthead-only density past 8 letters; AX5 holds single column.
- Empty-state value and next action: progress-without-letter renders vessel + logging CTA; zero-history defers to `WF-013`.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 newest letter → #2 shelf order → #3 rack → #4 vessel/tabs.
- Content Zones Map (A/B/C/D): A Hero/Featured (newest letter) · B Main Feed/Grid (shelf) · C Discovery Sections (rack + vessel) · D Navigation + Tab Bar.
- ASCII layout with component references:
  ```
  +------------------+
  | newest letter    |  [Component:Letter Row]
  | older letter     |  [Component:List Row §7.1]
  | correlation rack |  [Component:Card Row §4.1]
  | vessel countdown |  [Component:Progress Ring §12.3]
  | [ Tab Bar      ] |  [Component:Tab Bar §2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Standard Card §4.1 (rack) · Progress Ring §12.3 (vessel) · Tab Bar §2.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + archive-dense (mastheads only past 8) + AX5.
- 7 States: First Visit shows shelf with newest letter open-worthy (never auto-expanded); Returning restores shelf position; Error keeps last shelf with inline retry; Loading shows skeleton letters; Empty shows vessel + CTA (zero-history → `WF-013`); Success = letter read / drill opened; Disabled = locked previews marked (informative, not disabled controls — denial never disables reading).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: letters announced with date + dominant mood, rack cards labeled with lock state (§1.1); Dynamic Type to 200% single column (§1.2); contrast 4.5:1, locked marks paired with text (§1.3); rows 56pt/44pt+ (§1.8).
- Entry / Exit points: tab/`WF-005`/`WF-019` in; `WF-012`/`WF-008`/`WF-018`/tabs out (matches FS §2).
- Cross-references: Source UC `UC-007`, `UC-008` · Source EI `EI-003` · Owner F `F-023`, `F-024` (FR cite back-filled at Stage 6).
- Touch-target row: letter rows 56pt; rack cards 44pt+; vessel CTA 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: newest letter top (reading) with drill actions reachable; vessel CTA above tab bar in reach.
- Meaning-group cap: 3 groups (reward, depth, countdown), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on drill/unlock paths only (navigation behavior); letters use row selection, never link color.
