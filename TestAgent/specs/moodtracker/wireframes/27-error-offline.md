# WF-027 Error Offline — wireframe (mirrors `feature-screens/FS-027-error-offline.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Settings & Data · **Owner FS**: `FS-027` · **Source UC**: `UC-005`, `UC-009` · **Source EI**: `EI-005` · **Owner F**: `F-057`, `F-058`
- **Archetype**: Action · **Density**: Light (3 zones used)
- **First Glance (structural)**: the named failure statement dominates; recovery controls and reassurance support. Wireframe interpretation: failure-with-its-way-out — name it, fix it, prove safety, in that order.
- **Scan Trace**: 1. Focal (failure statement) → 2. Supporting (retry/offline paths) → 3. Decision (retry vs cached vs data-check) → 4. Primary action (retry) → 5. Peripheral (host link).
- **Screen Value Contract**: primary value = failure met with a path, never a wall; minimum evidence = the named failure (never a code); supporting = two recovery paths; deferred = the host surface (returned to on success); carrier = statement.
- **Entry/Exit**: system-triggered from any host (param: operation + context); host on retry success; `WF-005` without context; `WF-017` on data-check route.

## §B. Divergent Composition Concepts

- **Concept-A / named-failure with dual recovery (chosen)**: statement hero, retry + offline paths, reassurance footer. Axes: composition recovery-stack; hierarchy name-first; disclosure dual-path (retry vs cached); mental model first-aid.
- **Concept-B / generic single-retry page**: one message with one retry button. Axes: composition minimal; hierarchy action-only; carrier button.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on recovery axis · neutral · EI fidelity (`EI-005` failure felt as safe — reassurance co-located) · UC fidelity (`UC-005` reload + `UC-009` rebuild as canonical retry contexts).
- Concept-B checked; fidelity risk: unnamed failures breed data-loss fear; single retry loops forever on persistent faults (recovery failure).
- Candidate selection input: Concept-A advances (winner; dual-path recovery interaction); B archived (recovery).

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, dual-recovery interaction).
- Function Visibility Matrix: `F-057` retry = `IMMEDIATE` (the way out); `F-058` offline content = `CONTEXTUAL` (when cache exists).
- State sequence: P0 named failure + paths → P1 retry (bounded, with progress) → host on success, or offline path (stale-marked) → host-from-cache, or data-check → `WF-017`.
- Task path: tap retry (1 tap); tap offline path (1 tap). No gestures. Dead ends: none (exhaustion degrades to offline/data-check, never a second failure screen).
- Function placement: statement always visible; retry prominent; offline path conditional on cache.
- Risks: retry-loop temptation (mitigated: bounded retries then degrade); reassurance skepticism (mitigated: data-check route proves safety verifiably).
- Navigation targets: `WF-005`, `WF-017` (both allocated; host surfaces vary by context).

## §E. Prototype Comparison

- Concept-A: strengths = named failure + two paths + safety proof; weakness = none structural.
- Remove 30%: removing reassurance regresses loss-fear handling — kept; removing the offline path (retry-only) strands cache-holders — kept conditional.
- Power User: N/A (exceptional surface by design).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Apple HIG (errors name what happened and what to do next) + Hick's law (two recovery paths, ordered) + Doherty Threshold (retry reserves bounded progress state) + Gestalt proximity (statement owns its paths). No user override.

## §G. Approved Wireframes

- Screen value sentence: Named failure, two ways out, safety proven.
- Primary meaning and action: This broke — retry it, use what's saved, or check your data.
- Minimum evidence visible now: named failure statement (operation + context).
- Supporting and deferred information: recovery paths + reassurance support; host surface deferred to retry success.
- Dominant information carrier: statement.
- Grouping map and relationship type: first-aid stack — statement (what) above paths (how-out) above reassurance (safety); what-enables-how-proves-safety relationship.
- Container inventory with justification: no cards (statement/paths/reassurance read as one first-aid argument; containers would clinicalize a moment that needs plainness).
- Open-space role: statement isolation guarantees failure-first reading.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps without clipping.
- Empty-state value and next action: N/A (failure surfaces are never data-empty; cache-absence is a recovery row, not emptiness).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 statement → #2 retry → #3 offline path → #4 reassurance.
- Content Zones Map (A/B/C/D): A Context (statement) · B Input + CTA (recovery paths) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | failure statement|  [Component:Text Block]
  | [ Retry        ] |  [Component:Primary Button §3.1]
  | use saved copy   |  [Component:Secondary Button §3.2]
  | entries are safe |  [Component:Text Block]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · Secondary Button §3.2 · Banner §8.5 (stale mark on cached host).
- Layout variants (≥1 for Medium/Dense): Light ships one layout (identical offline/failed).
- 7 States: First Visit shows named failure + paths for the triggering operation; Returning N/A (each failure is its own visit — retry replaces, never revisits); Error shows exhaustion degrade (offline/data-check, never a second failure screen); Loading shows bounded retry progress; Empty N/A (never data-empty); Success = host restored; Disabled N/A (paths always available; offline path conditional on cache, not disabled).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: failure + paths announced as one alert group; retry outcome announced (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); retry 52pt thumb zone, offline 44pt (§1.8).
- Entry / Exit points: system-trigger in; host/`WF-005`/`WF-017` out (matches FS §2).
- Cross-references: Source UC `UC-005`, `UC-009` · Source EI `EI-005` · Owner F `F-057`, `F-058` (FR cite back-filled at Stage 6).
- Touch-target row: retry 52pt; offline 44pt; data-check 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: retry in lower-middle thumb reach; offline path beside it.
- Meaning-group cap: 3 groups (what, how-out, safety), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on retry only (recovery behavior); offline path uses secondary treatment.
