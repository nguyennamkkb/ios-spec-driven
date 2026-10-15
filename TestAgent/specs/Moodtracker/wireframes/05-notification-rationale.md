# `WF-005` Notification Rationale — `wireframes/05-notification-rationale.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-005-notification-rationale.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: reason-before-prompt permission beat (beat 4 of 5); the OS prompt fires only from here.
- Source UC: `UC-004` (PRD §5) + Source FS: `FS-005` + Source EI: `EI-004` (declining costs nothing, stated plainly) + Owner F: `F-004` (frozen map).
- First Glance (structural): the reason statement owns the viewport; the OS prompt appears only after Continue, never before.
- Scan trace mapping: 1. Focal: reason statement → 2. Supporting: consequence-free line → 3. Decision: allow the prompt or not now → 4. Action: Continue / Not now → 5. Peripheral: none.
- Value contract: an informed verdict either way; minimum evidence is the reason plus the illustration of the arriving nudge; nothing deferred.
- Entry/Exit: in from `WF-004`; out to `WF-006` on Continue (granted or declined) or Not now; back to `WF-004`.
- Archetype: Action (narrative — Zone C Proof allowed: illustration evidences the nudge) · Density: Light (2 zones).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G2 — forgiving voice owns the beat).

## §B. Composition

Vertical stack, editorial opening (reason) followed by a quiet task path (two exits). Interaction model: tap only (the OS prompt is a system surface, not this screen's). Hierarchy: reason > illustration > consequence line > Continue > Not now. Disclosure: simultaneous (the whole argument fits one viewport). Content relationship: cause and effect (reason → prompt → scheduled nudge). Navigation: forward replace. Mental model: guided. Information carrier: hero-as-evidence (the arriving-nudge illustration proves the ask). Value pacing: context-first (reason before mechanism). Persuasion axes: objection-ordering (annoyance objection answered first: one gentle nudge, no streak pressure); commitment-pacing (understanding before the OS prompt). Grounding: WCAG (decline visible — a hidden decline is a dark pattern); Apple HIG permissions (reason before request); Cowan (2 groups).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- Hero slot: arriving-nudge illustration (bell + faces) → `AST-005` (role evidence, aspect 1:1, cited in §G ASCII slot).

## §D. Interaction Walkthrough

- Task path: read reason → tap Continue → OS prompt resolves → `WF-006`; or tap Not now → `WF-006` undecided. Single-pointer: tap only.
- State sequence: First Visit (sole visit) → Success (`WF-006` either verdict); on `os_prompt_suppressed`: soft-block note → `WF-006` anyway.
- Visibility tiers: reason IMMEDIATE; Continue CONTEXTUAL; Not now SECONDARY (FS matrix drives tiers).
- Function placement: `F-004` decided inline (both verdicts on this screen); the OS prompt is the mechanism, drawn as a system note, not a wireframe state.

## §E. Verification Notes

- Remove 30%: removing the consequence-free line would make declining feel punished — kept as one line; removing Not now would trap — kept.
- Power User: one-time beat; the committed path is two taps (Continue + system Allow).

## §F. UX Direction Gate

- Decision: Approve. Laws cited: Apple HIG permissions (reason before request); WCAG (visible decline — no dark pattern); Doherty (no manufactured wait; OS prompt is system time, not ours).
- mode=review (lowfi substance): evidence complete (reason + illustration + two exits), neutral styling, structure distinct from choice beats, EI-004/UC-004 fidelity holds (order matches Product Truth). No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-005`
Screen value sentence: A permission verdict the user understands before the system asks.
Primary meaning and action: Why the nudge exists; action is Continue or Not now.
Minimum evidence visible now: The reason statement plus the arriving-nudge illustration.
Supporting and deferred information: Consequence-free line (supporting); exact scheduling mechanics deferred to the OS.
Dominant information carrier: Hero-as-evidence (the nudge, shown before asked).
Grouping map and relationship type: Editorial stack (reason → illustration → exits); relationship is argument-then-verdict.
Container inventory with justification: No containers — statement is L0 editorial; exits are control boundaries. [Component: Primary Button §3.1] [Component: Secondary Button §3.2].
Open-space role: Gravity — space pulls the verdict pair together as one decision, apart from the argument above.
Overload / long-content strategy: N/A (reason + two exits; 200% type grows the statement, exits stay reachable).
Empty-state value and next action: N/A — a stated reason has no empty state; merged: identical to content.
Visual Hierarchy #1 → #4 (eye-priority order): #1 reason statement → #2 illustration → #3 Continue → #4 Not now.
Content Zones Map (A/B/C/D): Action (narrative) — Zone A hero (reason); Zone B input area + primary CTA; Zone C proof (AST-005 evidences the nudge); Zone D navigation (system back).
ASCII layout with component references:
```
+-- safe top -------------------+
|  Why one gentle nudge...       |
|  [AST-005 arriving nudge 1:1]  |
|  (hero-as-evidence)            |
|  Declining costs nothing.      |
|  [Continue ...............]    |
|  [Component: Primary Button §3.1]
|  Not now                       |
|  [Component: Secondary Button §3.2]
+-- safe bottom ----------------+
```
Component list citing _common-components.md §X.Y: Primary Button §3.1 (Continue); Secondary Button §3.2 (Not now); Banner §8.5 (soft-block note when OS-suppressed).
Layout variants (≥1 for Medium/Dense): Light screen — one layout.
Task path (condensed): read → Continue → OS prompt → `WF-006` (either verdict); Not now → `WF-006`; suppressed → soft-block note → `WF-006`.
State sequence (condensed): First Visit (sole visit) / Returning (N/A — once) / Error (`os_prompt_suppressed` → soft-block + advance) / Loading (N/A — no wait) / Empty (N/A — statement) / Success (`WF-006`) / Disabled (N/A — both exits always live).
Visibility tiers (condensed): reason IMMEDIATE; Continue CONTEXTUAL; Not now SECONDARY.
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Returning/Loading/Empty/Disabled N/A with reason above).
Touch-target row: Continue 44pt; Not now 44pt hit (ladder §1.8).
Thumb-zone placement: decision pair in lower-middle reach (law 9–10); no top action exists.
Meaning-group cap: 2 groups (argument, decision) — under ~4 (Cowan).
Link/CTA color: single app-wide CTA behavior; Not now is a secondary button, never link-colored (§16 discipline).
a11y notes: VoiceOver reason → consequence → Continue → Not now per _app-wide-patterns.md §1.1; Dynamic Type to 200% per §1.2; contrast 4.5:1 / 3:1 per §1.3; no motion per §1.4; keyboard order matches visual per §1.9; touch ladder §1.8.
Entry/Exit: in: `WF-004`. Out: `WF-006`. Back: `WF-004`.
Cross-references: Source UC `UC-004` (PRD §5) + Source EI `EI-004` (DD §2) + Owner F `F-004` (frozen map) + Owner FS `FS-005`.
