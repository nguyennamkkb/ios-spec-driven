# WF-022 Language Picker — wireframe (mirrors `feature-screens/FS-022-language-picker.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Settings & Data · **Owner FS**: `FS-022` · **Source UC**: `UC-016`, `UC-015` · **Source EI**: `EI-005` · **Owner F**: `F-047`, `F-048`
- **Archetype**: Management · **Density**: Medium (2 zones used)
- **First Glance (structural)**: the vocabulary preview dominates; locale list and apply bar support. Wireframe interpretation: belonging-proof browsing — hear your words in each locale before switching.
- **Scan Trace**: 1. Focal (anchors in previewed locale) → 2. Supporting (locale list) → 3. Decision (apply vs back) → 4. Primary action (apply) → 5. Peripheral (current-locale state).
- **Screen Value Contract**: primary value = belonging verified before switching; minimum evidence = 8 anchors in the previewed locale; supporting = native names; deferred = the applied locale; carrier = vocabulary preview.
- **Entry/Exit**: `WF-016` language row in; `WF-016` on apply with locale live.

## §B. Divergent Composition Concepts

- **Concept-A / preview-led list (chosen)**: locale rows with a live anchors preview pane and pinned apply. Axes: composition evidence-list; hierarchy proof-first; carrier translated vocabulary; mental model fitting-room.
- **Concept-B / system-style language list**: locale names only, checkmark selection, instant apply. Axes: composition settings-native; hierarchy name-first; carrier labels.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on carrier axis · neutral · EI fidelity (`EI-005` belonging felt on-device before explanation) · UC fidelity (`UC-016` locale setting; `UC-015 (loc)` launch-locale promise).
- Concept-B checked; fidelity risk: names-only selection strands users in unreadable locales with no preview evidence (belonging failure).
- Candidate selection input: Concept-A advances (winner; preview interaction is browse-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, preview-then-commit interaction).
- Function Visibility Matrix: `F-047` preview = `IMMEDIATE` (anchors); `F-048` apply = `CONTEXTUAL` (post-preview).
- State sequence: P0 list + current-locale anchors → P1 preview locale (anchors re-render, nothing applied) → P2 apply (whole app re-renders).
- Task path: tap locale → tap apply (2 taps). No gestures. Dead ends: none.
- Function placement: list always visible; preview contextual on selection; apply pinned.
- Risks: unreadable-locale stranding (mitigated: preview-before-apply + native names + back always available); RTL mirroring ( Persian/Arabic out of launch scope — recorded, not designed).
- Navigation targets: `WF-016` (allocated).

## §E. Prototype Comparison

- Concept-A: strengths = belonging evidence, safe switching; weakness = none structural.
- Remove 30%: removing the preview regresses the surface to names — refused (load-bearing); removing native names regresses identification — kept.
- Power User: locale switching stays 2 taps; no burial.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (5 locales, preview-staged commitment) + Jakob's law (list picking convention) + WCAG SC 3.2.4 (consistent identification via native names). No user override.

## §G. Approved Wireframes

- Screen value sentence: Hear your words in each language before living in one.
- Primary meaning and action: Preview the anchors; apply the locale that feels native.
- Minimum evidence visible now: 8 anchors in the previewed locale.
- Supporting and deferred information: native names support; the applied locale deferred to the whole app.
- Dominant information carrier: vocabulary preview.
- Grouping map and relationship type: fitting-room list — locales (options) above preview (proof) above apply (commitment); proof-precedes-commitment relationship.
- Container inventory with justification: rows use dividers (sequence grouping justified: locales compare as a list; preview uses a bounded frame as evidence boundary).
- Open-space role: preview isolation guarantees belonging-first reading.
- Overload / long-content strategy: list scrolls; preview + apply fixed; AX5 holds single column.
- Empty-state value and next action: N/A (fixed locale inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 preview → #2 list → #3 apply → #4 current state.
- Content Zones Map (A/B/C/D): A — · B Actionable List (locales + preview) · C — · D Navigation (back).
- ASCII layout with component references:
  ```
  +------------------+
  | locale row       |  [Component:List Row §7.1]
  | locale row       |
  | anchors preview  |  [Component:Preview Pane]
  | [ Apply        ] |  [Component:Primary Button §3.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Primary Button §3.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (preview fixed, list scrolls).
- 7 States: First Visit shows list with current-locale anchors; Returning shows applied state; Error keeps previous locale with inline retry; Loading N/A (bundled render); Empty N/A (fixed inventory); Success = locale live + toast; Disabled N/A (no gating).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: locales announced with native name + preview summary; preview anchors readable in the previewed locale (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); rows 48pt, apply 52pt thumb zone (§1.8).
- Entry / Exit points: `WF-016` in; `WF-016` out (matches FS §2).
- Cross-references: Source UC `UC-016`, `UC-015` · Source EI `EI-005` · Owner F `F-047`, `F-048` (FR cite back-filled at Stage 6).
- Touch-target row: rows 48pt; apply 52pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: apply pinned lower-middle thumb reach; list scrolls above.
- Meaning-group cap: 3 groups (options, proof, commitment), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on apply only (commitment behavior); rows use chevrons, never link color.
