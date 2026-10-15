---
name: project-docs-design-direction
description: Own stage 3 end to end (concept collection + VD production with Adopt/Blend/Derive, tokens, components, motion, UI validation) into Design_Direction.md, plus state sequencing. Call mobile-ui-master with mode=ui. No silent modification of upstream truth. Use when producing the stage-3 design direction (concept collection, UI direction, VD annex).
---

# Design Direction — Stage 3 End to End

> Single owner for the design-direction stage: concept collection, VD production (Adopt/Blend/Derive, tokens, components, motion, UI validation), and state sequencing. The only delegation is the mandatory `mobile-ui-master` call with `mode=ui` — this skill produces tokens and runs the VD-annex checklist itself.

## When to Use

- PRD §5 + Overview (medium/large) are approved
- Need to produce the stage-3 design direction: concept collection + UI direction + VD annex
- Ready to allocate VD-XXX IDs and run VD-annex checklist review
- Product direction needs visual grounding (new direction, Identity unclear vs competitors, anti-default alternatives thin, or user asks for references/moodboard): invoke the `pinterest-scout` skill in pipeline mode FIRST — it is the source for product-direction research (metaphor/mood keeps feed Identity + direction record, keeps feed §6C). No batch proceeds past Phase A without it.

## Objective

Produce approved `Design_Direction.md` §§1–5 (concept directions + Identity + folded perceptuals + rejected archive + UI direction + VD annex) with user selection recorded as `concept_direction` and approvals recorded in `design_direction.*` state keys.

## Prerequisites (read files and invoke skills in order)

