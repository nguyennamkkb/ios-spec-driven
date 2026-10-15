# `WF-006` Analytics Consent — `wireframes/06-analytics-consent.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-006-analytics-consent.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: explicit either/or data choice (beat 5 of 5); equal prominence, no false hierarchy.
- Source UC: `UC-005` (PRD §5) + Source FS: `FS-006` + Source EI: `EI-004` (decline is a first-class citizen) + Owner F: `F-005` (frozen map).
- First Glance (structural): the consequence statement owns the viewport; Allow and Decline share one tier beneath it at equal weight.
- Scan trace mapping: 1. Focal: consequence statement → 2. Supporting: shield illustration → 3. Decision: allow or decline → 4. Action: one tap → 5. Peripheral: none.
- Value contract: an explicit revocable default-off verdict; minimum evidence is the consequence (what is counted, what declining costs); nothing deferred.
- Entry/Exit: in from `WF-005`; out to `WF-007` on Allow or Decline; back to `WF-005`.
- Archetype: Action (narrative — Zone C Proof allowed: shield evidences counting-without-watching) · Density: Light (2 zones).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G2 — equal-weight choice, no false hierarchy).

## §B. Composition

Vertical stack, comparison on aligned attributes (two verdicts, same size, same weight). Interaction model: tap only. Hierarchy: consequence > illustration > Allow = Decline (deliberate tie — the tie IS the ethics). Disclosure: simultaneous. Content relationship: comparison (the two verdicts side by side in weight). Navigation: forward replace; this beat ends first-run. Mental model: guided. Information carrier: the consequence statement. Value pacing: context-first. Persuasion axes: message-framing evidence-led (counts only, never feelings); objection-ordering (surveillance objection answered first). Grounding: GDPR posture (explicit, revocable, default-off — PRD §7.4); WCAG (no false hierarchy — equal prominence is a non-color ethical cue plus identical sizing); Cowan (2 groups).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- Hero slot: shield-around-counter illustration → `AST-006` (role illustration, aspect 1:1, cited in §G ASCII slot).

## §D. Interaction Walkthrough

- Task path: read consequence → tap Allow → `WF-007` (on); or tap Decline → `WF-007` (off, zero loss). Single-pointer: tap only.
- State sequence: First Visit (sole visit) → Success (`WF-007` either verdict); on `save_failed`: inline message, verdict held, retry (silence never becomes opt-in).
- Visibility tiers: consequence IMMEDIATE; Allow + Decline CONTEXTUAL (shared tier by ethical contract).
- Function placement: `F-005` decided inline; no sheet (an either/or choice needs no modal).

## §E. Verification Notes

- Remove 30%: removing the illustration would leave a legalistic wall of consequence — kept small; removing either verdict would destroy consent — both kept at tie.
- Power User: one-time beat; either verdict is one tap from entry.

## §F. UX Direction Gate

- Decision: Approve. Laws cited: GDPR-style consent posture (explicit + default-off, PRD §7.4); WCAG (equal prominence, no hierarchy trick); Hick (two options, zero ambiguity).
- mode=review (lowfi substance): evidence complete (consequence + illustration + tied pair), neutral styling, structure distinct from permission beats, EI-004/UC-005 fidelity holds. No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-006`
Screen value sentence: A data choice that is explicit, equal, and revocable.
Primary meaning and action: What each verdict costs (Allow: counts; Decline: nothing); action is one tap.
Minimum evidence visible now: The consequence statement (counts only, never feelings, never note text).
Supporting and deferred information: Shield illustration (supporting); revocation mechanics deferred to Settings (later pass).
Dominant information carrier: The consequence statement.
Grouping map and relationship type: Choice stack (consequence → illustration → tied pair); relationship is price-then-verdict.
Container inventory with justification: No containers — statement is L0 editorial; the pair are two control boundaries at deliberate tie. [Component: Primary Button §3.1] [Component: Secondary Button §3.2].
Open-space role: Fairness — equal space around both verdicts so the tie reads structurally, not just chromatically.
Overload / long-content strategy: N/A (one consequence + tied pair; 200% type grows the statement, pair stays reachable).
Empty-state value and next action: N/A — a stated choice has no empty state; merged: identical to content.
Visual Hierarchy #1 → #4 (eye-priority order): #1 consequence statement → #2 illustration → #3 Allow = Decline (tie) → #4 (none).
Content Zones Map (A/B/C/D): Action (narrative) — Zone A hero (consequence); Zone B input area + primary CTA; Zone C proof (AST-006 evidences counting-without-watching); Zone D navigation (system back).
ASCII layout with component references:
```
+-- safe top -------------------+
|  What counts, what it costs... |
|  [AST-006 shield counter 1:1]  |
|  (proof: counting w/o watching)|
|  [Allow ..................]    |
|  [Component: Primary Button §3.1]
|  [Decline ................]    |
|  [Component: Secondary Button §3.2]
|  (equal size, equal weight)    |
+-- safe bottom ----------------+
```
Component list citing _common-components.md §X.Y: Primary Button §3.1 (Allow); Secondary Button §3.2 (Decline — equal prominence, never greyed).
Layout variants (≥1 for Medium/Dense): Light screen — one layout.
Task path (condensed): read → Allow → `WF-007` (on); Decline → `WF-007` (off, zero loss); failed write → held verdict + retry.
State sequence (condensed): First Visit (sole visit) / Returning (N/A — once) / Error (`save_failed` held + retry) / Loading (N/A — instant) / Empty (N/A — choice) / Success (`WF-007`) / Disabled (N/A — both live).
Visibility tiers (condensed): consequence IMMEDIATE; Allow + Decline CONTEXTUAL (tie).
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Returning/Loading/Empty/Disabled N/A with reason above).
Touch-target row: both CTAs 44pt minimum with 44pt hits (ladder §1.8).
Thumb-zone placement: tied pair stacked in lower-middle reach (law 9–10); no top action exists.
Meaning-group cap: 2 groups (price, verdicts) — under ~4 (Cowan).
Link/CTA color: single app-wide CTA behavior; Decline is a real button at tie, never link-colored or greyed (§16 discipline + ethics screen: no false hierarchy).
a11y notes: VoiceOver consequence → Allow → Decline with equal role weight per _app-wide-patterns.md §1.1; Dynamic Type to 200% per §1.2; contrast 4.5:1 / 3:1 per §1.3; no motion per §1.4; keyboard order matches visual per §1.9; touch ladder §1.8.
Entry/Exit: in: `WF-005`. Out: `WF-007`. Back: `WF-005`.
Cross-references: Source UC `UC-005` (PRD §5) + Source EI `EI-004` (DD §2) + Owner F `F-005` (frozen map) + Owner FS `FS-006`.
