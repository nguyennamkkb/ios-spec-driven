# WF-009 Day Detail — wireframe (mirrors `feature-screens/FS-009-day-detail.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: History & Calendar · **Owner FS**: `FS-009` · **Source UC**: `UC-005` · **Source EI**: `EI-002` · **Owner F**: `F-018`, `F-019`, `F-020`
- **Archetype**: Consumption · **Density**: Medium (3 zones used)
- **First Glance (structural)**: the day dominance header wins; evidence rows support; repair bar stays quiet. Wireframe interpretation: document-style detail — header as hero, facts as list, repair last.
- **Scan Trace**: 1. Focal (day numeral + mood) → 2. Supporting (intensity/tags/note rows) → 3. Decision (amend vs remove vs done) → 4. Primary action (close/done; repair deliberate) → 5. Peripheral (none).
- **Screen Value Contract**: primary value = one day's truth verified; minimum evidence = sealed mood header; supporting = evidence rows; deferred = week analytics; carrier = dominance header.
- **Entry/Exit**: `WF-008`/`WF-005`/`WF-011`/widget in (param: date); close to host; `WF-007` note; `WF-006` amend.

## §B. Divergent Composition Concepts

- **Concept-A / document detail (chosen)**: hero header, evidence list, bottom repair bar. Axes: composition linear document; hierarchy hero-first; carrier numeral; mental model record-card.
- **Concept-B / timeline moment**: the day as a timeline node with neighboring days peekable by horizontal paging. Axes: composition spatial timeline; hierarchy context-first; carrier sequence; interaction paging.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on composition axis · neutral · EI fidelity (`EI-002`: day reads as one frame of the field) · UC fidelity (`UC-005`: tap-day detail with edit/delete paths).
- Concept-B checked; fidelity risk: paging invites cross-day confusion for repair actions (amend applies to which day?) and duplicates reel traversal.
- Candidate selection input: Concept-A advances (winner; repair interaction is state-light but the document structure carries the surface); B archived.

## §D. Functional Prototype Sprint

- Candidates: Concept-A only (Supporting, focused repair interaction).
- Function Visibility Matrix: `F-018` review = `IMMEDIATE` (header); `F-019` amend = `SECONDARY`; `F-020` remove = `RARE` (typed-token confirm); note row = `PROGRESSIVE`.
- State sequence: P0 header + rows → P1 amend via `WF-006` (returns updated) or remove with token confirm + undo window → P2 close to host position.
- Task path: read (0 taps) → amend (2 taps via picker) / remove (tap + token + confirm). No gestures. Dead ends: none (remove offers undo; close always available).
- Function placement: header always visible; rows contextual; repair bar persistent but quiet.
- Risks: mis-tap remove (mitigated: token + spatial separation); amend-date confusion (mitigated: header persists during repair).
- Navigation targets: `WF-006`, `WF-007`, `WF-008` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = unambiguous day ownership, safe repair; weakness = none structural.
- Remove 30%: removing the note excerpt (full note one tap away) improves focus — adopted with excerpt kept to one line as the affordance; removing repair separation regresses safety — kept.
- Power User: repair is occasional; no burial risk.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (2) + prototype (winner) + matrices + stress tests. Laws: Gestalt proximity (header owns its rows) + Fitts's law (repair separated from casual zones; dangerous controls padded per Microsoft guidance) + WCAG SC 2.5.5 (44pt rows). No user override.

## §G. Approved Wireframes

- Screen value sentence: One day, fully accounted for, safely repairable.
- Primary meaning and action: This is how that day felt; verify, amend, or remove it.
- Minimum evidence visible now: day dominance header (mood + date).
- Supporting and deferred information: evidence rows support; week analytics deferred to Trends.
- Dominant information carrier: dominance header.
- Grouping map and relationship type: document — header (verdict) above rows (facts) above repair (recourse); facts-substantiate-verdict relationship.
- Container inventory with justification: no cards (document flow justified: header/rows/repair read as one record; the repair bar uses separation, not a container).
- Open-space role: header isolation guarantees the one-glance verdict.
- Overload / long-content strategy: rows scroll between fixed header and repair bar; AX5 keeps repair pinned.
- Empty-state value and next action: N/A (unsealed dates never open this surface).
- Visual Hierarchy #1 → #4 (eye-priority order): #1 header → #2 evidence rows → #3 note excerpt → #4 repair bar.
- Content Zones Map (A/B/C/D): A Hero Media (day header) · B Key Info + CTA (rows + close) · C Detailed Content (note full path) · D —.
- ASCII layout with component references:
  ```
  +------------------+
  | day numeral+mood |  [Component:Hero Header]
  | intensity row    |  [Component:List Row §7.1]
  | tags row         |
  | note excerpt     |
  | [amend] [remove] |  [Component:Secondary §3.2 / Destructive §3.3]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: List Row §7.1 · Secondary Button §3.2 · Destructive Button §3.3.
- Layout variants (≥1 for Medium/Dense): Medium ships standard + AX5 (rows scroll, header + repair fixed).
- 7 States: First Visit shows header + rows + repair (same as returning — detail has no visit axis beyond position restore); Returning restores host position on close; Error shows inline retry with entry intact; Loading shows skeleton header + rows; Empty N/A (blank dates stamp inline, never open here); Success = amend/remove/note reflected; Disabled = remove armed only after token match (staged enablement, explained inline).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: header announced with date + mood, rows as one rotor group (§1.1); Dynamic Type to 200% with middle scroll (§1.2); contrast 4.5:1, destructive cue paired with label (§1.3); rows 48pt, repair 44pt+ separated (§1.8).
- Entry / Exit points: `WF-008`/`WF-005`/`WF-011`/widget in; host + `WF-006`/`WF-007` out (matches FS §2).
- Cross-references: Source UC `UC-005` · Source EI `EI-002` · Owner F `F-018`, `F-019`, `F-020` (FR cite back-filled at Stage 6).
- Touch-target row: rows 48pt; repair 44pt minimum with separation; close 44pt (ladder: 44–48pt quick-ref, 24px minimum).
- Thumb-zone placement: close/done reachable; repair bar bottom but spatially quarantined (safety over reach — deliberate exception recorded).
- Meaning-group cap: 3 groups (verdict, facts, recourse), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on amend only (navigation behavior); remove uses destructive treatment, never link color.
