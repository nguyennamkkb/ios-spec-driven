# `WF-004` Reminder Window — `wireframes/04-reminder-window.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-004-reminder-window.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: one daily moment choice (beat 3 of 5); honest evening default, changeable later.
- Source UC: `UC-003` (PRD §5) + Source FS: `FS-004` + Source EI: `EI-007` (one promise per screen: one moment) + Owner F: `F-003`, `F-006` (frozen map).
- First Glance (structural): four window rows with the default already answering; the cadence note sits beneath the choice, never above it.
- Scan trace mapping: 1. Focal: window rows → 2. Supporting: cadence note → 3. Decision: keep default or pick → 4. Action: Save / Skip → 5. Peripheral: none.
- Value contract: the habit's moment, chosen once; minimum evidence is the four windows with the default marked; nothing deferred.
- Entry/Exit: in from `WF-003`; out to `WF-005` on Save or Skip; back to `WF-003` (selection preserved).
- Archetype: Action (input area + primary CTA; Zone C unused) · Density: Light (2 zones).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G2 — one promise per screen; quiet skip).

## §B. Composition

Vertical stack, task-centric (one choice). Interaction model: tap rows (no drag, no wheel-spin required — rows beat wheels for reachability). Hierarchy: rows > note > Save > Skip. Disclosure: simultaneous (four options visible; progressive disclosure would hide a 4-item set for no gain). Content relationship: comparison on aligned attributes (four moments, same shape, default marked). Navigation: forward replace; back preserves selection. Mental model: guided. Information carrier: the row set itself. Value pacing: context-first. Grounding: Hick (4 options, default highlighted — decision cost near zero); Gestalt similarity (equal rows read as one choice); Fitts (44pt rows in thumb sweep).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- Hero slot: day-arc illustration (one highlighted moment) → `AST-004` (role illustration, aspect 16:9, cited in §G ASCII slot).

## §D. Interaction Walkthrough

- Task path: view rows (default marked) → tap a row (optional) → tap Save → `WF-005`; or tap Skip → `WF-005` with default. Single-pointer: tap only.
- State sequence: First Visit (default selected) / Returning (kept selection) → Success (`WF-005`); on `save_failed`: inline message under picker, selection kept, retry.
- Visibility tiers: picker IMMEDIATE; note + Save SECONDARY/CONTEXTUAL per FS matrix (note SECONDARY, Save CONTEXTUAL); Skip SECONDARY.
- Function placement: `F-003` inline; `F-006` as quiet Skip; no sheet (a 4-row choice needs no modal).

## §E. Verification Notes

- Remove 30%: removing the cadence note would hide the one-daily promise — kept as one line; removing any window would force exact-time thinking back in — kept at four.
- Power User: one-time beat; the default path is a single Save tap.

## §F. UX Direction Gate

- Decision: Approve. Laws cited: Hick (4 + default); Gestalt similarity (equal rows); WCAG SC 2.5.5 (44pt rows); Apple HIG picker (row tap over wheel-spin for reachability).
- mode=review (lowfi substance): evidence complete (rows + default + note + exits), neutral styling, structure distinct from form beats, EI-007/UC-003 fidelity holds. No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-004`
Screen value sentence: The habit's daily moment, chosen once with an honest default.
Primary meaning and action: Which moment is yours; action is Save or Skip.
Minimum evidence visible now: Four windows with the default marked.
Supporting and deferred information: One-daily cadence note (supporting); exact-time precision deferred to Settings (later pass).
Dominant information carrier: The window row set.
Grouping map and relationship type: Choice stack (illustration → rows → note → exits); relationship is comparison-then-commit.
Container inventory with justification: Rows are L2 selection boundaries (interaction); no cards around note or exits. [Component: Picker §5.3] [Component: Primary Button §3.1] [Component: Secondary Button §3.2].
Open-space role: Separation — space between rows and exits keeps the choice distinct from the commitment.
Overload / long-content strategy: N/A (four rows + note; 200% type wraps rows taller, exits stay reachable).
Empty-state value and next action: N/A — the default means never-without-value; merged: identical to content.
Visual Hierarchy #1 → #4 (eye-priority order): #1 window rows → #2 cadence note → #3 Save → #4 Skip.
Content Zones Map (A/B/C/D): Action — Zone A context (moment choice + AST-004); Zone B input area + primary CTA; Zone C unused; Zone D navigation (system back).
ASCII layout with component references:
```
+-- safe top -------------------+
|  [AST-004 day arc 16:9]        |
|  ( ) Morning                   |
|  ( ) Midday                    |
|  (*) Evening (default)         |
|  ( ) Night                     |
|  [Component: Picker §5.3]      |
|  One gentle reminder daily.    |
|  [Save ...................]    |
|  [Component: Primary Button §3.1]
|  Skip                          |
|  [Component: Secondary Button §3.2]
+-- safe bottom ----------------+
```
Component list citing _common-components.md §X.Y: Picker §5.3 (window rows); Primary Button §3.1 (Save); Secondary Button §3.2 (Skip).
Layout variants (≥1 for Medium/Dense): Light screen — one layout.
Task path (condensed): view (default marked) → tap row (optional) → Save → `WF-005`; Skip → `WF-005` default; back → `WF-003`, kept.
State sequence (condensed): First Visit (default) / Returning (kept) / Error (`save_failed` inline + retry) / Loading (N/A — instant) / Empty (N/A — default always) / Success (`WF-005`) / Disabled (N/A — nothing disables).
Visibility tiers (condensed): picker IMMEDIATE; note + Skip SECONDARY; Save CONTEXTUAL.
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Loading/Empty/Disabled N/A with reason above).
Touch-target row: rows 44pt; Save 44pt; Skip 44pt hit (ladder §1.8).
Thumb-zone placement: Save in lower-middle reach; rows swept by thumb (law 9–10).
Meaning-group cap: 3 groups (choice, policy, exits) — under ~4 (Cowan).
Link/CTA color: single app-wide CTA behavior; Skip is a secondary button, never link-colored (§16 discipline).
a11y notes: rows expose selected state + VoiceOver position (2 of 4) per _app-wide-patterns.md §1.1; Dynamic Type to 200% per §1.2; contrast 4.5:1 / 3:1 per §1.3; no motion per §1.4; keyboard operable per §1.9; touch ladder §1.8.
Entry/Exit: in: `WF-003`. Out: `WF-005`. Back: `WF-003` (selection preserved).
Cross-references: Source UC `UC-003` (PRD §5) + Source EI `EI-007` (DD §2) + Owner F `F-003`, `F-006` (frozen map) + Owner FS `FS-004`.
