# Wireframe — WF-032 Reminders List

**Screen**: `WF-032`
**Owner FS**: `FS-032` Reminders List | **Source UC**: UC-017 | **Source EI**: EI-006 | **Owner F**: F-030 | **Archetype**: Management | **Importance**: Supporting | **Density**: Light | **Group**: g5

## §A. Domain + Sources

Domain scope: G5 Widgets and Reminders — glanceable inventory of up to 3 armed reminders plus the conditional streak-nudge row plus the next-action add control.

Upstream Anchor trace:

| WF (to allocate) | FS screen | Owner FS | Source UC (PRD §5) | Source EI (DD §2) | Owner F (frozen map) | Archetype (DD-driven) | FS Visibility → WF tiers |
|---|---|---|---|---|---|---|---|
| WF-032 | Reminders List | FS-032 | UC-017 | EI-006 | F-030 | Management | IMMEDIATE: reminders section; CONTEXTUAL: add section; SECONDARY: streak-nudge section |

**Selected direction First Glance (from Design_Direction)**: empty states show the next action, never blank pastel.
**Wireframe structural interpretation**: the armed-or-not inventory wins first glance; the add control follows as the next action; the conditional nudge row sits apart as secondary explanation; zero reminders render guidance plus CTA, never a blank list.

**EI-006 Scan Trace**: 1. Focal (reminder rows) → 2. Supporting (enable switches) → 3. Decision (toggle, edit, or add) → 4. Primary action (switch flip or add tap) → 5. Peripheral (streak-nudge explainer).
**Wireframe compositional mapping**: Zone B carries the actionable list; Zone D carries navigation plus the add affordance in the thumb band.

**Screen Value Contract**: primary value is trust that nudges are armed; minimum evidence is rows with time, label, weekdays, and switch state; supporting information is the streak-nudge row; deferred information is schedule editing on WF-033 and quiet-hours config on WF-045. Dominant carrier is the inventory list.

Entry: from the More tab via reminders row; from Home via bell control. Exit: row tap opens WF-033 with reminder param; add opens WF-033 blank; back returns to origin with toggles applied immediately.

## §B. Divergent Composition Concepts

Concept A — Inventory-first list (composition: rows first, nudge row separated, add anchored last; interaction: switch flips inline, row tap drills; hierarchy: armed state first, creation second; disclosure: add visible only under the 3-reminder cap with limit guidance at cap; navigation: drill to WF-033; mental model: object-centric inventory). Toggles apply immediately with toast.

Concept B — Creation-led setup (composition: dominant add hero above a compact row stack; hierarchy: creation first, inventory second; disclosure: nudge row folded into settings link; navigation: same drill; mental model: outcome-centric setup). Differs from A on hierarchy (add first vs inventory first), pacing (setup-driven vs trust-driven), and nudge placement (folded vs separated row).

## §C. Low-Fi Structural Evidence

Concept A check: distinct on inventory dominance; neutral; EI-006 fidelity holds (empty renders guidance plus CTA); UC-017 fidelity holds (toggle, open, add, cap all placed). Pass.

Concept B check: structurally distinct (hero add vs list); neutral; EI-006 fidelity holds for empty but weakens the daily trust read (armed state demoted below a creation hero users outgrow after setup); UC-017 daily check costs a scroll. Pass with fidelity concern.

Candidate selection input: prototype Concept A; Concept B loses because creation-first layout buries the armed-or-not state that UC-017 succeeds on every quiet morning.

## §D. Functional Prototype Sprint

Prototype: FS-032 / Concept-A / winner-only (Supporting screens prototype the winner when interaction is non-trivial — here immediate-apply toggles plus cap-gated add plus permission-revoked guidance make the list state-heavy, so a prototype is required).

Function Visibility Matrix:

| Function | Tier | Frequency | Importance | Context | Reason |
|---|---|---|---|---|---|
| Toggle reminder (F-030) | IMMEDIATE | high | high | per row switch | the daily trust action, applied immediately |
| Open reminder editor (supporting F-029) | CONTEXTUAL | medium | high | row tap outside switch | reaches WF-033 once the inventory is understood |
| Add reminder (supporting F-029) | CONTEXTUAL | low | high | anchored section | next action while under cap |
| Streak-nudge state | SECONDARY | low | medium | separated row | conditional safety net for at-risk evenings |

State Sequence: P0 entry → P1 Loading (skeleton rows) → P2 Success content (rows plus nudge plus add-under-cap) → P3 switch flip animates with [Haptic §3.1 Light] then rests plus [Toast §2.1] → P4 row tap opens WF-033 immediately → P5 add tap opens WF-033 blank. Toggle failure restores prior state with [Recovery §5.2 Retry button]. Revoked permission shows the guidance row with a system-Settings control ([Recovery §5.5 Soft block] pattern) while the list stays readable.

Task Path: toggle path is 1 flip; edit path is 1 row tap; add path is 1 add tap. Cap path shows limit guidance instead of add. No gesture-only step; switches and rows are single-pointer taps.

Function Placement + Disclosure Model: rows stay visible; add stays anchored under cap; nudge stays secondary; permission guidance appears contextually; no separate screen needed beyond WF-033.

Risks: switch-versus-row tap collision (mitigated by switch capturing its own 44pt zone); cap confusion (mitigated by limit guidance); revoked-permission alarm (mitigated by calm guidance row, list readable).

