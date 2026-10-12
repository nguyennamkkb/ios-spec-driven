# WF-013 Edit Entry

**Screen**: `WF-013`

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD Product Truth) | Source EI (DD EI Annex) | Owner function (frozen map) | Archetype (DD-driven) | FS Visibility drives WF tiers |
|---|---|---|---|---|---|---|---|
| WF-013 | Edit Entry | FS-013 | UC-003 | EI-008 | F-006 | Action | IMMEDIATE: prefilled mood editor; CONTEXTUAL: context editors; SECONDARY: timestamp row; PROGRESSIVE: Save; RARE: discard |

## §A. Domain + Sources

- **Domain scope**: G7 prefilled correction editor. Mood plus tags plus meters plus journal plus timestamp adjustment constrained to the 30-day window, with Save enabled only on a valid change and an unsaved-changes guard on exit.
- **Source UC**: UC-003 (edit and delete, PRD Product Truth G7). **Source EI**: EI-008 (object reading is headline-first: current values headline first, editable fields below). **Owner function**: F-006 edit saved entry.
- **Selected direction First Glance (from Design Direction)**: Sunny Pinboard corrects headline-first: the mood fix dominates because wrong-mood taps are the common regret and drive chart recompute.
- **Wireframe structural interpretation**: Prefilled mood selector headlines; context editors follow with changed rows marked; timestamp row sits quiet; journal correction plus Save plus guarded discard close the screen.
- **EI-008 Scan Trace**: 1. Focal (prefilled mood editor) → 2. Supporting (context editors, timestamp) → 3. Decision (what changes) → 4. Primary action (Save) → 5. Peripheral (discard with guard).
- **Wireframe compositional mapping**: Mood zone realizes steps 1 and 3; context plus timestamp realize step 2; bottom zone realizes steps 4 and 5.
- **Screen Value Contract**: Primary value is a corrected entry with recomputed charts. Minimum evidence is prefilled editors with change marking. Supporting information is validation messages and the guard. Deferred information is detail review (WF-012). Dominant information carrier is an editor (prefilled correction form).
- **Entry**: WF-012 Edit control carrying the entry identifier, all editors prefilled. **Exit**: Save to WF-012 with updated values; discard to WF-012 unchanged via the guard.
- **Archetype**: Action. **Density**: Light. **Importance**: Supporting.

## §B. Divergent Composition Concepts

- **Concept A — Mood-led correction (selected)**: Prefilled mood selector dominates; context editors mirror the check-in order beneath; timestamp row stays compact; Save pins the bottom with discard as a quiet guarded link. Interaction model is tap-to-correct with inline validation. Hierarchy is regret-ordered (common fix first). Disclosure is immediate for mood, contextual for the rest. Navigation is companion editor with guarded return. Mental model is correction-centric (fix what was wrong).
- **Concept B — Timestamp-led correction**: Date-time correction headlines with a large picker; mood compresses to a preset row. Interaction model is pick-date-first with tap accessories. Hierarchy is provenance-first. Disclosure matches Concept A. Navigation matches Concept A. Mental model is ledger-centric (file it on the right day). Rejected direction: wrong-day entries are rare while wrong-mood taps are the common regret; leading with the timestamp optimizes for the exception and buries the fix users actually come for.

## §C. Low-Fi Structural Evidence

- **FS-013 / Concept-A / lowfi**: Checked. Distinctness holds (only prefilled correction editor with change-gated Save). Neutrality holds. EI fidelity holds (current values headline, fields below). UC fidelity holds (prefill everything, 30-day window, valid-change gating, guard, chart recompute on return).
- **FS-013 / Concept-B / lowfi**: Checked. Distinctness holds (timestamp-dominant editor exists nowhere else). Neutrality holds. EI fidelity is weak (exception path outranks the common fix). UC fidelity holds mechanically.
- **Candidate selection input**: Concept A wins on EI fidelity and regret order; Concept B archived. No WF allocation at this stage.

## §D. Functional Prototype Sprint

Prototype the winner only: interaction is non-trivial and state-heavy (prefill-plus-change tracking, gated Save, window validation, guard interleaving, recompute wait). Static drawings cannot prove the gating interleaving.

