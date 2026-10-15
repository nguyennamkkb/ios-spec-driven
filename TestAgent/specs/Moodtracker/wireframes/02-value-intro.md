# `WF-002` Value Intro — `wireframes/02-value-intro.md`

**Design System**: VD-001 Honest Playful (name only — tokens unread at this stage per neutrality)
Mirrors `feature-screens/FS-002-value-intro.md` 1:1 (same number, same slug).

## §A. Domain + Sources

- Scope: first-run value proof (beat 1 of 5); zero data entry by contract.
- Source UC: `UC-001` (PRD §5) + Source FS: `FS-002` + Source EI: `EI-003` (value before input) + Owner F: `F-001` (frozen map).
- First Glance (structural): floating-face hero cluster owns the viewport; the CTA sits below the fold of attention, reachable after belief.
- Scan trace mapping: 1. Focal: hero faces → 2. Supporting: one promise sentence → 3. Decision: is this worth 15 seconds → 4. Action: Get Started → 5. Peripheral: none.
- Value contract: belief before ask; minimum evidence is the demonstrated verb (faces preview); nothing deferred.
- Entry/Exit: in from `WF-001` (first-run); out to `WF-003` on Get Started; back to `WF-001` (re-advances here).
- Archetype: Action (narrative — Zone C Proof allowed: hero-as-evidence) · Density: Light (2 zones).
- informed-by: `visual-research/b1-concept-checkin` (ANALYSIS group G1 — faces that work: the feeling is the biggest tappable object).

## §B. Composition

Vertical stack, object-centric (the face cluster is the object judged before confirming). Interaction model: single tap (Get Started). Hierarchy: hero > promise > CTA. Disclosure: simultaneous (one screen, no steps). Content relationship: editorial opening (preview) followed by a quiet task path (one CTA). Navigation: forward replace in the single-root stack. Mental model: outcome-centric (what this gives me). Information carrier: hero-as-evidence (the preview IS the value argument — carrier-vs-style carve-out). Value pacing: outcome-first. Persuasion axes: message-framing benefit-led (what you get: 15 seconds, one thing differently); proof-strategy interactive-demo-adjacent (the preview demonstrates the verb); objection-ordering (cost objection answered first: shows the tap, not a form); commitment-pacing value-before-ask. Grounding: Hick (one CTA, no competing choices); Fitts (CTA full-width in thumb reach); Cowan (2 meaning groups).

## §C. Composition Check

- Composition verified (First Glance holds · neutrality · EI/UC fidelity · numbers applied). No WF allocation here.
- Hero slot: floating-faces preview → `AST-002` (role evidence, aspect 4:3, cited in §G ASCII slot).

## §D. Interaction Walkthrough

- Task path: view hero → read promise → tap Get Started → `WF-003`. Single-pointer: tap only (no gesture path exists).
- State sequence: First Visit (only visit — this beat occurs once per install) → Success (`WF-003`); on `stack_reset`: stay with CTA enabled.
- Visibility tiers: hero IMMEDIATE; promise + CTA CONTEXTUAL (FS matrix drives tiers).
- Function placement: `F-001` proved by the hero (visible); Get Started stays inline at the end of the natural task sequence (CTA tree: decision needs the content above it → inline, not persistent).

## §E. Verification Notes

- Remove 30%: removing the promise sentence leaves faces without a claim — comprehension drops; removing any second CTA is already done (only one exists). Nothing removed.
- Power User: one-time beat; no repeated action to optimize.

## §F. UX Direction Gate

- Decision: Approve. Laws cited: Hick (single CTA); Fitts (thumb-reach CTA); Gestalt similarity (faces read as one verb object); WCAG SC 1.4.11 (CTA focus/border ≥3:1); Apple HIG onboarding (value before ask, explicit close via system gesture).
- mode=review (lowfi substance): evidence complete (preview + promise + CTA), neutral styling, structure distinct from form beats, EI-003/UC-001 fidelity holds. No BLOCKER.

## §G. Approved Wireframes

**Screen**: `WF-002`
Screen value sentence: Belief in the 15-second verb before anything is asked.
Primary meaning and action: What this will ask of you (two taps); action is Get Started.
Minimum evidence visible now: The face-cluster preview demonstrating the verb.
Supporting and deferred information: One promise sentence (supporting); nothing deferred.
Dominant information carrier: Hero-as-evidence (preview of the check-in verb).
Grouping map and relationship type: Editorial stack (hero → promise → CTA); relationship is demonstration-then-commitment.
Container inventory with justification: No containers — the hero is edgeless (L0 canvas), the CTA is a control boundary. [Component: Primary Button §3.1] for Get Started.
Open-space role: Pacing — space between hero and CTA enforces value-before-ask in the layout itself.
Overload / long-content strategy: N/A (fixed three-element screen; promise capped at two lines, wraps without moving the CTA off-screen at 200% type).
Empty-state value and next action: N/A — a value statement has no empty state; merged: identical to content always.
Visual Hierarchy #1 → #4 (eye-priority order): #1 hero faces → #2 promise sentence → #3 Get Started CTA → #4 (none).
Content Zones Map (A/B/C/D): Action (narrative) — Zone A hero (preview); Zone B input area + primary CTA; Zone C proof (hero doubles as evidence band); Zone D navigation (system back only).
ASCII layout with component references:
```
+-- safe top -------------------+
|                                |
|   [AST-002 face cluster]       |
|   (hero-as-evidence, 4:3)      |
|                                |
|   One promise sentence         |
|                                |
|   [Get Started ..........]     |
|   [Component: Primary Button §3.1]
+-- safe bottom ----------------+
```
Component list citing _common-components.md §X.Y: Primary Button §3.1 (Get Started — the only control); no inputs, no sheets on this screen.
Layout variants (≥1 for Medium/Dense): Light screen — one layout.
Task path (condensed): view → read → tap Get Started → `WF-003`; reset → stay, CTA enabled.
State sequence (condensed): First Visit (sole visit) / Returning (N/A — once per install) / Error (`stack_reset` → stay) / Loading (N/A — local) / Empty (N/A — statement) / Success (`WF-003`) / Disabled (N/A — CTA always enabled).
Visibility tiers (condensed): hero IMMEDIATE; promise + CTA CONTEXTUAL.
7 states: First Visit / Returning / Error / Loading / Empty / Success / Disabled (Returning/Loading/Empty/Disabled N/A with reason above).
Touch-target row: Get Started 44pt minimum height, full-width (ladder 44–48pt §1.8 quick-ref); hero non-interactive.
Thumb-zone placement: CTA in lower-middle thumb reach (law 9–10); no top action exists.
Meaning-group cap: 2 groups (preview, commitment) — under ~4 (Cowan).
Link/CTA color: single app-wide CTA behavior starts here; no link-colored text anywhere else on screen (§16 discipline).
a11y notes: VoiceOver hero (meaning, not filename) → promise → CTA per _app-wide-patterns.md §1.1; Dynamic Type to 200% per §1.2 (CTA fluid height, never clipped); contrast 4.5:1 / 3:1 per §1.3; no motion per §1.4; keyboard focus order matches visual per §1.9.
Entry/Exit: in: `WF-001` (first-run). Out: `WF-003`. Back: `WF-001` (re-advances here).
Cross-references: Source UC `UC-001` (PRD §5) + Source EI `EI-003` (DD §2) + Owner F `F-001` (frozen map) + Owner FS `FS-002`.
