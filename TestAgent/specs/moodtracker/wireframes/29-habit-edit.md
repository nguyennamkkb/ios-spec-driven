# Wireframe — WF-029 Habit Edit

**Screen**: `WF-029`
**Owner FS**: `FS-029` Habit Edit | **Source UC**: UC-013, UC-014 | **Source EI**: EI-005 | **Owner F**: F-026 | **Archetype**: Management | **Importance**: Supporting | **Density**: Light | **Group**: g4

## §A. Domain + Sources

Domain scope: G4 Habits and Streaks — rename, retarget, and archive management for one existing habit, entered from either detail surface.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-029 | Habit Edit | FS-029 | UC-013, UC-014 | EI-005 | F-026 | Management | IMMEDIATE: save control; CONTEXTUAL: current values section; RARE: archive section |

**Selected direction First Glance (from Design_Direction)**: streak and progress persist as ambient proof and never alarm.
**Wireframe structural interpretation**: stored values render as visible truth above the edits; the save commit dominates; archive sits deliberately apart and quiet so routine renames never feel destructive.

**EI-005 Scan Trace**: 1. Focal (save commit) → 2. Supporting (prefilled current values) → 3. Decision (rename or retarget or archive) → 4. Primary action (save tap) → 5. Peripheral (archive/restore).
**Wireframe compositional mapping**: Zone B carries the editable list plus the commit; Zone D carries navigation plus the separated archive affordance.

**Screen Value Contract**: primary value is safe revision of a habit without losing history; minimum evidence is prefilled name, icon, target, and reminder; supporting information is the archive state line; deferred information is month proof on WF-027. Dominant carrier is the prefilled editor list.

Entry: from WF-026 Habit Detail Weekly or WF-027 Habit Detail Monthly via edit control with habit param. Exit: save returns to origin with updated values; archive returns to WF-025 with the habit retired.

## §B. Divergent Composition Concepts

Concept A — Truth-against-edit list (composition: vertical list; interaction: tap-to-edit rows with inline controls; hierarchy: prefilled values first, save last, archive separated by space and wording; disclosure: archive visible but de-emphasized; navigation: modal from either detail; mental model: object-centric record). Save enables only when a value differs from stored.

Concept B — Split edit-and-danger screens (composition: two zones with a hard divider and archive behind a confirmation gate on the same screen; interaction: same row editing but archive requires an explicit confirm control; hierarchy: save focal, archive fenced; disclosure: archive details collapsed until tapped; navigation: same origin; mental model: guided with guarded end-of-life). Differs from A on disclosure (collapsed vs visible archive), interaction cost (confirm gate vs direct tap with progress), and grouping (fenced zone vs spaced section).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on archive treatment; neutral; EI-005 fidelity holds (calm revision, archive quiet); UC-013 plus UC-014 fidelity holds (rename, retarget, archive, restore all reachable). Pass.

Concept B check: structurally distinct (collapsible danger zone); neutral; EI-005 fidelity holds; UC fidelity holds with one extra tap on the rare path. Pass with cost note confined to the rare path.

Candidate selection input: prototype Concept A; Concept B loses because collapsing the archive section hides restore for archived habits, while Concept A shows restore plainly in the same separated place.

## §D. Functional Prototype Sprint

Prototype: FS-029 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here dirty-tracking enablement plus archive/restore duality plus history-preserving guarantees make the commit path state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Edit-archive habit (F-026) save edits | IMMEDIATE | medium | high | confirm zone | single commit for rename and retarget |
| Current values prefill | CONTEXTUAL | high | high | editable list | stored truth the edits are judged against |
| Archive habit | RARE | low | medium | separated section | end-of-life path, never competing with edit |
| Restore habit | RARE | low | medium | same separated section | recovery path for archived rows |