- **Prototype-A (Concept A) Function Visibility Matrix**: Prefilled mood editor is IMMEDIATE (dominant edit driving chart recompute; frequency is per correction, importance is data-quality-defining). Context editors are CONTEXTUAL (ride along with the mood fix). Timestamp row is SECONDARY (rare wrong-day path). Save is PROGRESSIVE (commit enabled only on valid change). Discard is RARE (guarded escape, never accidental).
- **Prototype-A State Sequence**: P0 prefilled (Save disabled, no changes) → P1 changing (changed rows marked, Save enabled when valid) → P2 saving (Save waiting, charts recomputing) → P3 returned (WF-012 updated). Validation branch: P1 → P1v out-of-window message with row focus, Save held → P1 corrected → P2. Guard branch: P1 with changes → back intent → guard choice (keep editing returns to P1, discard exits unchanged). Failure branch: P2 → P2f inline message plus retry with edits preserved → P2.
- **Prototype-A Task Path**: Correct path is change plus 1 tap Save; timestamp path adds the picker; abandon path is discard through the guard (2 taps by design). All steps are single-pointer taps and typing; picker items are tap-selectable; no multipoint gesture exists, so no alternative path is owed. No dead ends: validation holds with focus; failure retries with edits intact; the guard always offers keep-editing.
- **Function Placement + Disclosure Model**: All editors visible with scroll; changed rows mark inline; guard discloses only on back-with-changes; entered data redisplays across guard cycles and validation cycles.
- **Risks**: Discoverability risk is low (prefill shows everything). Density risk is low. Power-user cost is low (single-field fixes skip the rest). Accessibility risk is change-marking announcement (never by marker alone), mitigated per §G. Implementation complexity is medium (change tracking plus gating plus guard).
- **Cross-links**: Save and discard both return to WF-012. No other screen links are required here.

## §E. Prototype Comparison

- **Prototype-A critique**: Strengths are regret order (common fix first) and safe gating (invalid saves impossible, abandonment guarded). Weakness is scroll length with all editors open, accepted because prefill review needs the full object visible.
- **Remove 30% Stress Test**: Attempted removal of the timestamp row and the discard link (system-back only). Result: the timestamp row stays (wrong-day logging needs its rare path) and discard stays (explicit abandonment beats ambiguous back behavior). What improves is compactness; what regresses is correction coverage and exit clarity, so both stay — instead context editors start collapsed to their current values with one-tap expansion.
- **Power User Stress Test**: Single-field correctors change one value and Save without touching the rest; collapsed context bands expand only on demand; guard never fires on unchanged exits. Nothing repeated is buried. Passes.
- **Recommendation**: Approve Prototype-A with collapsible context bands.

## §F. UX Direction Gate

- **Evidence reviewed**: Concept rationale (§B) plus Low-Fi structural evidence (§C) plus prototype state evidence with visibility matrix (§D) plus stress tests (§E).
- **Decision**: Approve Prototype-A, allocate WF-013.
- **Research law citations**: Hick-Hyman law (one enabled commit plus one guarded exit keep the decision set minimal, which justifies collapsing secondary editors); Fitts law (44pt chips plus 48pt meter grabs plus 52pt Save keep correction targets near the thumb); Cowan 2001 (mood, context, timestamp, Save read as four groups with context collapsed by default); Gestalt similarity (changed-row marking pairs marker plus label, never marker alone); WCAG SC 2.5.1 (tap-only correction needs no gesture equivalent); Apple HIG (44pt floors, confirmation for destructive-adjacent discard, keyboard-avoidance for journal).
- **No silent override**: Regret-ordered correction composition realizes EI-008 exactly.

## §G. Approved Wireframes