1. `{{IDE_CONFIG_DIR}}skills/project-docs-design-direction/references/Design_Direction.md` — output template (§§1–7)
2. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` — Product Concept Sprint protocol (anti-boxing + Identity Statement)
3. `Design_Direction.md` §§1–3 collection checklist (this skill §Phase A — completeness only, no scoring rubric)
4. `specs/[project-name]/PRD.md` §5 Product Truth + `Overview.md` (medium/large)
5. Invoke the `project-docs-lifecycle` skill for Lifecycle.
6. Invoke the `project-docs-contract` skill for Workflow contract (Loop-back Rules, VD ownership, Blend scope taxonomy).
7. Invoke the `mobile-ui-master` skill with **`mode=ui`** for UI Realization + Design Critic + Adversarial Review.
8. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — value density, anti-boxing, container justification
- `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/_visual-research.md` — visual-research contract (read when the stage-3 hook triggers; §§2–4 bind Phase A and P1)

**Design knowledge libraries (read during stage 3; the mandatory `mobile-ui-master` `mode=ui` call still orchestrates).** The target platform is read from PRD §7.1 `Devices` (default iPhone → `apple-design-iphone`).

9. `apple-design-<device>` (default `apple-design-iphone`) — platform Design Principles (§2), Component Library (§5), and Design System token rules (§13): type / spacing / radius / elevation / motion tokens come from here.
10. `mobile-ux-fundamentals` — the numeric baseline the tokens must satisfy: target sizes and safe spacing (§5.1), hierarchy (§2), state lifecycle idle/loading/empty/error/offline (§6), feedback/timing and thumb-zone ergonomics (§4).
11. `mobile-ui-style-engine` — Design DNA extraction → `MASTER.md`: the token source that keeps the chosen direction consistent with the existing product style (style lock / anti-drift).
12. `surface-background-design-skill` — Surface model + depth/elevation/radius tokens (Surface Decision Matrix L0–L4) for the §4/§5 surface and depth decisions.

**Citation rule for external references.** When the generated document cites any of the above, cite it by **skill name + section** (`mobile-ui-master §12`), never by relative path (`references/12-….md`). A relative path does not resolve from the skill writing the document, and a reader of the generated doc cannot follow it.

Downstream inputs are optional only: Wireframes / FR / UX Flow specs may be referenced when they already exist (e.g. re-entry) but are never required — stage 3 runs before stages 4–7.

## Non-Negotiable Rules

- **UI Design owns VISUAL EXPRESSION** — typography, color, spacing, radius, imagery, surface, depth, iconography, motion, component styling, design tokens.
- **VD-XXX IDs allocated here ONLY** (records live in `Design_Direction.md` §5 VD annex). Stable across minor refinements. New VD only on fundamental visual thesis change.
- **WF / FR / UX Flow / FS IDs NOT allocated here.** Read-only.
- **No silent modification of:**
  - Product Truth (PRD §5 behavior, business rules, recovery paths)
  - WF structure (composition, navigation, interaction model)
  - Direction hypothesis (First Glance / Scan / Attention / Counter Hypothesis from Design_Direction)
- **Visual style does NOT change structural decision.** If UI style needs layout change → loop back to Wireframes (NOT silently modify).
- **Visual style does NOT introduce new business behavior silently.** E.g., a paywall/value teaser surfacing at entry where FR doesn't require it → record as a Design-Discovered Requirement Candidate (→ user → UC → FR at Stage 6), never ship silently, never fail hard.
- **Blend mode restrictions:**
  - Max 2 visual axes for secondary preset (out of 9 allowed: COLOR, TYPOGRAPHY, SPACING, SHAPE, SURFACE_DEPTH, IMAGERY, ICONOGRAPHY, MOTION, COMPONENT_STYLING)
  - Forbidden as secondary scope: COMPOSITION, NAVIGATION, INFORMATION_ARCHITECTURE, USER_FLOW, INTERACTION_MODEL, PRODUCT_BEHAVIOR (these belong to EI/WF/FR/UX Flow)
  - If secondary needs >2 axes → must Derive new VD instead of Blend
- **First Glance Preservation check:** typography/color/imagery/surface/motion must NOT invert the direction's attention order. If secondary object becomes more prominent than primary task → revise.
- **Mandatory: invoke `mobile-ui-master` with `mode=ui`** for UI Realization + Design Critic.
- **VD-annex checklist must be complete** before the UI-direction approval (including non-text contrast ≥3:1 for functional icons, input borders, and focus indicators — WCAG SC 1.4.11). FR (Stage 6) records only after final review + explicit approval.
- **State-sensitive attention:** error state must dominate to make recovery clear (per Design_Direction First Glance/Counter Hypothesis state rules). Visual treatment cannot override the approved attention shifts.
- **No design tokens recorded until strategy chosen.** Choose Adopt/Blend/Derive FIRST, then record tokens in `Design_Direction.md` §5.
- **Creative information composition is mandatory.** Preserve each WF Screen Value Contract; use type, scale, alignment, proximity, imagery, motion, and whitespace before adding surfaces.
- **Every visible container needs semantic/interaction justification.** Decorative card-in-card and identical boxed treatment for unrelated groups fail the VD-annex checklist.
- **Normal, empty, and high-density states must express value intentionally.** Do not fill blank space with decorative information or hide required evidence to make a crowded screen look clean.
- **Stable IDs.** VD-XXX sequential, never renumbered.
- **No placeholders.** TBD, TODO, blank sections fail the Checklist.
- File safety, Lifecycle phases, and Approve/Modify/Pause mechanics live in `project-docs-lifecycle`; Loop-back Rules, VD ownership, and Blend scope taxonomy live in `project-docs-contract` — not restated here.

**Specification notes:**

- **UI design specification is a specification, not visual proof.** Do NOT claim rendered visual fidelity — validation is user approval. `Design_Direction.md` §5 VD annex is the executable design record, not the final rendered UI.
- **Local labels follow contract.** Component / frame / state / variant names in this skill use canonical patterns from contract §Local Labels Convention (e.g., `WF-013 / selected`, `COMP / PrimaryButton`).
- **No new ID prefixes.** Concept labels use local labels (`Concept-A/B/C`) within direction scope — do NOT allocate new ID types like `LF-XXX` or `WC-XXX`.

## Phase A — Product Concept Sprint

Invoke the `project-docs-wireframes` skill (Phase A):

- generate **≥3 product-level concept directions** with distinct interaction metaphors / navigation models / mental models — never reskins
- run the anti-default-pattern checklist (no tab-bar/list-detail/template starting point without 2 documented rejected alternatives)
- name the **gesture vocabulary** per direction: tap/swipe/hold/drag repertoire plus 1–2 signature gestures (e.g., touch-hold confirm, radial-arc select) the direction depends on
- define **≥1 quantified anti-goal** per direction — a measurable prohibition this direction will not cross (e.g., "no more than 2 font families", "no gradients on primary surfaces"). Counter-example of a non-anti-goal: "modern, minimal, smooth" fits every app and proves nothing; reject it and demand a number or a named ban.
- write the **Identity Statement** ("chất riêng"): one paragraph + 3 signature elements vs top-3 competitors from PRD research
- capture folded perceptual contracts per direction: **First Glance** (what dominates at first sight + why) + **Counter Hypothesis** (one genuinely different attention anchor carrying a different value proposition — not a different position or color; state its impact and why the chosen thesis wins)
- **allocate `EI-XXX`** in `Design_Direction.md` §2 EI Annex for the selected direction — one row per First Glance anchor, each with its perceptual thesis, Source UC and the VD that realizes it; include ≥1 EI covering the first-run value moment (activation / personalization / paywall-as-entry), or record `no-entry` with reason. This is the **only** place `EI-XXX` is minted (`project-docs-contract` ID Schemes); Stage 4 and Stage 5 cite them, never allocate them
- persist everything in `Design_Direction.md` §§1–3: concept directions + gesture vocabulary + Identity Statement + First Glance/Counter Hypothesis + rejected-directions archive with reasons
- completeness-check §§1–3 against the collection checklist (≥3 directions, anti-default-pattern checklist done, Identity Statement present, rejected archive with reasons, research anchors sourced — no scoring, no weights, no hard-fails)
- present the directions; **user selects the direction**. Write the choice in `Design_Direction.md` §1; the orchestrator records `concept_direction = "Concept-X"` in state (`design_direction.concept_direction`)
- **Visual-research hook (required, FIRST).** Only after P0 prerequisites are read (PRD §5 + Overview + mobile libraries — without that knowledge no query can be right), and before drafting any direction, run a scout batch per anticipated direction cluster by invoking the `pinterest-scout` skill in pipeline mode (metaphor/mood refs feed the drafted directions + Identity + anti-default alternatives); record `informs:` in the manifest and cite keeps in the direction record. No daemon → STOP (fail-closed): fix the daemon, record nothing, do not proceed. Pixels never leave Stage 3 (see `_visual-research.md` fences 2/6).
- Consume GROUPING verdict → direction record `informed-by: visual-research/b1-… (ANALYSIS group Gx)` (b2-/b3- batches are out of scope here — FS/WF consume them); structural gates fail `visual-analysis-missing` / `visual-grouping-missing` / `visual-informs-missing` append-only (existing `visual-research-missing`, BARE/`--allow-backfill`, `no-state`/`gate-not-recorded` semantics unchanged). Record provenance (`engine` + `run-id`, `record-incomplete`) and the gate bootstrap protocol apply — see `project-docs-workflow` §State writes.
- **prune in the same turn**: move losers to §3 archive (one row each: name + reason rejected + why winner wins), delete their full bodies — §1 keeps ONLY the winner (per concept-sprint §6 post-selection prune)
- **deepen in the same session** (concept-sprint §6B): write §2A functional orientation (every PRD §5 group → role + binding principle + build order) and §2B arrangement orientation (screen frame + attention law + touch rules). Direction level only — mechanism detail leaks downstream are rejected
- **style reference if user supplies images** (concept-sprint §6C): persist under `specs/[project-name]/references/`, extract per-screen visual principles into the §2 ref block (binding for §§4–5 UI direction only — MUST NOT alter §§1–3 rules), fence out-of-scope behaviors with PRD citation. Skip silently when no images — never invent
- set `checklists.design_direction = "complete"`; approval follows `project-docs-lifecycle` Approve / Modify / Pause (orchestrator records `"approved"` only on explicit Approve)

## Phase B — VD Production

With the approved concept, feed approved `Design_Direction.md` §§1–3 directly into VD production (no inter-skill call). WF / FR / UX Flow are downstream optional inputs: use them when they exist, never require them.

Record everything in `Design_Direction.md` — the single container of the visual direction (§§1-3 concept + identity + rejected archive; §4 UI direction; §5 the 12-section visual direction contract; §6 shared conventions + §7 checklist).

**This skill produces an executable UI design specification.** It does NOT produce the final rendered interface. There is no render pipeline — validation is user approval against the approved direction + VD annex.

**Outputs (delivered to next step):**
- `VD-XXX` IDs (product-level visual language, recorded in `Design_Direction.md` §5 VD annex; consumed by Roadmap for risk detection)
- Visual direction contract (12 sections, all populated in `Design_Direction.md` §5)
- Design tokens (Adopt/Blend/Derive strategy)
- Component specification (states, variants, properties, token references)
- Per-screen UI specification (composition + token mapping + adaptive + a11y + motion intent)
- Motion behavior; Accessibility mapping; Adaptive behavior
- Creative information composition: per-screen value contract, information budget, container inventory, purposeful whitespace, empty/overload strategy
- VD-annex checklist result

**Status metadata** (recorded in `Design_Direction.md` §5 VD annex):
- After this skill: `Visual Status: Not Render-Validated` (stays — no render pipeline; validation is user approval)

### P1: Invoke `mobile-ui-master` with `mode=ui`

Mandatory. The master skill in `mode=ui` performs:

- UI Realization (typography, color, spacing, surface, imagery, motion)
- Design-system mapping (Adopt/Blend/Derive)
- Platform critique (iOS/Android conventions)
- Accessibility (target size, text contrast, SC 1.4.11 non-text contrast ≥3:1 for functional icons and input borders, VoiceOver, Dynamic Type, reduced motion)
- Motion (continuity between states, reduced-motion variants)
- Adversarial review (vs direction First Glance, vs FR behavior, vs WF structure)
- Value-density and anti-boxing audit using `references/12-creative-information-composition.md`

**Invocation:**

```text
Invoke the `mobile-ui-master` skill (§0.1) with: mode=ui + archetype=<splash|onboarding|showcase|standard> (per screen; MUST-load per master §16 `ui` row)
Invoke with: mode=ui + archetype (see previous line)
Inputs:
  - PRD §5 (product truth reference)
  - Design Direction §§1–3 (concept + perceptual contracts)
  - WF / FR (structural design / behavioral contract — only when those stages already exist; optional)
  - brand references (optional)
