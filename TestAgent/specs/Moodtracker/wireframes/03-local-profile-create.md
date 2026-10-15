# `WF-003` Local Profile Create — `wireframes/03-local-profile-create.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-003-local-profile-create.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: optional identity capture (beat 2 of 5); everything optional, anonymous by default.
- Source UC: `UC-002` (PRD §5) + Source FS: `FS-003` + Source EI: `EI-007` (one promise per screen: one identity ask) + Owner F: `F-002`, `F-006` (frozen map).
- First Glance (structural): the nickname field owns the viewport with the keyboard path open; reassurance sits beneath the decision, never above it.
- Scan trace mapping: 1. Focal: nickname field → 2. Supporting: age-band selector → 3. Decision: name myself or skip → 4. Action: Save / Skip → 5. Peripheral: privacy reassurance.
- Value contract: identity without account; minimum evidence is the empty field plus the no-account sentence; typed text redisplayed on return (deferred: nothing).
- Entry/Exit: in from `WF-002`; out to `WF-004` on Save or Skip; back to `WF-002` (typed text preserved).
- Archetype: Action (input area + primary CTA; Zone C unused) · Density: Light (2 zones).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G2 — one promise per screen, quiet secondary actions).

## §B. Composition

Vertical stack, task-centric (one ask, one decision). Interaction model: tap + type (keyboard adjusts view; Done/Next on keyboard). Hierarchy: field > selector > reassurance > Save > Skip. Disclosure: simultaneous (all optional inputs visible; no wizard inside the beat). Content relationship: object with controls attached (identity object + its two inputs). Navigation: forward replace; back preserves state. Mental model: guided (one ask, explicit skip). Information carrier: the input pair itself. Value pacing: context-first (the ask) with the reassurance as supporting context. Grounding: Jakob (mobile forms redisplay entered data across steps — typed text survives back-and-forth); Fitts (Save in thumb reach, Skip 44pt hit); Hick (two inputs only, both optional).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- Hero slot: single-figure identity illustration → `AST-003` (role illustration, aspect 3:4, cited in §G ASCII slot).

## §D. Interaction Walkthrough

- Task path: focus nickname → type (optional) → pick band (optional) → tap Save → `WF-004`; or tap Skip → `WF-004` anonymous. Single-pointer: tap only (picker rows, no drag path).
- State sequence: First Visit (empty defaults) / Returning (redisplayed text) → Success (`WF-004`); on `nickname_too_long`: inline error, stay; on `save_failed`: inline + retry, text preserved.
- Visibility tiers: field IMMEDIATE; selector + Save CONTEXTUAL; reassurance + Skip SECONDARY (FS matrix drives tiers).
- Function placement: `F-002` inline (the form IS the beat); `F-006` as quiet Skip (visible, never trapped); keyboard behavior per §G (never covers field or Save).

## §E. Verification Notes

- Remove 30%: removing the age band would lose crisis-routing tailoring for one less decision — kept as CONTEXTUAL; removing reassurance would cost the no-account trust — kept as one line.
- Power User: one-time beat; Save path is two taps from entry with defaults untouched.

## §F. UX Direction Gate

- Decision: Approve. Laws cited: Jakob (redisplay entered data); Fitts (thumb-reach Save); WCAG SC 3.3.1/3.3.3 (inline error identification + suggestion); Apple HIG data entry (keyboard type per field, explicit Skip — never trapped).
- mode=review (lowfi substance): evidence complete (field + selector + reassurance + two exits), neutral styling, structure distinct from permission beats, EI-007/UC-002 fidelity holds. No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-003`
Screen value sentence: A local identity with no account, captured optionally in one beat.
Primary meaning and action: Who this diary belongs to (optionally); action is Save or Skip.
Minimum evidence visible now: The empty nickname field plus the no-account sentence.
Supporting and deferred information: Age-band selector (supporting); nothing deferred.
Dominant information carrier: The input pair (field + selector).
Grouping map and relationship type: Task stack (ask → reassurance → exits); relationship is ask-then-decide.
Container inventory with justification: No containers — field and selector are L2 control boundaries; reassurance is L0 editorial text. [Component: Text Field §5.1] [Component: Picker §5.3] [Component: Primary Button §3.1] [Component: Secondary Button §3.2].
Open-space role: Breathing room around the field so the ask reads as optional, not a demand.
Overload / long-content strategy: N/A (two inputs + two exits; keyboard growth handled by view adjustment, never by scrolling the CTA away).
Empty-state value and next action: N/A — empty inputs are the valid default; merged: identical to content.
Visual Hierarchy #1 → #4 (eye-priority order): #1 nickname field → #2 age-band selector → #3 reassurance + Save → #4 Skip.
Content Zones Map (A/B/C/D): Action — Zone A context (identity ask + AST-003); Zone B input area + primary CTA; Zone C unused (non-narrative); Zone D navigation (system back).
ASCII layout with component references:
```
+-- safe top -------------------+
|  Nickname [______________]     |
|  [Component: Text Field §5.1]  |
|  Age band: ( ) row tap x5      |
|  [Component: Picker §5.3]      |
|  [AST-003 identity figure 3:4] |
|  No account, stays on device.  |
|  [Save ...................]    |
|  [Component: Primary Button §3.1]
|  Skip                          |
|  [Component: Secondary Button §3.2]
+-- safe bottom (keyboard adjusts)
```
Component list citing _common-components.md §X.Y: Text Field §5.1 (nickname); Picker §5.3 (age band); Primary Button §3.1 (Save); Secondary Button §3.2 (Skip); Inline Error §8.3 (validation); Progress Inline §8.7 (save flight).
Layout variants (≥1 for Medium/Dense): Light screen — one layout.
Task path (condensed): focus → type/pick (optional) → Save → `WF-004`; Skip → `WF-004` anonymous; back → `WF-002`, text redisplayed.
State sequence (condensed): First Visit (empty defaults) / Returning (redisplayed text) / Error (inline validation + save retry) / Loading (Save flight, form live) / Empty (N/A — emptiness is valid) / Success (`WF-004`) / Disabled (N/A — nothing disables; all optional).
Visibility tiers (condensed): field IMMEDIATE; selector + Save CONTEXTUAL; reassurance + Skip SECONDARY.
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Empty/Disabled N/A with reason above).
Touch-target row: field 44pt min height; picker rows 44pt; Save 44pt; Skip 44pt hit (ladder §1.8).
Thumb-zone placement: Save in lower-middle reach; field opens keyboard with Done/Next (no top action).
Meaning-group cap: 3 groups (ask, reassurance, exits) — under ~4 (Cowan).
Link/CTA color: single app-wide CTA behavior; Skip is a secondary button, never link-colored text (§16 discipline).
a11y notes: labels on both inputs (never placeholder-only) per _app-wide-patterns.md §1.1; Dynamic Type to 200% per §1.2; errors identified + suggested per §1.1/§1.3 (4.5:1 text); keyboard never covers field/CTA per §1.9; touch ladder §1.8.
Entry/Exit: in: `WF-002`. Out: `WF-004`. Back: `WF-002` (text preserved).
Cross-references: Source UC `UC-002` (PRD §5) + Source EI `EI-007` (DD §2) + Owner F `F-002`, `F-006` (frozen map) + Owner FS `FS-003`.
