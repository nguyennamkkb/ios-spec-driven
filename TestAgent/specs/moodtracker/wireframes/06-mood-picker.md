# WF-006 Mood Picker — wireframe (mirrors `feature-screens/FS-006-mood-picker.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Logging Core · **Owner FS**: `FS-006` · **Source UC**: `UC-001`, `UC-002`, `UC-003` · **Source EI**: `EI-001` · **Owner F**: `F-009`, `F-010`, `F-061`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the mood+intensity selector dominates; tags support; confirm pins the commitment. Wireframe interpretation: selector-first surface with a pinned live-summary bar.
- **Scan Trace**: 1. Focal (anchors) → 2. Supporting (intensity inline + tags) → 3. Decision (seal vs abandon) → 4. Primary action (confirm) → 5. Peripheral (close).
- **Screen Value Contract**: primary value = expressive capture without paperwork; minimum evidence = live summary of picks; supporting = tag cluster; deferred = note (own surface), history; carrier = selector grid.
- **Entry/Exit**: `WF-005`/`WF-008`/`WF-026` in (param: date); back sealed/cancelled; note via `WF-007` post-seal.

## §B. Divergent Composition Concepts

- **Concept-A / selector-first pinned confirm (chosen)**: anchors + inline intensity, tags below, confirm bar pinned with live summary. Axes: composition vertical stack; hierarchy selector-first; disclosure progressive (tags after mood); carrier live summary.
- **Concept-B / sectioned form**: labeled sections (Mood / Intensity / Tags) with a scrolling canvas and inline save. Axes: composition sectioned form; hierarchy even; mental model paperwork; disclosure simultaneous.
- **Concept-C / stepped wizard**: three stepped pages with progress dots and per-step continue. Axes: navigation stepped; pacing gated; hierarchy one-thing-at-a-time strict.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-001` capture dominates) · UC fidelity (`UC-002` 8 anchors + secondaries; `UC-003` tag cluster; `UC-001` seal path).
- Concept-B checked; fidelity risk: form reading inflates perceived cost (weaker `UC-001`).
- Concept-C checked; fidelity risk: stepped gating adds taps to enrichment (weaker `UC-001`).
- Candidate selection input: A and B advance (top 2); C archived (tap cost).

## §D. Functional Prototype Sprint

- Candidates: Concept-A (pinned) and Concept-B (form).
- Function Visibility Matrix: `F-009` compose = `IMMEDIATE` (anchors); tags = `CONTEXTUAL`; `F-010` seal = `CONTEXTUAL` (after mood); `F-061` abandon = `SECONDARY`.
- State sequence: P0 selector live (confirm disabled) → P1 picks accumulate (summary updates) → P2 seal → host surface sealed, or abandon → host unchanged.
- Task path: tap anchor → adjust intensity/tags → tap confirm (2–4 taps); close anytime (1 tap). No gestures. Dead ends: none (disabled confirm explains via summary, never silent).
- Function placement: selector always visible; tags contextual below; confirm pinned.
- Risks: A — tags below the fold on small screens (mitigated: summary proves nothing lost); B — form fatigue (mitigated: none found — reason B loses).
- Navigation targets: `WF-005`, `WF-007`, `WF-008` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = selector dominance, pinned commitment, live summary; weakness = tags need a scroll hint on compact screens.
- Concept-B: strengths = everything visible; weakness = paperwork reading, confirm scrolls away.
- Remove 30%: removing per-tag icons (text chips only) improves scan with zero function cost — adopted; removing the live summary regresses trust — kept.
- Power User: expressive loggers repeat this surface daily; pinned confirm + retained tag defaults keep it at 2 taps.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (3) + prototypes (2) + matrices + stress tests. Laws: Hick's law (selector-first, one decision at a time) + Fitts's law (pinned confirm at thumb) + Gestalt proximity (intensity grouped with mood it qualifies) + WCAG SC 2.5.5 (44pt options). No user override.

## §G. Approved Wireframes

- Screen value sentence: Expressive capture that reads as one decision, not five.
- Primary meaning and action: Pick mood, grade it, tag it, seal it.
- Minimum evidence visible now: live summary of current picks beside confirm.
- Supporting and deferred information: tag cluster supports; note and history deferred to their surfaces.
- Dominant information carrier: selector grid with inline intensity.
- Grouping map and relationship type: stack — selector (choice) above tags (explanation) above confirm (commitment); explanation-qualifies-choice relationship.
- Container inventory with justification: no cards (whitespace grouping justified: choice/explanation/commitment read as one flow; containers would fragment it).
- Open-space role: separation stages the decision (choose → explain → commit).
- Overload / long-content strategy: tags wrap with scroll hint on compact; AX5 scrolls tags region only (selector + confirm fixed).
- Empty-state value and next action: N/A (option inventory always present).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 selector → #2 live summary + confirm → #3 tags → #4 close.
- Content Zones Map (A/B/C/D): A Context (date + entry target) · B Input + CTA (selector/confirm) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | date + target    |  [Component:Text Block]
  | [a][a][a][a]     |  [Component:Option Grid]
  | intensity 1-5    |  [Component:Segmented Control]
  | [tag][tag][tag]  |  [Component:Tag/Chip §10.3]
  | summary+Confirm  |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Tag/Chip §10.3.
- Layout variants (≥1 for Medium/Dense): Medium ships compact (2×4 anchors) + AX5 (tags region scrolls, selector + confirm fixed).
- 7 States: First Visit shows unselected selector with confirm disabled + guidance pulse; Returning shows retained tag defaults with fresh mood; Error shows inline retry on confirm with picks kept; Loading N/A (bundled options); Empty N/A (fixed inventory); Success = sealed → host surface; Disabled = confirm disabled until mood chosen (guidance, never silent).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: options labeled with name + selected state, summary announced on change (§1.1); Dynamic Type to 200% with tags scroll, no clipping (§1.2); contrast 4.5:1 text, 3:1 selection cue paired with label (§1.3); options 44pt, confirm 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-005`/`WF-008`/`WF-026` in; host + `WF-007` out (matches FS §2).
- Cross-references: Source UC `UC-001`, `UC-002`, `UC-003` · Source EI `EI-001` · Owner F `F-009`, `F-010`, `F-061` (FR cite back-filled at Stage 6).
- Touch-target row: anchors/steps/chips 44pt; confirm 52pt; close 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: confirm pinned lower-middle thumb reach; selector centered in thumb arc.
- Meaning-group cap: 3 groups (choice, explanation, commitment), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on confirm only (commitment behavior); chips use selection cues, never link color.
