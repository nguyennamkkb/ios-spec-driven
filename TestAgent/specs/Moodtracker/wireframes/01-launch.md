# `WF-001` Launch — `wireframes/01-launch.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-001-launch.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: cold-start routing gate (first-run vs returning); the only screen whose job is a verdict, not content.
- Source UC: `UC-001` (PRD §5) + Source FS: `FS-001` + Source EI: `EI-007` (one promise per screen) + Owner F: `F-007` (frozen map).
- First Glance (structural): routing verdict centered in a quiet brand moment — one focal object, no competing control.
- Scan trace mapping: 1. Focal: brand + verdict → 2. Supporting: version caption → 3. Decision: none (system decides) → 4. Action: automatic advance → 5. Peripheral: none.
- Value contract: correct destination on every launch; minimum evidence is the verdict itself; nothing deferred.
- Entry/Exit: cold start / background resume in; `WF-002` (first-run) or `WF-007` (returning) out; no back (stack root).
- Archetype: Consumption (a moment consumed, no input) · Density: Light (1 zone).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G2 — oversized statement owns the beat).

## §B. Composition

Vertical stack, single focal, no disclosure (nothing to disclose): brand wordmark + face-mark illustration (AST-001) + routing verdict + version caption. Composition: object-centric (the verdict object is the screen). Interaction model: none — system advance. Hierarchy: verdict > wordmark > caption. Navigation: root; advance is a forward replace, never a push onto a visible stack (single-root stack per PRD §7.2). Mental model: outcome-centric (where do I go). Information carrier: the verdict line. Value pacing: simultaneous (all four lines render together; nothing streams). Grounding: one focal per screen (Cowan ≤4 groups — here one); no persistent CTA because no decision exists (CTA decision tree: no user decision → no CTA).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- Hero slot: face-mark illustration → `AST-001` (role illustration, aspect 1:1).

## §D. Interaction Walkthrough

- Task path: cold start → system reads two local flags → advance `WF-002` (no flag) or `WF-007` (flag). Single-pointer: n/a (no gesture; no interaction at all).
- State sequence: Launch → (`WF-002` | `WF-007`); on `store_unreadable`: Launch → safe-default `WF-002` + silent retry next foreground.
- Visibility tiers: verdict IMMEDIATE; wordmark SECONDARY; caption RARE (FS matrix drives tiers; no new classification here).
- Function placement: `F-007` needs no surface (system function); nothing deferred, nothing sheeted.

## §E. Verification Notes

- Remove 30%: removing the version caption changes nothing for the task but costs diagnostics — kept as RARE; removing the face-mark would leave a bare verdict with no product hello — kept.
- Power User: launch resolves before perception on repeat opens; no repeated action exists to bury.

## §F. UX Direction Gate

- Decision: Approve. Laws cited: Cowan (one meaning group — verdict); Doherty (local-flag read resolves instantly, no progress surface manufactured); WCAG SC 2.5.5 (nothing to tap, nothing to miss); Apple HIG launch (no blocking splash).
- mode=review (lowfi substance): evidence complete (verdict + routing), neutral styling (no tokens), structure distinct from beats, EI-007/UC-001 fidelity holds. No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-001`
Screen value sentence: Correct destination on every launch with no interaction.
Primary meaning and action: Where the user goes next; action is automatic advance.
Minimum evidence visible now: The routing verdict line itself.
Supporting and deferred information: Brand wordmark (supporting); nothing deferred.
Dominant information carrier: The verdict object.
Grouping map and relationship type: Single centered stack (verdict + wordmark + caption); relationship is sequence-without-choice.
Container inventory with justification: No containers — proximity and type scale group the four lines; a card would imply a decision boundary that does not exist. [Component: Caption §7.1 List Row] for the version line reading order only.
Open-space role: Isolation — whitespace separates the verdict from chrome so the destination reads first.
Overload / long-content strategy: N/A (four fixed lines; nothing grows).
Empty-state value and next action: N/A — a gate has no empty state; merged: covered by advance-always behavior.
Visual Hierarchy #1 → #4 (eye-priority order): #1 routing verdict → #2 face-mark + wordmark → #3 version caption → #4 (none).
Content Zones Map (A/B/C/D): Consumption — Zone A hero media (verdict + mark); Zones B–D unused by rule.
ASCII layout with component references:
```
+-- safe top -------------------+
|                                |
|        [AST-001 face-mark]     |
|          Wordmark              |
|     Routing verdict line       |
|                                |
|     v1.0 (caption, RARE)       |
+-- safe bottom ----------------+
[Component: Caption §7.1 List Row]
```
Component list citing _common-components.md §X.Y: Caption §7.1 List Row (reading order only); no buttons, no inputs, no sheets on this screen.
Layout variants (≥1 for Medium/Dense): Light screen — one layout (rule: Light ships one).
Task path (condensed): cold start → read flags → `WF-002` | `WF-007`; unreadable store → safe-default `WF-002`.
State sequence (condensed): First Visit (fresh install → `WF-002`) / Returning (flag → `WF-007`) / Error (`store_unreadable` → safe default) / Loading (N/A — instant) / Empty (N/A — gate) / Success (advance fired) / Disabled (N/A — nothing to disable).
Visibility tiers (condensed): verdict IMMEDIATE; wordmark SECONDARY; caption RARE.
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Loading/Empty/Disabled N/A with reason above).
Touch-target row: no tappables on this screen (non-interactive by contract; 44–48pt ladder vacuously holds).
Thumb-zone placement: N/A — no CTA exists (no decision → no CTA per the CTA tree).
Meaning-group cap: 1 group (verdict moment) — under the ~4 cap (Cowan).
Link/CTA color: none used — no links and no CTA on this screen (single app-wide CTA color applies from `WF-002` onward).
a11y notes: VoiceOver order verdict → wordmark → caption per _app-wide-patterns.md §1.1; Dynamic Type reflows to 200% per §1.2; contrast 4.5:1 text / 3:1 non-text per §1.3 (numbers from the approved direction, no tokens read here); reduce motion N/A (no motion) per §1.4; touch ladder §1.8; keyboard N/A (no focusables) per §1.9.
Entry/Exit: in: cold start, background resume. Out: `WF-002`, `WF-007`. Back: none (root).
Cross-references: Source UC `UC-001` (PRD §5) + Source EI `EI-007` (DD §2) + Owner F `F-007` (frozen map) + Owner FS `FS-001`.