State Sequence: P0 entry with habit param → P1 Loading (skeleton over prefilled rows, never another habit's values) → P2 Success content (prefilled rows, save disabled until dirty) → P3 edit makes save enabled → P4 save tap with [Progress Inline §2.7] → P5 return to origin with updated values plus [Toast §2.1] and [Haptic §3.4 Success]. Archive path: tap archive with [Haptic §3.3 Heavy] → return to WF-025 with habit retired plus undo-capable toast [Recovery §5.1 Undo toast]. Failures keep edits intact with [Recovery §5.2 Retry button].

Task Path: rename path is edit name → save (2 steps); retarget path is step target → save; archive path is tap archive → done with undo window. No gesture-only step; all actions are single-pointer taps.

Function Placement + Disclosure Model: prefilled rows stay visible; save stays anchored; archive stays separated and quiet; restore replaces archive when archived; no separate screen needed.

Risks: accidental archive during rename (mitigated by separation plus wording plus undo); dirty-state confusion (mitigated by save enabling only on change); stale prefill (mitigated by skeleton-first load).

## §E. Prototype Comparison

Concept A critique: strengths are visible truth plus plainly placed restore; weakness is archive visibility inviting curiosity taps, contained by separation and undo. Concept B critique: strengths are a fenced rare path; weaknesses are hidden restore and an extra tap on recovery.

Remove 30% stress test: removed the reminder-time row from the edit form (kept on WF-028 creation values, editable via re-pick inline only when tapped) and dropped the restore explainer line to a bare control; rename plus target plus save plus archive remain. Result: everyday revision intact; rare-path guidance thinned without losing reachability.

Power User stress test: rapid retarget (3→5 days) is step plus save with no confirm gate; repeated edits keep save in the same position; archive never intercepts the save thumb path. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Restore findability | plain | collapsed, extra tap |
| Accidental archive risk | low with separation | lowest, but hides recovery |
| Save enablement clarity | dirty-tracked, clear | same |

Recommendation: Concept A wins; allocated as WF-029.

Seven-state coverage: First Visit shows prefilled rows with a one-line edit invitation; Returning reloads stored truth fresh; Error shows retry card or inline save error; Loading shows row skeletons; Empty never occurs structurally (edit always targets an existing habit); Success returns with toast; Disabled covers save-until-dirty and archive-while-active-only.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-029. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt separation (archive apart by space, not just wording); Hick's law (one commit, rare path demoted); Cowan cap (3 groups); Fitts's law (save 52pt in thumb band, archive separated from frequent zone); WCAG touch and contrast floors; Apple HIG destructive-action separation. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-029 revises a habit's name, icon, target, and reminder, or retires and restores it, without losing history.
Primary meaning and action: stored truth under revision is the meaning; the save control is the action.
Minimum evidence visible now: prefilled name, icon, target days, reminder, save control.
Supporting and deferred information: supporting is the archive state line; deferred is monthly proof on WF-027 and streak totals on WF-034.
Dominant information carrier: prefilled editor list with dirty-tracked commit.
Grouping map and relationship type: current-values rows group by common region as one record; save stands alone by separation as the commit; archive groups apart by distance plus wording as the deliberate end-of-life zone.
Container inventory with justification: one container for the editable record (semantic boundary) plus one separated container for archive/restore (interaction boundary for destructive intent); no nesting; save unboxed and anchored.
Open-space role: wide space between save and archive enforces deliberate intent; space above the keyboard keeps commit reachable.
Overload / long-content strategy: Light density fits without scroll at default size; large text scrolls the list with save pinned.
Empty-state value and next action: no structural empty state; an unresolvable habit routes to Error with Retry, never to a blank layout.
Visual Hierarchy #1 → #4 (eye-priority order): #1 save control; #2 prefilled name and target rows; #3 icon and reminder rows; #4 archive/restore section.
Content Zones Map (A/B/C/D): Management archetype — Zone B Actionable List (editable rows); Zone D Navigation plus separated archive bar plus edit affordance; Zone A and Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; prefilled rows [Component:listRow §7.1]; name input [Component:textField §5.1]; icon options [Component:tag §10.3]; target stepper [Component:stepper §9.4]; save control [Component:btnPrimary §3.1]; archive control [Component:btnDestructive §3.3] with separation; restore control [Component:btnSecondary §3.2] when archived; row skeletons [Component:skeleton §12.4].
Component list citing _common-components.md §X.Y: navBar §1, listRow §7.1, textField §5.1, tag §10.3, stepper §9.4, btnPrimary §3.1, btnDestructive §3.3, btnSecondary §3.2, skeleton §12.4.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where rows grow and the list scrolls with save pinned above the keyboard.
State matrix (7 states): First Visit — prefilled rows plus edit invitation; Returning — fresh stored truth; Error — retry card or inline save error; Loading — row skeletons; Empty — none structurally (stated); Success — return plus toast; Disabled — save-until-dirty, archive gated by active state.
Touch-target row: editable rows 44pt minimum; icon options 44pt; stepper buttons 44pt; save 52pt; archive and restore 44pt with separation from save; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: save in the lower-middle thumb band; archive placed away from the frequent save zone with extra separation per the dangerous-control rule.
Meaning-group cap: 3 groups (values, confirm, archive) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on save and retry with identical commit behavior; destructive styling is reserved for archive and never reused decoratively.
a11y notes: VoiceOver order values → save → archive per _app-wide-patterns.md §1.1; Dynamic Type to 200% with pinned save per §1.2; text contrast 4.5:1 and large-action contrast 3:1 per §1.3; all controls at 44pt minimum with 8pt spacing per §1.8.
Entry / Exit points: entry from WF-026 and WF-027; exit to origin on save, to WF-025 on archive.
Cross-references: Source UC UC-013, UC-014; Source EI EI-005; Owner F F-026.
