# WF-008 History Calendar — wireframe (mirrors `feature-screens/FS-008-history-calendar.md`)

**Design System**: VD-001 Quiet Clinical Reel (derive — name only; no token paths are read at this stage, token binding is deferred to UI application)

## §A. Domain + Sources

- **Domain**: History & Calendar · **Owner FS**: `FS-008` · **Source UC**: `UC-005`, `UC-001` · **Source EI**: `EI-002` · **Owner F**: `F-015`, `F-016`, `F-017`
- **Archetype**: Discovery (feed variant) · **Density**: Medium (4 zones used)
- **First Glance (structural)**: the month color field dominates; navigator, blank row, and toggle support. Wireframe interpretation: field-first grid — the pattern is the page, chrome is the frame.
- **Scan Trace**: 1. Focal (color field) → 2. Supporting (today frame position) → 3. Decision (open day vs stamp blank) → 4. Primary action (frame tap / stamp) → 5. Peripheral (navigator, year toggle).
- **Screen Value Contract**: primary value = the pattern at a glance; minimum evidence = one honest cell per sealed day + pulsing blank today; supporting = month position; deferred = analytics (Trends), letters (Insights); carrier = grid field.
- **Entry/Exit**: tab History in; `WF-009` on frame tap, `WF-006` on blank stamp; tabs out; tab root.

## §B. Divergent Composition Concepts

- **Concept-A / field-first grid (chosen)**: full-bleed month field, quiet navigator, blank row docked at the leading edge. Axes: composition spatial field; hierarchy data-first; carrier timeline grid; mental model film reel.
- **Concept-B / list-of-weeks**: weeks as stacked rows with day dots, scrub by vertical scroll. Axes: composition linear list; hierarchy scannable-sequence; carrier rows; interaction scroll (no custom scrub).
- **Concept-C / split field-detail**: month field left/top with the selected day's summary inline beside it. Axes: composition split; hierarchy comparison (pattern + day together); disclosure simultaneous.

## §C. Low-Fi Structural Evidence

- Concept-A checked: distinct on composition axis · neutral · EI fidelity (`EI-002` one-glance field) · UC fidelity (`UC-005` month + year toggle; `UC-001` blank stamping inline).
- Concept-B checked; fidelity risk: list reading is slower than field glancing on 90-day histories (weaker `EI-002`).
- Concept-C checked; fidelity risk: inline detail steals field space and duplicates `WF-009` (structure duplication).
- Candidate selection input: A and B advance (top 2); C archived (duplication).

## §D. Functional Prototype Sprint

- Candidates: Concept-A (field + scrub) and Concept-B (week rows + scroll).
- Function Visibility Matrix: `F-015` scrub = `IMMEDIATE` (traversal is the screen); `F-016` open day = `IMMEDIATE` (frame tap — two IMMEDIATE-adjacent functions share one gesture surface: tap opens, drag scrubs, disambiguated by movement threshold); `F-017` stamp blank = `CONTEXTUAL` (at the gap).
- State sequence: P0 current month at today → P1 scrub/select another month → P2 open `WF-009` or stamp via `WF-006` (blank) → P3 return to reel position (position preserved).
- Task path: tap frame (1 tap); drag to scrub with week ticks + tap chevron as the single-pointer equivalent (no gesture-only traversal — WCAG SC 2.5.1); stamp = tap anchor inline (1 tap). Dead ends: none.
- Function placement: field always visible; navigator persistent; blank row contextual (vanishes when sealed).
- Risks: A — scrub discoverability (mitigated: peek animation on first visit + chevrons always visible); B — slower long-history traversal (mitigated: none found — reason B loses).
- Navigation targets: `WF-006`, `WF-009`, `WF-010`, `WF-011` (all allocated).

## §E. Prototype Comparison

- Concept-A: strengths = one-glance pattern, fastest traversal; weakness = scrub needs one teaching moment.
- Concept-B: strengths = zero learning curve; weakness = linear reading cost grows with history length.
- Remove 30%: removing the year toggle regresses long-history jumps for veterans — kept as RARE; removing per-frame streak dots (kept: none drawn — already minimal).
- Power User: 90-day scrub stays one gesture in A; B buries it in scroll depth.
- Recommendation: Concept-A.

