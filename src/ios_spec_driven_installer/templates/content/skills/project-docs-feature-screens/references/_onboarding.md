# Onboarding Set — `feature-screens/FS-*onboarding*.md` + `wireframes/` hero screens

> **Stage-4-owned reference (read by `project-docs-feature-screens` P0–P5 and
> `project-docs-wireframes` P0/P5/P10).** Single source of truth for the
> onboarding set — the first-run value delivery. Wireframes reads this file
> from the feature-screens skill (same cross-skill precedent as
> `concept-sprint.md`, owned by wireframes and read by design-direction).
> No other skill mints onboarding rules; a run that invents its own
> onboarding shape fails the gates below, not the prose.

## 1. What counts as onboarding

A screen is an onboarding screen iff its filename contains `onboarding`
(case-insensitive) or its §1 names `onboard` — the same detector the
handoff gate uses for the personalization contract. Anything else is not
onboarding, and an onboarding screen that dodges the detector to dodge
this contract is a detector dodge, not a loophole: name it honestly.

The only exemption is a concept-approved no-entry onboarding
(`concept-sprint.md` entry-moment coverage allows a terse no-entry with
reason). Then the set holds **zero** onboarding screens — not one, not
two. One onboarding screen beside a no-entry record is a contradiction:
either the concept record or the screen is wrong; raise it, do not ship it.

## 2. The three hard rules (all machine-checked)

**Rule 1 — minimum 6.** A set that holds ≥1 onboarding screen holds **≥6**.
Six is the floor, not the target: one screen per value moment the app
must prove before asking anything of the user. Fewer is a carousel, not
an onboarding. Gate: `onboarding-min-6` in `validate_handoff.py`
(Stage 4 → blocks Stage 5) and in `validate_wireframe.py` (Stage 5 →
blocks Stage 6).

**Rule 2 — every screen carries a hero image.** Each onboarding FS §3
carries ≥1 `imagery` hero sub-line with `role: evidence` (the hero
carries the screen's value argument — the hero-as-evidence carve-out in
`project-docs-wireframes` SKILL, not decoration) or `illustration`, and
`source: produced` (a missing `source` reads as `produced`). Stage 5
mints exactly one `AST-XXX` row per hero in
`wireframes/_asset-registry.md` and cites it from the screen's `§C`/`§G`
hero slot. Gate: `onboarding-hero-missing` (handoff, §3 side) and
`onboarding-hero-missing` (wireframe, slot-cite side); the shared
`asset-carrier-unbriefed` / `asset-*` checks cover the registry row.

**Rule 3 — every screen proves one high-value function.** Each
onboarding FS §8 value-proof row names exactly one `F-XXX` with Priority
`P0`/`P1` in the frozen `feature-screens/_function-map.md`, plus why the
proof is evidence for that function and not decoration. The function map
(P0) therefore holds ≥1 `P0`/`P1` function per onboarding screen before
any per-screen file cites it. Gate: `onboarding-value-proof`
(`validate_handoff.py`).

## 3. Per-screen contract (follows the FS §§1–10 skeleton, nothing parallel)

- **§1**: `UC-XXX` + the `EI-XXX` whose thesis describes THIS screen
  (first-run value moments need their Stage-3 EI; a stretched EI is a
  Stage-3 gap, not a trace) + exactly one closed-list `Necessity` reason.
- **§2**: entry chain across the six (`OB-N` entered from `OB-(N-1)` /
  first-run; never `push`-only from a sibling without another entry —
  that trips screen-inflation).
- **§3**: sections vary per screen (a §3 copied across ≥3 screens is
  boilerplate and fails `spec-wide §3 identical`); the hero `imagery`
  sub-line carries a per-screen `alt-intent` (a shared alt-intent is
  shared evidence for nothing).
- **§4**: configurable inputs carry the personalization block
  (Required? + default + downstream payoff + skip behavior); value
  moments with no input record `n/a` with the reason.
- **§5**: one row per CTA (Continue / Skip / Get Started); every row
  cites exactly one frozen `F-XXX`; §5/§9 state skip behavior and skip
  defaults.
- **§6–§7**: states and error mapping for THIS screen only.
- **§8**: visibility matrix (≤1 `IMMEDIATE` — the value anchor) +
  value-proof row per Rule 3 + mandatory Counter Hypothesis (Core and
  Supporting; Commodity allows `N/A` + reason).
- **§9**: 3–6 Given/When/Then naming screen-unique elements; narrative
  screens record the no-scroll acceptance on a reference phone.
- **§10**: the template checklist, every REQUIRED item ticked honestly.

## 4. Wireframe realization (Stage 5 reads this section)

- Six `FS-NNN` onboarding screens take six `WF-XXX` rows with **distinct
  names** (`Onboarding OB-1 … OB-6` or per-moment names — never six rows
  sharing one name; `wf-name-collision` fires on the shared slug). They
  live in the `(system)` domain: Splash + 6 onboarding + Paywall = **8
  system rows** (`system-row-cap`).
- Onboarding rows are first-class: each carries Owner `FS-XXX` +
  Source `UC-XXX` + Source `EI-XXX` + Owner `F-XXX` (`onboarding-needs-cites`
  — the system cite-exemption does not cover onboarding).
- Each screen follows §§A–G with the persuasion axes where apt
  (message-framing, proof-strategy, objection-ordering,
  commitment-pacing); the hero slot cites its `AST-XXX`; Zone C as Proof
  is allowed under the Action archetype for narrative screens.
- Prototype by importance (Core: top-2 candidates); Remove 30% + Power
  User before the UX Direction Gate like every other screen.

## 5. Skill map (invocation order, no skips)

| Step | Skill + mode | Reads | Writes |
|---|---|---|---|
| PRD §8 | `project-docs-prd` | discovery + research | 6 onboarding rows in the §8 inventory (numbered; deferred only with reason) |
| DD §2 | `project-docs-design-direction` | PRD §5 + concept-sprint | first-run EI theses in the EI Annex (or the no-entry record) |
| FS P0 | `project-docs-feature-screens` | PRD §5/§8 + DD §§1–3 + this file | frozen `_function-map.md` incl. ≥1 P0/P1 function per onboarding screen |
| FS P1–P5 | same | same + frozen map | 6 `FS-NNN` files + index; BARE handoff gate |
| WF P0–P10 | `project-docs-wireframes` | full Step-4 set + this file | 6 WF rows + hero slots + `AST-XXX` rows; BARE wireframe gate |
| Review | `mobile-ui-master mode=review` | §B/§D evidence | substance verdict (no styling — tokens stay Stage-3) |
| Prompts | `generating-oneshot-image-prompts` | DD §5 imagery + `_prompt-authoring.md` | produce-ready hero prompt + isolated negative per `AST-XXX` |

## 6. Checklist (gates enforce; prose ticks do not)

- [ ] **[REQUIRED]** Zero onboarding screens with a concept no-entry record, or ≥6 with distinct names and PRD §8 positions (`onboarding-min-6`, both gates).
- [ ] **[REQUIRED]** Every onboarding FS §3 carries a hero `imagery` sub-line (`role` evidence/illustration + per-screen `alt-intent` + `source: produced`) and every onboarding WF scope cites its `AST-XXX` hero slot (`onboarding-hero-missing`, both gates; registry row covered by `asset-*`).
- [ ] **[REQUIRED]** Every onboarding FS §8 value-proof row names one `P0`/`P1` `F-XXX` from the frozen map and states why it is evidence (`onboarding-value-proof`).
- [ ] **[REQUIRED]** Every onboarding WF row carries Owner FS + Source UC + Source EI + Owner F (`onboarding-needs-cites`).
