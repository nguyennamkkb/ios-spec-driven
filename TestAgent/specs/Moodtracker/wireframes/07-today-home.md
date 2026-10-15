# `WF-007` Today Home — `wireframes/07-today-home.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-007-today-home.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: the persistent home (always-now); unchecked prompt vs checked-in summary, week strip, honest depth entries.
- Source UC: `UC-008`, `UC-018` (PRD §5) + Source FS: `FS-007` + Source EI: `EI-001`, `EI-002` (feeling biggest object; one image plus one word) + Owner F: `F-008`, `F-009` (frozen map).
- First Glance (structural): the today stage (feeling-object + word) dominates; the week strip reads as texture beneath it; depth entries sit quiet at the bottom.
- Scan trace mapping: 1. Focal: today stage → 2. Supporting: Begin CTA (unchecked) or summary (checked) → 3. Decision: check in now or later → 4. Action: Begin → deferred chain → 5. Peripheral: week strip, depth entries.
- Value contract: the loop opens onto something useful (AC-013); minimum evidence is the stage itself; deferred: full check-in chain, Insights, History (later passes).
- Entry/Exit: in from `WF-001` (returning) or `WF-006` (first-run completion); out to the deferred Energy Picker (`FS-008`, beyond this pass) on Begin; no back (home).
- Archetype: Action (context/summary + input area with CTA) · Density: Medium (3 zones).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G1 — feeling-object owns the screen; group G3 — living-day cells for the strip).

## §B. Composition

Vertical stack, object-centric (the today object judged first). Interaction model: tap (Begin, cells, entries). Hierarchy: stage > CTA/summary > strip > entries. Disclosure: simultaneous for the stage; depth entries are progressive (inert until their passes land). Content relationship: object with attached prompt (stage + its CTA). Navigation: home — everything else is one forward replace away. Mental model: outcome-centric (how today stands). Information carrier: the today stage (live-composed, in-app). Value pacing: outcome-first. Grounding: Cowan (3 meaning groups — stage, strip, entries); Fitts (64pt prompt CTA in thumb reach); Gestalt proximity (strip cells read as one week); Doherty (local store renders with no wait — no skeleton manufactured).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- No produced hero slot on this screen: the stage is live-composed from readings (source in-app per `FS-007` §3 — no `AST-XXX` obliged).

## §D. Interaction Walkthrough

- Task path: read stage → tap Begin (unchecked) → the deferred Energy Picker (`FS-008`, beyond this pass); checked-in: read summary, no action required. Single-pointer: tap only (strip scrub is a swipe with tap-cell equivalent — every cell taps).
- State sequence: First Visit (empty prompt + explainer, from `WF-006`) / Returning (unchecked prompt or checked summary) → Success (Begin advances when unchecked); on `store_read_failed`: error message + retry, prompt stays reachable.
- Visibility tiers: stage IMMEDIATE; Begin CONTEXTUAL; strip + depth entries SECONDARY (FS matrix drives tiers).
- Function placement: `F-008` proved by the stage (visible); `F-009` as inline Begin (CTA tree: decision needs the stage above it → inline); depth entries inert until Insights/History passes (no dead-end: visibly forthcoming, never tappable-to-nothing).

## §E. Verification Notes

- Remove 30%: removing the week strip would hide evidence-presence and teach day-blindness — kept ambient; removing depth entries would hide the product's depth — kept inert and quiet.
- Power User: daily verb is one screen with one CTA; no sheet, no mode, no buried action.

## §F. UX Direction Gate

