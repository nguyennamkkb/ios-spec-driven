# Wireframe — WF-033 Reminder Create Edit

**Screen**: `WF-033`
**Owner FS**: `FS-033` Reminder Create Edit | **Source UC**: UC-017 | **Source EI**: EI-008 | **Owner F**: F-029 | **Archetype**: Action | **Importance**: Supporting | **Density**: Light | **Group**: g5

## §A. Domain + Sources

Domain scope: G5 Widgets and Reminders — single-schedule editor: fire time plus weekdays plus optional message plus quiet-hours note, ending in save or delete.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-033 | Reminder Create Edit | FS-033 | UC-017 | EI-008 | F-029 | Action | IMMEDIATE: save control; CONTEXTUAL: time section; SECONDARY: message section; RARE: delete control |

**Selected direction First Glance (from Design_Direction)**: object reading is headline-first — the current schedule dominates, edit controls sit below.
**Wireframe structural interpretation**: the time-plus-weekdays headline leads as the schedule object; message and quiet-hours refine beneath; save anchors the thumb band; delete stays rare and separated.

**EI-008 Scan Trace**: 1. Focal (schedule headline) → 2. Supporting (time and weekday inputs) → 3. Decision (message and silence behavior) → 4. Primary action (save tap) → 5. Peripheral (delete).
**Wireframe compositional mapping**: Zone A carries the context summary (existing schedule or creation defaults); Zone B carries the input area plus the primary CTA; Zone D carries navigation only.

**Screen Value Contract**: primary value is an armed nudge schedule in one pass; minimum evidence is time, weekdays, and save; supporting information is message text and the quiet-hours explainer; deferred information is the armed inventory on WF-032. Dominant carrier is the schedule editor flow.

Entry: from WF-032 via add (blank) or via row (with reminder param). Exit: save returns to WF-032 with the schedule armed; delete returns with the reminder removed; cancel returns unchanged.

## §B. Divergent Composition Concepts

Concept A — Headline-schedule editor (composition: schedule headline, then time row plus weekday options, then message plus quiet-hours note, then anchored save with separated delete; interaction: picker row plus option taps; hierarchy: schedule first, refinement second, commit last; disclosure: delete visible but fenced by separation; navigation: modal from WF-032; mental model: object-centric schedule). Save enables only with time plus one weekday.

Concept B — Day-grid celebrator (composition: seven-day grid hero above compact time and message rows; hierarchy: weekday design first, arming second; disclosure: message collapsed until schedule set; navigation: same origin; mental model: outcome-centric routine design). Differs from A on hierarchy (days first vs schedule headline first), disclosure (collapsed message vs visible refinement), and carrier (grid vs headline line).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on headline order; neutral; EI-008 fidelity holds (schedule dominates, controls below); UC-017 fidelity holds (time, days, text, quiet-hours note, save, delete placed). Pass.

Concept B check: structurally distinct (day-grid hero); neutral; EI-008 fidelity weakens (routine play wins over the arming commitment); UC-017 quiet-hours-plus-nudge contract risks unsaved day arrangements. Pass with fidelity concern.

Candidate selection input: prototype Concept A; Concept B loses because calendar-first play invites arrangement without arming, breaking the schedule guarantee save provides.

## §D. Functional Prototype Sprint

Prototype: FS-033 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here weekday-set validation plus quiet-hours overlap note plus edit-versus-create duality make the commit path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Configure reminders (F-029) save | IMMEDIATE | medium | high | confirm zone | single commit arming the nudge |
| Time plus weekdays inputs | CONTEXTUAL | medium | high | schedule section | the schedule the save commits |
| Message plus quiet-hours note | SECONDARY | low | medium | refinement section | wording and silence after schedule settles |
| Delete reminder | RARE | low | medium | separated control | infrequent removal, never competing with save |

State Sequence: P0 entry blank (creation defaults) or prefilled (edit) → P1 content (edit shows skeleton while the record loads) → P2 time set via picker row with [Haptic §3.0 Selection] → P3 weekdays tapped → P4 message typed with entered data redisplayed → P5 save enabled (time plus non-empty weekdays) → P6 save tap with [Progress Inline §2.7] → P7 return to WF-032 armed plus [Toast §2.1] and [Haptic §3.4 Success]. Quiet-hours overlap shows the explainer line stating the nudge waits. Failures keep values with [Recovery §5.2 Retry button]; revoked permission shows guidance preserving values ([Recovery §5.5 Soft block] pattern).

Task Path: set time → pick days → save (3 steps); message optional; delete path is tap delete → done. All steps are single-pointer taps; no gesture-only step.

Function Placement + Disclosure Model: schedule stays visible; message stays secondary; quiet-hours note appears contextually on overlap; delete stays rare and separated; no separate screen needed.

