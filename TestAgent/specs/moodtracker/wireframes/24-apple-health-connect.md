# WF-024 Apple Health Connect — wireframe (mirrors `feature-screens/FS-024-apple-health-connect.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Integrations & Widgets · **Owner FS**: `FS-024` · **Source UC**: `UC-013` · **Source EI**: `EI-005` · **Owner F**: `F-051`, `F-052`
- **Archetype**: Management · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the per-direction data-use promise dominates; per-type rows support; Premium scope note stays last. Wireframe interpretation: purpose-before-permission ledger — each type justifies itself before asking.
- **Scan Trace**: 1. Focal (promise lines) → 2. Supporting (per-type purpose + state) → 3. Decision (grant per type) → 4. Primary action (type grant) → 5. Peripheral (scope note, back).
- **Screen Value Contract**: primary value = granular consent with stated purpose; minimum evidence = one purpose line per direction (reads feed correlations; writes enrich Health); supporting = per-type states; deferred = correlations themselves; carrier = promise block.
- **Entry/Exit**: `WF-012` missing-data / `WF-016` Health row / `WF-011` rack-onboarding in; host with grant state reflected out.

## §B. Divergent Composition Concepts

- **Concept-A / per-type purpose ledger (chosen)**: promise block, per-type rows each with purpose + state, scope note. Axes: composition consent-ledger; hierarchy purpose-first; disclosure per-type staged; mental model treaty-per-clause.
- **Concept-B / single bundled connect**: one connect button granting everything with a details control. Axes: composition one-tap; hierarchy speed-first; disclosure bundled.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on granularity axis · neutral · EI fidelity (`EI-005` granular control felt per type) · UC fidelity (`UC-013` sleep/steps/HRV reads + State of Mind write, Premium scope).
- Concept-B checked; fidelity risk: bundled consent violates granular control, fails health-data scrutiny, makes revocation all-or-nothing (consent failure).
- Candidate selection input: Concept-A advances (winner; multi-grant-state interaction); B archived (consent).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, multi-grant-state interaction).
- Function Visibility Matrix: `F-051` reads = `CONTEXTUAL` per type (after purpose); `F-052` write = `CONTEXTUAL` per type; scope note = `SECONDARY`.
- State sequence: P0 promise + rows with current states → P1 grant per type (OS flow) → P2 partial/full grant reflected per row.
- Task path: tap grant per type (1 tap each, independent). No gestures (OS-owned consent). Dead ends: none (denial is a valid row state with re-grant path).
- Function placement: promise always visible; rows persistent with per-row state; scope note conditional (free users).
- Risks: consent fatigue across 4 types (mitigated: purpose lines make each ask legible; no preselected grants); Health-unavailable devices (mitigated: tag-alternative path).
- Navigation targets: `WF-012`, `WF-016`, `WF-011` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = legible granular consent, valid partial states; weakness = longer read (acceptable: health data deserves reading).
- Remove 30%: removing per-type purpose lines regresses legibility to bare toggles — refused (consent failure); removing the scope note for Premium users (conditional display) — adopted.
- Power User: N/A (set-rarely surface).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Apple HIG (HealthKit purpose strings per type, granular request) + Hick's law (4 independent binary decisions, never one bundled) + WCAG SC 3.3.4 (writes stated before granted) + Gestalt proximity (purpose grouped with its control). No user override.

## §G. Approved Wireframes

- Screen value sentence: Every health byte justified, granted, and revocable per type.
- Primary meaning and action: Reads feed your correlations on-device; writes enrich Health — grant each separately.
- Minimum evidence visible now: per-direction purpose lines.
- Supporting and deferred information: per-type states + scope note support; correlations deferred to their surfaces.
- Dominant information carrier: promise block.
- Grouping map and relationship type: consent ledger — promise (why) above per-type rows (what-each) above scope (entitlement); purpose-binds-consent relationship.
- Container inventory with justification: rows use dividers (ledger grouping justified: types compare as parallel clauses; cards would isolate what must compare).
- Open-space role: row separation keeps each purpose legible without merging grants.
- Overload / long-content strategy: rows scroll as one ledger; AX5 wraps purpose lines without clipping.
- Empty-state value and next action: N/A (fixed type inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 promise → #2 type rows → #3 scope note → #4 back.
- Content Zones Map (A/B/C/D): A — · B Actionable List (grant rows) · C — · D Navigation (back).
- ASCII layout with component references:
  ```
  +------------------+
  | purpose block    |  [Component:Text Block]
  | sleep row +state |  [Component:List Row §7.1]
  | steps row +state |
  | HRV row +state   |
  | SoM write row    |
  | scope note       |  [Component:Text Block]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (purpose wraps, rows hold 48pt).
- 7 States: First Visit shows promise + ungranted rows; Returning shows per-type grant states; Error N/A (denial is a valid outcome, never an error); Loading N/A (synchronous state reads); Empty N/A (fixed inventory); Success = grant reflected per row; Disabled = Health-unavailable shows tag-alternative (not a disabled screen — full alternative path).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: each row announced with type + purpose + state + action (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); rows 48pt (§1.8).
- Entry / Exit points: `WF-012`/`WF-016`/`WF-011` in; host out (matches FS §2).
- Cross-references: Source UC `UC-013` · Source EI `EI-005` · Owner F `F-051`, `F-052` (FR cite back-filled at Stage 6).
- Touch-target row: rows 48pt; scope control 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: rows scroll through reach; scope note above bottom edge.
- Meaning-group cap: 3 groups (why, what-each, entitlement), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color unused for grants (system consent owns commitment visuals); scope path uses it when shown (navigation behavior).
