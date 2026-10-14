# WF-023 Privacy Lock Setup — wireframe (mirrors `feature-screens/FS-023-privacy-lock-setup.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Privacy & Security · **Owner FS**: `FS-023` · **Source UC**: `UC-012` · **Source EI**: `EI-005` · **Owner F**: `F-049`, `F-050`
- **Archetype**: Action · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the lock promise dominates; enrollment and behavior rows support. Wireframe interpretation: reason-first trust surface — why protected precedes how protected.
- **Scan Trace**: 1. Focal (promise) → 2. Supporting (method + fallback) → 3. Decision (enable vs back) → 4. Primary action (enable) → 5. Peripheral (behavior tuning, disable).
- **Screen Value Contract**: primary value = protection enrolled with its escape hatch visible; minimum evidence = the promise + method state; supporting = fallback path; deferred = veil behavior (felt later); carrier = promise line.
- **Entry/Exit**: `WF-016` lock row / background suggestion in; `WF-016` on done with state reflected.

## §B. Divergent Composition Concepts

- **Concept-A / reason-first enrollment (chosen)**: promise hero, method + fallback, behavior rows. Axes: composition trust-sequence; hierarchy reason-first; disclosure staged (fallback visible from the start, token none needed); mental model safe-deposit.
- **Concept-B / bare toggle**: single on/off row with OS-handled enrollment. Axes: composition minimal; hierarchy control-first; disclosure none.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on staging axis · neutral · EI fidelity (`EI-005` lock felt before explained — promise first) · UC fidelity (`UC-012` biometric + fallback + auto-lock all placed).
- Concept-B checked; fidelity risk: unexplained locks get disabled at first inconvenience; failed enrollments strand (trust failure).
- Candidate selection input: Concept-A advances (winner; enrollment-state interaction); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, enrollment-state interaction).
- Function Visibility Matrix: `F-049` enable = `CONTEXTUAL` (post-promise); `F-050` disable = `RARE` (quarantined); behavior rows = `SECONDARY`.
- State sequence: P0 promise + method → P1 enroll (check) → P2 live with auto-lock, or fallback path on failure.
- Task path: tap enable (1 tap); disable + confirm (2 taps). No gestures (biometrics OS-owned). Dead ends: none (fallback always visible).
- Function placement: promise always visible; enrollment contextual; disable quarantined.
- Risks: method-unavailable devices (mitigated: passcode path as full alternative); veil-confusion later (mitigated: behavior rows state auto-lock plainly).
- Navigation targets: `WF-016` (allocated).

## §E. Prototype Comparison

- Concept-A: strengths = reason + escape hatch co-located; weakness = none structural.
- Remove 30%: removing behavior rows regresses auto-lock transparency — kept subordinate; removing the promise regresses trust — kept.
- Power User: N/A (set-once surface).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (one enrollment decision) + Apple HIG (biometric purpose stated before request) + WCAG SC 3.3.4 (disable requires confirm) + Gestalt proximity (fallback grouped with method). No user override.

## §G. Approved Wireframes

- Screen value sentence: Protection with its reason and its escape hatch on one surface.
- Primary meaning and action: Your journal opens only for you — enroll, with a fallback ready.
- Minimum evidence visible now: promise line + method state.
- Supporting and deferred information: fallback + behavior rows support; veil behavior deferred to first backgrounding.
- Dominant information carrier: promise line.
- Grouping map and relationship type: trust sequence — promise (why) above method (how) above behavior (tuning); why-enables-how relationship.
- Container inventory with justification: no cards (promise/method/tuning read as one trust argument; the disable control uses quarantine distance, not a container).
- Open-space role: promise isolation guarantees reason-first reading.
- Overload / long-content strategy: fixed content, no-scroll; AX5 wraps without clipping.
- Empty-state value and next action: N/A (method inventory is device-determined).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 promise → #2 enrollment → #3 behavior → #4 disable.
- Content Zones Map (A/B/C/D): A Context (promise) · B Input + CTA (enroll/disable) · C — · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | promise line     |  [Component:Text Block]
  | [ Enable lock  ] |  [Component:Primary Button §3.1]
  | fallback path    |  [Component:List Row §7.1]
  | behavior rows    |  [Component:List Row §7.1]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Primary Button §3.1 · List Row §7.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (single column held).
- 7 States: First Visit shows promise + enrollment; Returning shows live state with behavior; Error offers fallback inline with stored state unambiguous; Loading shows enrollment check shimmer; Empty N/A (device inventory); Success = lock live; Disabled = disable quarantined (available, never prominent).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: promise + method + fallback announced in order; enrollment outcome announced (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); enable 52pt thumb zone, rows 48pt (§1.8).
- Entry / Exit points: `WF-016`/suggestion in; `WF-016` out (matches FS §2).
- Cross-references: Source UC `UC-012` · Source EI `EI-005` · Owner F `F-049`, `F-050` (FR cite back-filled at Stage 6).
- Touch-target row: enable 52pt; rows 48pt; disable 44pt quarantined (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: enable in lower-middle thumb reach; disable bottom-quarantined (safety over reach — deliberate exception recorded).
- Meaning-group cap: 3 groups (why, how, tuning), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on enable only (commitment behavior); fallback/disable use secondary/destructive treatments, never link color.