Risks: zero-weekday save attempts (mitigated by disabled save plus inline error); quiet-hours confusion (mitigated by overlap explainer); edit-load failure (mitigated by error card with Retry).

## §E. Prototype Comparison

Concept A critique: strengths are schedule-first commitment with refinement visible; weakness is a taller form, fine at Light density. Concept B critique: strengths are routine-design delight; weaknesses are hidden message and unarmed arrangements.

Remove 30% stress test: removed the custom-message input from first glance into an optional collapsed row and dropped the quiet-hours note to overlap-only display; time plus weekdays plus save remain. Result: arming intact; wording refinement deferred one tap for the minority customizing text.

Power User stress test: cloning a schedule (second reminder, same days) keeps weekday defaults from the last save so only time changes; save stays thumb-anchored; no sheet per reminder. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Taps to arm | 3–4 | 4–6 |
| Message visibility | visible refinement | collapsed |
| Unarmed-arrangement risk | none | present |

Recommendation: Concept A wins; allocated as WF-033.

Seven-state coverage: First Visit shows defaults with a one-line purpose; Returning keeps last-used days as defaults for creation; Error shows retry card (load) or inline error (save); Loading shows skeletons for edit loads (creation renders instantly); Empty never applies structurally (blank defaults are normal content); Success returns armed with toast; Disabled covers save-until-valid and permission-revoked guidance.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-033. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt similarity (weekday options share one treatment); Hick's law (one arming CTA, delete rare); Cowan cap (3 groups); Fitts's law (weekday options 44pt, save 52pt in thumb band); WCAG touch and contrast floors; Apple HIG picker minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-033 arms one nudge through fire time, weekdays, optional message, and quiet-hours awareness in a single schedule-led pass.
Primary meaning and action: the pending schedule is the meaning; the save control is the action.
Minimum evidence visible now: schedule headline, time row, weekday options, save control.
Supporting and deferred information: supporting is message text and the quiet-hours explainer; deferred is the armed inventory on WF-032.
Dominant information carrier: schedule editor flow with terminal commit.
Grouping map and relationship type: time row groups with weekdays by common region as one schedule; message groups with quiet-hours note by similarity as refinement; save stands alone by separation; delete separates further as the rare path.
Container inventory with justification: one container for the schedule (semantic boundary of when) plus one for refinement (semantic boundary of what and silence); save unboxed and anchored; delete fenced by distance.
Open-space role: space between schedule and refinement marks commitment-versus-wording; space above save isolates arming.
Overload / long-content strategy: Light density fits without scroll at default size; large text wraps weekdays to two rows and scrolls with save pinned above the keyboard.
Empty-state value and next action: blank creation defaults are normal starting content; the next action is picking a time, with save disabled until days are chosen.
Visual Hierarchy #1 → #4 (eye-priority order): #1 schedule headline; #2 time row plus weekday options; #3 message plus quiet-hours note; #4 save control.
Content Zones Map (A/B/C/D): Action archetype — Zone A Context/Summary (existing schedule or defaults); Zone B Input Area plus Primary CTA (schedule, refinement, save); Zone D Navigation (delete fence plus cancel chrome); Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; schedule headline; time row [Component:picker §5.3]; weekday options [Component:checkbox §9.2]; message input [Component:textField §5.1]; quiet-hours note; save [Component:btnPrimary §3.1]; delete [Component:btnDestructive §3.3] separated; inline error [Component:inlineError §8.3].
Component list citing _common-components.md §X.Y: navBar §1, picker §5.3, checkbox §9.2, textField §5.1, btnPrimary §3.1, btnDestructive §3.3, inlineError §8.3, progressInline §8.7.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where weekdays wrap and the form scrolls with save pinned.
State matrix (7 states): First Visit — defaults plus purpose; Returning — last days kept for creation; Error — retry card or inline save error; Loading — skeletons for edit loads; Empty — not structural (stated); Success — return armed plus toast; Disabled — save-until-valid plus permission guidance.
Touch-target row: time row 44pt; weekday options 44pt minimum; message input 44pt; save 52pt; delete 44pt separated; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: save in the lower-middle thumb band; weekday options centered for thumb reach; delete away from the save zone.
Meaning-group cap: 3 groups (schedule, refinement, confirm) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on save and retry with identical commit behavior; destructive styling stays reserved for delete.
a11y notes: weekday options carry labels announcing selected days per _app-wide-patterns.md §1.1; Dynamic Type to 200% with pinned save per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all controls at 44pt minimum with 8pt spacing per §1.8.
Entry / Exit points: entry from WF-032 via add or row; exit to WF-032 on save, delete, or cancel.
Cross-references: Source UC UC-017; Source EI EI-008; Owner F F-029.