## §E. Prototype Comparison

Concept A critique: strengths are one-glance armed state with immediate toggles; weakness is add competing for the last row, resolved by anchoring. Concept B critique: strengths are setup momentum; weaknesses are demoted trust state and a permanently loud hero after setup completes.

Remove 30% stress test: removed the per-row weekdays summary text (kept inside WF-033) and the nudge explainer line (kept as bare row); time plus label plus switch plus add remain. Result: inventory intact; detail deferred one tap to the editor where it belongs.

Power User stress test: toggling three reminders is three flips with no confirm gates; reordering needs no mode; add-to-armed loop (WF-033 save → back) lands on the refreshed list. Pass.

Comparison table:

| Criterion | Concept A | Concept B |
|---|---|---|
| Armed-state glance | immediate | below hero |
| Toggle cost | 1 flip | 1 flip |
| Post-setup noise | none | permanent hero |

Recommendation: Concept A wins; allocated as WF-032.

Seven-state coverage: First Visit shows rows with a one-line orientation; Returning restores switch states from the store; Error shows the retry card; Loading shows skeleton rows; Empty shows the next-action line plus add CTA; Success is the readable armed inventory; Disabled covers revoked-permission guidance (list readable, scheduling gated) and at-cap add.

## §F. UX Direction Gate

Decision: Approve Concept A as WF-032. Evidence complete: rationale plus Low-Fi (§C) plus prototype sequence (§D) plus matrix plus Remove 30% plus Power User (§E). Laws cited: Gestalt common region (rows group as one inventory); Hick's law (one add, toggles per row, no competing heroes); Cowan cap (3 groups); Fitts's law (switches 44pt, add 52pt in thumb band); WCAG touch and contrast floors; Apple HIG switch minima. No silent override; no invented behavior.

## §G. Approved Wireframes

Screen value sentence: WF-032 proves which nudges are armed and offers the next add while under cap, with the conditional streak nudge kept secondary.
Primary meaning and action: armed-or-not trust is the meaning; the switch flip is the action.
Minimum evidence visible now: reminder rows with time, label, weekdays, and switch state plus the add control.
Supporting and deferred information: supporting is the streak-nudge row; deferred is schedule editing on WF-033 and quiet-hours config on WF-045.
Dominant information carrier: inventory list with inline switches.
Grouping map and relationship type: reminder rows group by proximity into one inventory; switch attaches per row by connectedness; nudge row separates by distance as conditional; add anchors apart by separation as the next action.
Container inventory with justification: one container for the reminder inventory (semantic boundary) plus one separated row container for the conditional nudge (different firing rule); add unboxed and anchored.
Open-space role: space between inventory and nudge marks scheduled-versus-conditional; space above add isolates the next action.
Overload / long-content strategy: Light density caps at 3 rows plus nudge, no scroll needed at default size; large text wraps explainer lines without overlap.
Empty-state value and next action: zero reminders show a next-action line plus the add control as CTA, per the EI-006 thesis.
Visual Hierarchy #1 → #4 (eye-priority order): #1 reminder rows; #2 enable switches; #3 add control; #4 streak-nudge row.
Content Zones Map (A/B/C/D): Management archetype — Zone B Actionable List (rows plus nudge); Zone D Navigation plus add bar; Zone A and Zone C not required by this archetype.
ASCII layout with component references: top bar [Component:navBar §1]; reminder rows [Component:listRow §7.1] with switches [Component:switch §9.1]; nudge row [Component:listRow §7.1]; add control [Component:btnPrimary §3.1]; limit guidance line; permission guidance [Component:banner §8.5]; skeleton rows [Component:skeleton §12.4].
Component list citing _common-components.md §X.Y: navBar §1, listRow §7.1, switch §9.1, btnPrimary §3.1, banner §8.5, skeleton §12.4, toast §8.1.
Layout variants (≥1 for Medium/Dense): Light density ships one variant plus a large-text variant where rows grow vertically and explainer lines wrap with add still anchored.
State matrix (7 states): First Visit — rows plus orientation line; Returning — stored switch states; Error — retry card; Loading — skeleton rows; Empty — next-action line plus add CTA; Success — readable armed inventory; Disabled — revoked-permission guidance plus at-cap add gating.
Touch-target row: rows 44pt minimum; switches 44pt minimum; nudge row 44pt; add 52pt; quick-ref applied (44–48 dp/pt, minimum 24px, ideal ~9–10mm).
Thumb-zone placement: add in the lower-middle thumb band; switches aligned to row trailing edges reachable by thumb; no top-only critical control.
Meaning-group cap: 3 groups (inventory, nudge, add) within the Cowan ~4-chunk cap.
Link/CTA color: the single app-wide link color appears only on add and the Settings guidance control with consistent behavior, never decorative.
a11y notes: switches carry labels announcing armed state per _app-wide-patterns.md §1.1; Dynamic Type to 200% with anchored add per §1.2; text contrast 4.5:1 and control contrast 3:1 per §1.3; all tappables at 44pt minimum with 8pt spacing per §1.8.
Entry / Exit points: entry from the More tab and Home bell; exit to WF-033 on row or add, back to origin otherwise.
Cross-references: Source UC UC-017; Source EI EI-006; Owner F F-030.
