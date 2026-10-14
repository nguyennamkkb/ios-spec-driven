# WF-017 Data Management — wireframe (mirrors `feature-screens/FS-017-data-management.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Settings & Data · **Owner FS**: `FS-017` · **Source UC**: `UC-016` · **Source EI**: `EI-005` · **Owner F**: `F-036`, `F-037`
- **Archetype**: Management · **Density**: Medium (2 zones used)
- **First Glance (structural)**: the storage readout dominates; portability supports; erasure stays last and quiet. Wireframe interpretation: descent layout — extent first, take second, destroy last with distance.
- **Scan Trace**: 1. Focal (readout) → 2. Supporting (export paths) → 3. Decision (take vs destroy) → 4. Primary action (export; erasure gated by token) → 5. Peripheral (back/done).
- **Screen Value Contract**: primary value = informed data sovereignty; minimum evidence = exact size + count; supporting = portability paths; deferred = share targets; carrier = readout.
- **Entry/Exit**: `WF-016` data row / `WF-014` full-range in; share sheet on export; first-run reset after confirmed wipe.

## §B. Divergent Composition Concepts

- **Concept-A / descent layout (chosen)**: readout → portability → separated erasure with token gate. Axes: composition gravity-ordered; hierarchy extent-first; disclosure staged (token step appears only inside erasure); mental model vault-ledger.
- **Concept-B / symmetric danger-utility pair**: export and delete as equal sibling buttons under the readout. Axes: composition balanced; hierarchy flat; carrier paired actions.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on hierarchy axis · neutral · EI fidelity (`EI-005` control felt as safe — destruction visibly harder than portability) · UC fidelity (`UC-016` ≤3-tap delete with token + on-device export).
- Concept-B checked; fidelity risk: symmetry equates destruction with portability and enables single-tap catastrophe (safety failure, not taste).
- Candidate selection input: Concept-A advances (winner; token-gated interaction justifies a single prototype); B archived (safety).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, token-gated destructive interaction).
- Function Visibility Matrix: `F-036` export = `CONTEXTUAL` (after extent known); `F-037` erase = `SECONDARY` staged to `RARE`-gated (token step `PROGRESSIVE` inside the flow).
- State sequence: P0 readout + paths → P1 export (progress + cancel → share) or erasure descent (entry → token → confirm) → P2 wiped reset or intact-with-retry.
- Task path: export 2 taps; erasure tap + token + confirm (deliberate friction by design). No gestures. Dead ends: none (mismatch corrects inline; wipe failure keeps store intact).
- Function placement: readout always visible; export contextual; erasure quarantined with staged disclosure.
- Risks: token-entry friction complaints (accepted: friction IS the safety feature); half-wipe fear (mitigated: atomic transactions + intact-verified messaging).
- Navigation targets: `WF-016` (allocated; share sheet + first-run reset are external).

## §E. Prototype Comparison

- Concept-A: strengths = reversibility encoded in layout, token gate explicit; weakness = none structural.
- Remove 30%: removing the token step would halve safety for zero task gain — rejected (the one removal the stress test refuses); removing the size readout would blind the decision — kept.
- Power User: N/A (rare, deliberate surface by design).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Fitts's law inverted deliberately for danger (distance + staged friction per Microsoft dangerous-control guidance) + Hick's law (one safe path prominent) + WCAG SC 3.3.4 (token confirm for irreversible action) + Doherty Threshold (wipe reserves progress state). No user override.

## §G. Approved Wireframes

- Screen value sentence: Know what's here; take it easily; destroy it deliberately.
- Primary meaning and action: Exact extent first — then portability or token-gated erasure.
- Minimum evidence visible now: storage readout (size + count + sync state).
- Supporting and deferred information: export paths support; share targets deferred to the OS sheet.
- Dominant information carrier: readout.
- Grouping map and relationship type: descent — readout (extent) above portability (take) above quarantined erasure (destroy); friction-grows-with-irreversibility relationship.
- Container inventory with justification: no cards (separation distance, not containers, quarantines erasure — a danger container would draw the eye toward what must stay quiet).
- Open-space role: quarantine distance around erasure is the safety mechanism made spatial.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps readout without clipping.
- Empty-state value and next action: zero entries → readout at zero, export disabled, logging CTA; erasure hidden (nothing to destroy).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 readout → #2 export → #3 erasure entry → #4 done.
- Content Zones Map (A/B/C/D): A — · B Actionable List (readout/export/erasure) · C — · D Navigation (back).
- ASCII layout with component references:
  ```
  +------------------+
  | size + count     |  [Component:Text Block]
  | [ Export       ] |  [Component:Secondary Button §3.2]
  |                  |
  | [ Erase all... ] |  [Component:Destructive Button §3.3]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Secondary Button §3.2 · Destructive Button §3.3 (token + confirm pattern).
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (single column held, quarantine distance preserved).
- 7 States: First Visit shows full trust room; Returning shows updated readout; Error keeps all data with inline retry (atomicity verified before reporting); Loading shows export/wipe progress with cancel; Empty shows zero readout + CTA with erasure hidden; Success = exported / wiped-to-reset; Disabled = export disabled at zero entries (explained); erasure armed only after token match.
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: readout announced with exact numbers; token field labeled with error announcements (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1, destructive cue paired with label (§1.3); export 48pt, erasure 48pt quarantined (§1.8).
- Entry / Exit points: `WF-016`/`WF-014` in; share/reset/host out (matches FS §2).
- Cross-references: Source UC `UC-016` · Source EI `EI-005` · Owner F `F-036`, `F-037` (FR cite back-filled at Stage 6).
- Touch-target row: export/erasure 48pt; token field 48pt; done 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: export reachable; erasure bottom-quarantined (safety over reach — deliberate exception recorded).
- Meaning-group cap: 3 groups (extent, take, destroy), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color unused for erasure (destructive treatment only, never link color); export uses secondary treatment.