## §F. UX Direction Gate

- **Decision: Approve (Concept-A).** Evidence: rationale + Low-Fi (3) + prototypes (2) + matrices + stress tests. Laws: Gestalt similarity (color-field grouping beats layout) + Fitts's law (44pt effective frames, thumb-zone blank row) + WCAG SC 2.5.1 (chevron equivalent for scrub) + Cowan (field reads as one chunk, not 30 items). No user override.

## §G. Approved Wireframes

- Screen value sentence: Your months, readable in one glance, completable inline.
- Primary meaning and action: See the pattern; open any day; fill today.
- Minimum evidence visible now: sealed cells + pulsing blank today.
- Supporting and deferred information: month position supports; analytics and letters deferred to their tabs.
- Dominant information carrier: month grid field.
- Grouping map and relationship type: field with frame — navigator (orientation) above field (pattern) above blank row (completion); orientation-frames-pattern-enables-completion relationship.
- Container inventory with justification: no cards (the field IS the surface; any card would shrink frames below the touch ladder).
- Open-space role: field breathing room preserves glanceability; navigator whitespace separates orientation from data.
- Overload / long-content strategy: year toggle compresses density (pixels view); AX5 keeps 44pt targets via spacing growth, never target shrink.
- Empty-state value and next action: fresh accounts see the scaffold with the blank today frame as the single CTA (never a blank page); empty-state illustration `AST-001` shown beside the CTA.
- Visual Hierarchy #1 → #4 (eye-priority order): #1 color field → #2 blank row → #3 navigator → #4 year toggle.
- Content Zones Map (A/B/C/D): A Hero/Featured (month field) · B Main Feed/Grid (day frames) · C Discovery (year toggle + blank row) · D Navigation + Tab Bar.
- ASCII layout with component references:
  ```
  +------------------+
  | < month >   [yr] |  [Component:Nav Row]
  | [ ][ ][ ][ ][ ]  |  [Component:Day Grid]
  | [ ][ ][.][ ][ ]  |
  | blank: [a][a]    |  [Component:Inline Stamp]
  | [ Tab Bar      ] |  [Component:Tab Bar §2]
  +------------------+
  ```
- Component list citing _common-components.md §X.Y: Tab Bar §2 (grid/stamp are Day-Reel-native structures bound at UI application).
- Layout variants (≥1 for Medium/Dense): Medium ships month-density + pixels-density (year view) variants; AX5 grows spacing, never shrinks targets.
- 7 States: First Visit shows current month with a one-time scrub peek; Returning restores reel position at today; Error shows inline retry over the grid with navigator live; Loading shows skeleton grid matching layout; Empty shows scaffold + blank-today CTA; Success = frame opened / day sealed inline; Disabled N/A (reel never disables — offline is fully local; year toggle always available).
- a11y notes citing _app-wide-patterns.md §X.Y with DIRECT numbers: reel exposed as week-grouped rotor items, frames labeled with date + mood (§1.1); Dynamic Type to 200% with spacing growth (§1.2); contrast 4.5:1 labels, 3:1 frame edges, never color-alone (§1.3); frames 44pt effective, blank anchors 44pt, chevrons 44pt (§1.8).
- Entry / Exit points: tab/`WF-005`/`WF-010`/`WF-011` in; `WF-006`/`WF-009`/tabs out (matches FS §2).
- Cross-references: Source UC `UC-005`, `UC-001` · Source EI `EI-002` · Owner F `F-015`, `F-016`, `F-017` (FR cite back-filled at Stage 6).
- Touch-target row: frames 44pt effective; anchors 44pt; chevrons/toggle 44pt (ladder: 44–48pt quick-ref, 24px minimum; positional thresholds noted lower-confidence).
- Thumb-zone placement: blank row in lower-middle thumb reach; navigator top with chevron fallback (scrub reachable without stretch).
- Meaning-group cap: 3 groups (orientation, pattern, completion), within the ~4 cap (Cowan).
- Link/CTA color: single app-wide link color on blank-row stamp only (completion behavior); frames use selection ring, never link color.