- Decision: Approve. Laws cited: Cowan (3 groups); Fitts (thumb-reach Begin); WCAG SC 2.5.1 (strip cells tap — swipe has single-pointer equivalent); Apple HIG home pattern (one home, back exits); Doherty (no manufactured loading).
- mode=review (lowfi substance): evidence complete (stage + strip + entries + CTA), neutral styling, structure distinct from beats, EI-001/EI-002 + UC-008/UC-018 fidelity holds. No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-007`
Screen value sentence: The loop opens onto today — state or prompt — with no extra tap.
Primary meaning and action: How today stands; action is Begin check-in (unchecked) or nothing (checked).
Minimum evidence visible now: The today stage (energy, emotion, word, tags when checked).
Supporting and deferred information: Week strip + depth entries (supporting); check-in chain, Insights, History detail (deferred to later passes).
Dominant information carrier: The today stage (live-composed object).
Grouping map and relationship type: Home stack (stage → strip → entries); relationship is state-then-depth.
Container inventory with justification: Stage is an L0 canvas (no card — the feeling owns the screen, grouping by scale); strip cells are repeated comparable units; depth entries are list rows. [Component: List Row §7.1] for depth entries; [Component: Tag / Chip §10.3] for the summary tag echoes.
Open-space role: Emphasis — space around the stage makes it the only possible first glance.
Overload / long-content strategy: Strip scrolls horizontally in-lane at large type; entries never exceed two rows in this pass; summary tags wrap to two lines max.
Empty-state value and next action: First-ever prompt + explainer (what two taps do) with Begin as the next action — empty proves the verb, never a blank screen.
Visual Hierarchy #1 → #4 (eye-priority order): #1 today stage → #2 Begin CTA / summary → #3 week strip → #4 depth entries.
Content Zones Map (A/B/C/D): Action — Zone A context/summary (stage); Zone B input area + primary CTA (Begin when unchecked); Zone C unused (non-narrative); Zone D navigation (home — no back).
ASCII layout with component references:
```
+-- safe top -------------------+
|  [Today stage: face+word]      |
|  (live-composed, in-app)       |
|  Energy, emotion, tags         |
|  [Begin check-in .........]    |
|  (unchecked only, 64pt)        |
|  o o (*) o . . .  (week strip) |
|  Insights  >  (forthcoming)    |
|  [Component: List Row §7.1]    |
|  History   >  (forthcoming)    |
|  Tags: [calm] [rain]           |
|  [Component: Tag / Chip §10.3] |
+-- safe bottom ----------------+
```
Component list citing _common-components.md §X.Y: List Row §7.1 (depth entries); Tag / Chip §10.3 (summary tags); Primary Button §3.1 (Begin); Activity Indicator §12.1 (store-retry state only).
Layout variants (≥1 for Medium/Dense): Medium screen — compact variant (strip collapses to 5-day window with edge peek + tap-cell equivalence kept); dense variant (200% type: stage stacks face over word, entries hold two rows).
Task path (condensed): read stage → Begin (unchecked) → deferred Energy Picker (`FS-008`); checked → read only; failed read → retry, prompt kept.
State sequence (condensed): First Visit (empty prompt + explainer) / Returning (prompt or summary) / Error (`store_read_failed` + retry) / Loading (N/A — instant) / Empty (first-ever prompt) / Success (Begin advances / summary read) / Disabled (N/A — nothing disables).
Visibility tiers (condensed): stage IMMEDIATE; Begin CONTEXTUAL; strip + entries SECONDARY.
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Loading/Disabled N/A with reason above).
Touch-target row: Begin 64pt; strip cells 44pt hit (28pt visual); entries 44pt rows (ladder §1.8).
Thumb-zone placement: Begin in lower-middle reach; strip in thumb sweep; entries reachable by scroll (law 9–10).
Meaning-group cap: 3 groups (stage, strip, entries) — under ~4 (Cowan).
Link/CTA color: single app-wide CTA behavior on Begin; entries are rows with chevrons, never link-colored text (§16 discipline).
a11y notes: VoiceOver stage (meaning + word + checked/unchecked) → Begin → strip (day, state) → entries per _app-wide-patterns.md §1.1; Dynamic Type to 200% per §1.2 (variants above); contrast 4.5:1 / 3:1 per §1.3; reduce motion N/A (no motion) per §1.4; keyboard full path per §1.9; touch ladder §1.8.
Entry/Exit: in: `WF-001` (returning), `WF-006` (first-run). Out: deferred Energy Picker (`FS-008`, beyond this pass). Back: none (home).
Cross-references: Source UC `UC-008`, `UC-018` (PRD §5) + Source EI `EI-001`, `EI-002` (DD §2) + Owner F `F-008`, `F-009` (frozen map) + Owner FS `FS-007`.