- visual-research keeps (required, from the manifest) as §6C style-reference input with pin cite + collected date; extracted principles stay fenced to §§4–5 and pins never become tokens (see `_visual-research.md` fences 2/4/5).
- Batch shape: b1-concept keeps feed §6C style-reference with `Pinterest keep <file>, <pin_url>, collected <date>`; principles fenced §§4–5; b2-/b3- batches do not feed §6C.
  - platform constraints
Output expected: the 12-section visual direction contract in `Design_Direction.md` §5 + Design tokens + Component realization + UI spec + Motion behavior + A11y mapping + Adaptive behavior + VD-annex checklist result
```

### P2: Choose Design Token Strategy (Adopt / Blend / Derive)

#### Mode A — Adopt: use one preset as primary:

```json
{
  "id": "VD-001",
  "strategy": "adopt",
  "primary_preset": "TYPOGRAPHIC_DRIVEN"
}
```

#### Mode B — Blend

Max 2 visual axes for secondary influence:

```json
{
  "id": "VD-002",
  "strategy": "blend",
  "primary_preset": "FUNCTIONAL_MINIMALISM",
  "secondary_preset": "MOTION_FIRST",
  "secondary_scope": ["MOTION", "COMPONENT_STYLING"]
}
```

**Blend scope restrictions:** per Non-Negotiable Rules above (max 2 `secondary_scope` axes from the 9 allowed; forbidden axes excluded; >2 axes → must Derive).

#### Mode C — Derive

Generate new visual direction from scratch:

```json
{
  "id": "VD-003",
  "strategy": "derive",
  "primary_preset": null,
  "secondary_preset": null
}
```

Must export:
- Primitive tokens (color, type, space, radius, shadow, motion-duration, motion-easing)
- Semantic tokens (color.primary, surface.elevated, text.heading, etc.)
- Component tokens (button.primary.bg, card.shadow, etc.)
- Motion tokens (duration, easing, spring)
- Light/dark mapping
- Accessibility constraints (contrast ratios, min target size)

**Quality bar of `derive` must NOT be lower than `adopt` preset.**

### P3: The visual direction contract — `Design_Direction.md` §5

Populate **§5 of `Design_Direction.md`** with the 12 mandatory sections. §5 is the single container of record: there is no separate contract file and no `ui-design/` directory. A missing section is an incomplete contract, not a task for later.

1. **Typography** — type hierarchy, display/body/caption role, weight strategy, Dynamic Type behavior
2. **Color** — semantic roles, primary action role, surface hierarchy, error/success roles, light/dark behavior
3. **Spacing** — spacing scale, screen gutter, component rhythm
4. **Shape** — radius language, border language, geometry character
5. **Surface** — flat / layered / material / translucent, elevation strategy, depth hierarchy
6. **Imagery** — photography / illustration / generated imagery, crop behavior (allowed aspect set `3:4 · 4:3 · 16:9 · 9:16 · 1:1`), content treatment, image hierarchy
7. **Iconography** — icon style, weight, filled/outlined rules
8. **Motion** — duration, easing/spring, direct manipulation, reduced motion
9. **Component States** — default, pressed, selected, loading, disabled, success, error
10. **Accessibility** — contrast, target size, Dynamic Type, VoiceOver semantics
11. **Adaptive Behavior** — compact phone, reference phone, large phone, tablet, landscape
12. **First Glance Preservation** — verification that typography/color/imagery/surface/motion do NOT invert the direction attention order

**Component registry sizing (fixed vs fluid).** Every `COMP / Name` entry in the §5 registry declares whether it is `fixed` (intrinsic size, never stretched) or `fluid` (stretches with content and locale). Never hard-code a height or a line count (counter-example: Card 120pt tall with a 1-line title breaks the moment a longer locale needs two lines — declare `fluid` with min/max bounds instead).

### P4: Per-Screen UI Specification

For each screen (`FS-XXX`; use the `WF-XXX` mapping when wireframes exist):

- Restate and preserve the Screen Value Contract, information budget, dominant carrier, and grouping/container justifications
- Apply the §5 tokens (use `${token.path}` references)
- Specify component variants + states (cite the `Design_Direction.md` §5 component registry)
- Specify motion intent (trigger + duration + reduced-motion variant)
- Specify accessibility (target size ≥44pt, contrast ≥4.5:1, VoiceOver order, Dynamic Type behavior)
- Specify adaptive behavior (compact / reference / large / tablet / landscape)
- Reference Source UC + Source EI (+ Source WF / Source FR when those stages exist)
- Use canonical local labels: frame `WF-XXX / Screen Name`, state `WF-XXX / state-name`, variant `WF-XXX / variant-name`, component `COMP / Name`
- Define how normal, empty, long-content, returning, and power-user states avoid meaningless emptiness or overload

**Important**: Do NOT prescribe exact pixel coordinates (`x=24, y=162, ...`) unless technical constraint. Exact placement, visual balancing, and optical alignment are implementation concerns, not spec content.

### P5: Verify First Glance Preservation

For each EI perceptual thesis:

```text
Direction First Glance: <perceptual anchor from Design_Direction>
UI realization: <how typography/color/imagery/surface realize this>
Verification: secondary object is NOT more prominent than primary task
```

If verification fails → adjust Visual Direction OR loop back to Design_Direction.

### P6: Run VD-Annex Checklist Review

Review each dimension (no weights, no scores — record complete/revise per dimension):

- Product / Behavior Fidelity
- Perceptual Fidelity
- Visual Hierarchy & Readability
- Accessibility
- Platform Fit
- Design-System Coherence
- Adaptive + State Completeness
- State Token Matrix complete (Rest + Hover/Active/Focus-Visible/Disabled/Loading × Light/Dark — every state mapped before approve; omit a state only with a written reason it cannot occur)
- Motion Appropriateness

**Revise and re-review when:**
- **A. Attention inversion** — EI says X wins first glance, but UI has Y dominating
- **B. Required decision becomes undiscoverable** — selection/comparison/confirmation/recovery not perceived
- **C. Suppressed element becomes focal** — peripheral (e.g. upgrade prompt) becomes focal
- **D. State attention contradicts Experience Intent** — error state must dominate for recovery, but visual keeps hero content winning
- **E. Container-driven hierarchy obscures value** — repeated/nested decorative boxes flatten unrelated information into equal visual weight
- **F. Value-density failure** — blank/empty/splash/onboarding state lacks meaningful value/next action, or overload hides evidence, recovery, or the primary decision

### P7: Record UI Domain Specs (VD Annex)

For each PRD feature group (1:1 with WF/FR/UX Flow), record the per-domain UI spec in `Design_Direction.md` §5 VD annex using 6-section structure:

| Section | Required content |
|---------|------------------|
| **A. Domain Overview** | What / Source WF + Source EI + Source UC list / Visual Direction reference (VD-XXX) / Entry-Exit summary |
| **B. Component Realization** | Each WF-XXX: Screen Value Contract + information budget/container audit + full UI spec with token mapping + states + variants + a11y + adaptive |
| **C. Motion Spec** | Each motion: trigger + duration + easing + reduced-motion variant |
| **D. Accessibility Mapping** | Contrast ratios, target sizes, VoiceOver order, Dynamic Type behavior, keyboard alternatives |
| **E. Adaptive Behavior** | Per-screen: compact / reference / large / tablet / landscape variants |
| **F. Cross-Domain References** | Hands off TO / FROM / shared components (cite the `Design_Direction.md` §5 component registry) |

### P8: Finalize VD Annex (Master Record)

- §1 Project Meta (project name, size, VD ID + strategy + presets)
- §2 Visual Direction Summary (key §5 decisions + VD ID + strategy)
- §3 Domain Map (auto-fill from `wireframes/0N-*.md` + `functional-requirements/0N-*.md` filenames, paired with WF + FR)
- §4 Component Realization Summary
- §5 Motion + Accessibility Highlights
- §6 UI Review Result (checklist outcomes per dimension)
- §7 Checklist status

Do NOT copy detailed UI content here — it lives in VD annex per-domain records.

## State writes (this skill owns)

- `design_direction.concept_direction`: orchestrator-owned — this skill presents the directions and writes the choice in `Design_Direction.md` §1 only; the orchestrator writes state after explicit user choice
- **VD-XXX** and **EI-XXX** allocation: this skill only (sequential, never renumbered), recorded in `Design_Direction.md` §5 VD annex and §2 EI Annex respectively
- `checklists.design_direction` = `"complete"` after VD-annex checklist self-verify (`"approved"` is orchestrator-owned, only after user Approve)
- `state.validator_runs` += the stage-3 design-direction gate run `{"stage": 3, "script": "validate_design_direction.py", "at": <ISO8601>, "result": "pass|fail", "failures": [...], "engine": "<engine-id>", "run-id": "<unique-per-run>"}` (`engine` + `run-id` non-empty REQUIRED; gate fails `record-incomplete` without them). Bootstrap: first run on a clean set still reports `gate-not-recorded` — append the pass entry ONLY when it is the sole remaining failure, re-run to exit 0 (`project-docs-workflow` §State writes).
- `completed_steps` includes 3 (stage 3 done)
- `design_direction.status` / `design_direction.confirmed_at`: orchestrator-owned (approved only after user Approve)
- Never set another block's keys

## Checklist

> Hỏi user khi thiếu info. Cấm bịa số liệu/URL/names. Ghi `DEFERRED: <câu hỏi>` vào item, không check bừa.

- [ ] **[REQUIRED]** post-selection prune done: §1 holds ONLY the winner (full detail); losers exist ONLY as one-line §3 archive rows
- [ ] **[REQUIRED]** §2A/§2B deepened in the same session (functional roles + bindings for every PRD §5 group; screen frame + attention law + touch rules; no downstream detail leaks)
- [ ] **[REQUIRED]** style reference folded when user supplied images (persisted files + extracted principles + scope fence); skipped silently otherwise
- [ ] **[REQUIRED]** §2 EI Annex allocated: every First Glance anchor has an `EI-XXX` row with Source UC + realizing VD (only Stage 3 mints EI; Stage 4/6 cite)
- [ ] **[REQUIRED]** entry-moment coverage: §1 records entry & first-value moment per direction; EI Annex holds a value/entry EI or a `no-entry` reason
- [ ] **[REQUIRED]** style reference (if any) binds §§4–5 only — no ref-derived rule in §2/§2A/§2B
- [ ] **[REQUIRED]** `concept_direction` recorded by the orchestrator only after explicit user choice (skill proposes in §1, never writes state)
- [ ] §4 strategy ∈ {Adopt, Blend, Derive}; §5 VD annex complete per allocation (incl. token tables)
- [ ] §6 numbers enforced by pointer; ergonomics inputs referenced (not duplicated)
- [ ] VD-annex checklist review complete on full UI design (all dimensions recorded complete/revise)
- [ ] First Glance Preservation verified for every Core screen
- [ ] Template Checklist sections run (`Design_Direction.md` §5 VD annex, incl. the 12-section contract)
- [ ] State keys written by owner only; no `[TBD]` placeholders
- Cross-screen visual consistency is a VD-annex checklist dimension (moved from wireframes audit — ui concern): Size (same height/width?) · Icon (same SF Symbol or asset?) · Label (same text?) · Color (same semantic color?)

## Approve

Follow `project-docs-lifecycle` for Approve / Modify / Pause presentation. Only on explicit Approve do the approved-side state writes land.

## Error Handling

- **Missing any upstream doc-set**: stop. Direct user to complete upstream steps first.
- **VD-annex checklist incomplete**: revise Visual Direction + per-screen UI spec. Cannot proceed to Roadmap.
- **Attention-check failure (attention inversion / decision undiscoverable / suppressed→focal / state attention)**: STOP. Loop back to Wireframes (Stage 5) if structural change needed. Do NOT silently override.
- **Conflict with PRD §7 architecture (navigation model)**: this is **not** a Wireframes loop-back — the structural owner here is the PRD, not Stage 5. Record a `PDR-` and STOP; the PRD is updated first. The anti-default-pattern rule (Phase A) may reject a tab-bar *default*; it may never overrule a navigation model the PRD has already fixed (`project-docs-contract` §Authority by Concern).
- **Blend mode scope violation** (secondary_scope >2 items or forbidden axis): STOP. Convert to Derive mode instead of violating scope rules.
- **Used design tokens before choosing strategy**: STOP. Choose Adopt/Blend/Derive FIRST — tokens are recorded in `Design_Direction.md` §5 only after the strategy is chosen.
- **Visual style requires layout change** (e.g., Glassmorphism needs more negative space): STOP. Loop back to Wireframes Gate — do NOT silently modify WF.
- **Visual style introduces new business behavior**: STOP. Reverse the change. If the behavior is needed, follow Design-Discovered Requirement Protocol (WF → UC → FR).
- **Tempted to modify UC/WF/EI/FR for visual reasons**: STOP. UI is read-only on upstream. Use loop-back.
- **Tempted to write a monolithic UI record**: STOP. The contract is product-level in `Design_Direction.md` §5; per-domain realization stays per-domain.

## Output Contract

**This output is an executable UI Design Blueprint (specification), NOT final UI.**

- File set: `specs/[project-name]/Design_Direction.md` — single record; the 12-section contract lives in its §5
- **Always split format** — never monolithic
- **1:1 slug alignment** with `wireframes/`, `functional-requirements/`, `ux-flows/`
- IDs: `VD-XXX` (sequential, globally unique, never renumbered)
- `Design_Direction.md` §5: 12 sections, all populated
- Design tokens: Adopt / Blend (max 2 axes) / Derive (all primitive+semantic+component+motion tokens)
- VD-annex checklist complete
- First Glance Preservation verified for every Core screen
- State file updated: `checklists.design_direction = "complete"` (orchestrator will set `design_direction.status = "approved"` + `confirmed_at` after user Approve)
- No silent modification of upstream (UC/WF/EI/FR/UX Flow)
- **Visual Status** in the VD annex stays `Not Render-Validated` (no render pipeline exists; validation is user approval)

**After UI Design Blueprint is approved, next step:**
```text
Orchestrator records VD-XXX in Design_Direction.md §5 VD annex, then proceeds to user approval.
```