Screen value sentence: Edit entry prefills the whole object, enables Save only on a valid change, and guards abandonment so no correction is lost by accident.
Primary meaning and action: Meaning is what changes; action is Save (discard guarded).
Minimum evidence visible now: Prefilled mood plus context plus timestamp plus journal plus Save (disabled until change) plus discard.
Supporting and deferred information: Supporting is change marks, validation messages, and the guard; deferred is detail review (WF-012).
Dominant information carrier: Editor (prefilled correction form).
Grouping map and relationship type: Mood editor groups by similarity as the headline question; context bands group by proximity as one correction unit with per-band expansion; timestamp separates by distance as the rare path; Save plus discard group by proximity as the terminal pair with guard semantics on discard.
Container inventory with justification: No cards; editors justify per _common-components.md §10.3 (chips), §9.4 (meters), §5.1 (journal), §7.1 (timestamp row); a card around the form would be decorative nesting without a semantic boundary.
Open-space role: Open space separates the headline fix (mood) from accompanying corrections so single-field users feel done early, and cushions Save against accidental taps.
Overload / long-content strategy: Context bands collapse to current values with expansion; journal clamps with growth cap; Save pins above the keyboard; Dynamic Type growth to 200% scrolls editors with Save pinned.
Empty-state value and next action: Editors always prefill, so no empty collection exists; the analog is First Visit (prefilled, Save disabled) versus Returning (re-entry after guard restores in-progress changes); both mark changes identically.
Visual Hierarchy #1 → #4 (eye-priority order): #1 prefilled mood editor; #2 context editors; #3 timestamp row; #4 Save control with discard peripheral.
Content Zones Map (A/B/C/D): Action archetype — Zone A context/summary (entry reference plus window note); Zone B input area plus primary CTA (editors plus Save); Zone C not required; Zone D navigation (back with guard, discard).
ASCII layout with component references:
```
+--------------------------------------+
|  [Component:navBar §1] Edit back+G   |
|  [Component:moodEdit §10.3] prefill  |
|  [Component:ctxBand §9.4] collapsed  |
|  [Component:timeRow §7.1] date+time  |
|  [Component:journalEdit §5.1] prefill|
|  [Component:fieldMsg §8.3] if invalid|
|  [Component:btnSave §3.1] gated      |
|  [Component:discardLink §16] guarded |
+--------------------------------------+
```
Component list citing _common-components.md §X.Y: navBar per §1 Nav Bar (modal variant with guard on back); moodEdit per §10.3 Tag/Chip (single-select prefilled); ctxBand per §9.4 Stepper value display with collapsible bands; timeRow per §7.1 List Row; journalEdit per §5.1 Text Field (prefilled); fieldMsg per §8.3 Inline Error; btnSave per §3.1 Primary Button with valid-change gating; discardLink per §16 Link discipline with guard semantics.
Layout variants (≥1 for Medium/Dense): Light density ships one layout; small-height variant collapses all context bands by default with Save pinned; landscape variant places mood plus timestamp left and journal right with Save pinned bottom-right.
State matrix (7 states): First Visit shows prefilled editors with Save disabled; Returning restores in-progress changes after guard cycles; Loading shows Save waiting while the edit persists and charts recompute; Error shows the message plus retry with edits preserved; Empty is not applicable (prefill always) and renders as content; Success returns with the updated entry and toast confirmation; Disabled shows Save held (no valid change or out-of-window) at full size with the blocking row focused.
Touch target notes: Every tappable meets the ladder (quick-ref 44 to 48 dp/pt, minimum 24px, ideal about 9 to 10mm); chips pad to 44pt; meter grabs span 48pt; timestamp row is 52pt; Save is 52pt; discard pads to a 44pt row per _app-wide-patterns.md §1.8.
Thumb-zone placement: Save sits lower-middle in thumb reach; mood editor fills the mid-screen band; discard keeps separation below Save; no top action needs a fallback (back carries the guard).
Meaning-group cap: Four groups maximum (mood, context, timestamp-plus-journal as one correction unit, terminal pair) within the Cowan limit; collapsed bands protect the cap.
Link/CTA discipline: The single app-wide link color appears only on drill accessories, Save, and the discard link; change marks pair marker plus text label, never marker alone.
Entry / Exit points: Entry is WF-012 Edit control with the entry identifier; exits are WF-012 (Save updated or discard unchanged, both guarded appropriately).
Cross-references: Source UC UC-003; Source EI EI-008; Owner function F-006.
a11y notes: VoiceOver announces prefilled values with change state ("Energy 4, changed") and reads validation plus guard choices per _app-wide-patterns.md §1.1; touch targets per §1.8 (44pt floor, 8pt spacing); contrast 4.5:1 small text and 3:1 large text per §1.3; Dynamic Type to 200% per §1.2 with pinned Save; Reduce Motion uses fades for band expansion per §1.4.
Reactions: Change pairs [Haptic §3.0 Selection] with [Transition §4.2 Ease]; Save pairs [Toast §2.1] with [Haptic §3.4 Success]; out-of-window pairs [Inline Error §2.3] with [Haptic §3.5 Warning]; guard pairs [Confirm Dialog §1.2] with [Haptic §3.2 Medium]; save failure pairs [Inline Error §2.3] with [Recovery §5.2 Retry button].
