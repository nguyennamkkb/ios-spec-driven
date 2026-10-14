# WF-016 Settings — wireframe (mirrors `feature-screens/FS-016-settings.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: Settings & Data · **Owner FS**: `FS-016` · **Source UC**: `UC-016`, `UC-012`, `UC-017` · **Source EI**: `EI-005` · **Owner F**: `F-034`, `F-035`
- **Archetype**: Management · **Density**: Medium (2 zones used)
- **First Glance (structural)**: the preference doors dominate; identity and trust rows support. Wireframe interpretation: doors-not-editors — every row is a doorway, nothing edits inline.
- **Scan Trace**: 1. Focal (preference rows) → 2. Supporting (identity row) → 3. Decision (which door) → 4. Primary action (row tap / lock flip) → 5. Peripheral (back).
- **Screen Value Contract**: primary value = every control found in one place; minimum evidence = complete door set with live values; supporting = identity state; deferred = the surfaces behind the doors; carrier = row list.
- **Entry/Exit**: gear on `WF-005`/`WF-008` in; rows to `WF-017`/`WF-020`/`WF-021`/`WF-022`/`WF-023`/`WF-018`; back to host.

## §B. Divergent Composition Concepts

- **Concept-A / grouped doors (chosen)**: identity group, preference group, trust group with separated destructive-adjacent zone. Axes: composition grouped list; hierarchy doors-first; grouping semantic (control vs trust); mental model control-room.
- **Concept-B / inline editors**: all preferences expanded inline (toggles, steppers, pickers on one page). Axes: composition single-page control; hierarchy flat; disclosure simultaneous.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on grouping axis · neutral · EI fidelity (`EI-005` on-device control felt per row) · UC fidelity (`UC-016` all settings reachable; `UC-012` lock door; `UC-017` a11y rows labeled).
- Concept-B checked; fidelity risk: mixing trivial toggles with complex surfaces overwhelms and shallows simultaneously (weaker task fit, no UC gain).
- Candidate selection input: Concept-A advances (winner; row navigation is state-light); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, navigation-row interaction).
- Function Visibility Matrix: `F-034` preference doors = `IMMEDIATE` (the room's purpose); `F-035` lock toggle = `SECONDARY` (inline exception: the one control that acts here); trust rows = `SECONDARY`.
- State sequence: P0 full door set with live values → P1 row tap to dedicated surface (returns with value reflected) or lock flip (applies immediately).
- Task path: tap row (1 tap); flip lock (1 tap). No gestures. Dead ends: none.
- Function placement: doors always visible; lock inline (immediate-apply contract); trust rows persistent.
- Risks: toggle-state ambiguity (mitigated: immediate apply + persist-failure revert); door overload (mitigated: 3 semantic groups, ~4-group cap).
- Navigation targets: `WF-017`, `WF-018`, `WF-020`, `WF-021`, `WF-022`, `WF-023` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = one-depth-per-decision, safe trust zone; weakness = none structural.
- Remove 30%: removing the identity row regresses sync-state awareness at purchase moments — kept; removing per-row value labels regresses glanceability — kept.
- Power User: frequent doors (reminders, lock) stay top-ordered by recency? No — fixed order prevents hunting; recency would reshuffle (rejected: stability beats adaptivity for control rooms).
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Hick's law (grouped doors cut search time) + Gestalt common-region (3 semantic groups) + Jakob's law (settings as doors is the platform convention) + WCAG SC 2.5.5 (48pt rows). No user override.

## §G. Approved Wireframes

- Screen value sentence: Every control behind one honest door.
- Primary meaning and action: Change anything; each door leads exactly where it says.
- Minimum evidence visible now: complete door set with live values.
- Supporting and deferred information: identity state supports; dedicated surfaces deferred behind doors.
- Dominant information carrier: row list with values.
- Grouping map and relationship type: three groups — identity (who/entitlement) above preferences (change) above trust (irreversible-adjacent); control-descends-to-trust ordering with separation.
- Container inventory with justification: no cards (group headers + dividers justified: doors need sequence, not boundaries; the trust zone uses separation distance, not a container).
- Open-space role: group separation stages control before trust.
- Overload / long-content strategy: groups scroll as one list; AX5 wraps values without clipping.
- Empty-state value and next action: N/A (fixed door inventory).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 preference doors → #2 identity row → #3 trust rows → #4 back.
- Content Zones Map (A/B/C/D): A — · B Actionable List (doors) · C — · D Navigation (back + gear origin).
- ASCII layout with component references:
  ```
  +------------------+
  | identity row     |  [Component:List Row §7.1]
  | -- preferences - |
  | reminders row    |
  | theme row        |
  | lock toggle      |  [Component:Switch §9.1]
  | -- trust ------- |
  | data row         |
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Switch §9.1.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (values wrap, rows hold 48pt).
- 7 States: First Visit shows full door set; Returning shows updated values; Error shows toggle revert + inline notice; Loading N/A (synchronous local reads); Empty N/A (fixed inventory); Success = value applied/reflected; Disabled = rows to unavailable destinations marked (never dead taps — reason stated).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: rows announce name + value + destination; toggle labeled, never placeholder-only (§1.1); Dynamic Type to 200% (§1.2); contrast 4.5:1 (§1.3); rows 48pt, toggle 44pt effective (§1.8).
- Entry / Exit points: gear in; 6 doors + back out (matches FS §2).
- Cross-references: Source UC `UC-016`, `UC-012`, `UC-017` · Source EI `EI-005` · Owner F `F-034`, `F-035` (FR cite back-filled at Stage 6).
- Touch-target row: rows 48pt; toggle 44pt effective; back 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: frequent doors upper-middle (reading order beats reach for control rooms — deliberate exception recorded); nothing critical at top.
- Meaning-group cap: 3 groups, within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color unused here (no commitment/navigation CTA on this surface — rows use chevrons, never link color).
