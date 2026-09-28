---
name: project-docs-design-direction
description: Orchestrate Step-3 design direction (3B concept + 3G UI direction + 3H sign-off) into Design_Direction.md. Owns orchestration and state sequencing; VD production stays in project-docs-ui (boundary: this skill decides WHAT/WHEN, ui executes HOW).
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Design Direction Orchestration (Step 3)

> Entry-point owner for the design-direction stage. Orchestrates 3B concept sprint, 3G UI-direction sequencing, and the 3H validation sign-off. VD production (Adopt/Blend/Derive, tokens, components, motion, UI Gate) stays in `project-docs-ui` — this skill never produces tokens or runs gates itself.

## Objective

Produce approved `Design_Direction.md` §§1–5 (concept directions + Identity + folded perceptuals + rejected archive + UI direction + VD annex) with user selection recorded as `concept_direction` and approvals recorded in `design_direction.*` state keys.

## Prerequisites (read in order)

1. `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` — output template (§§1–7)
2. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` — Product Concept Sprint protocol (anti-boxing + Identity Statement)
3. `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/SKILL.md` §18.6 — Concept Gate rubric
4. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` §5 Product Truth + `Overview.md` (medium/large)

## Phase A — Product Concept Sprint

Invoke `project-docs-wireframes` Phase A:

- generate **≥3 product-level concept directions** with distinct interaction metaphors / navigation models / mental models — never reskins
- run the anti-default-pattern checklist (no tab-bar/list-detail/template starting point without 2 documented rejected alternatives)
- name the **gesture vocabulary** per direction: tap/swipe/hold/drag repertoire plus 1–2 signature gestures (e.g., touch-hold confirm, radial-arc select) the direction depends on
- write the **Identity Statement** ("chất riêng"): one paragraph + 3 signature elements vs top-3 competitors from PRD research
- capture folded perceptual contracts per direction: **First Glance** (what dominates at first sight + why) + **Counter Hypothesis** (one genuinely different attention anchor, its impact, why the chosen thesis wins)
- persist everything in `Design_Direction.md` §§1–3: concept directions + gesture vocabulary + Identity Statement + First Glance/Counter Hypothesis + rejected-directions archive with reasons
- apply the Concept Gate rubric (`mobile-ui-master §18.6`) to §§1–3: per-direction scoring (Concept-Metaphor Fit, UC Coverage, Distinctiveness, Live-Product Potential, Feasibility, Coherence) plus hard-fails (reskin without rejected alternatives, incomplete anti-default checklist, missing/generic Identity Statement, absent rejected archive, fabricated research anchors)
- present scored directions; **user selects the direction**. Record `concept_direction = "Concept-X"` in state (`design_direction.concept_direction`)
- set `gate_results.concept = "passed"`; ask user: **Approve / Modify / Pause**

## 3G Orchestration (UI direction — production delegated)

With the approved concept:

1. Call `project-docs-ui` with approved `Design_Direction.md` §§1–3 as binding input
2. Enforce `Design_Direction.md` §6 numbers by pointer (4.5:1 text, 3:1 non-text, dark-mode luminosity re-measured) — this skill checks the pointer is cited, ui measures
3. Verify VD-annex recording: every allocated `VD-XXX` appears in `Design_Direction.md` §5 with thesis + scope + status + token tables (hex light/dark, typography scale, 4pt spacing grid, motion spring params, haptics per action class)
4. Confirm ergonomics inputs ride along by pointer (44pt targets, thumb-zone CTA, 390pt overflow — checked per-screen in FS QC + 6D gate, not duplicated here)
5. After UI Gate pass + explicit user Approve, set `design_direction.status = "approved"` + `design_direction.confirmed_at = now`

## 3H Sign-off (design validation)

Verify the design is committable:

1. `Design_Direction.md` §§4–5 complete: chosen UI direction recorded, every `VD-XXX` in the annex allocated by `project-docs-ui` after UI Gate
2. UI Gate §18.2 passed + First Glance Preservation holds
3. Explicit user approval recorded (`design_direction.status = "approved"`, `design_direction.confirmed_at = now`)

Step 4 may start only when `gate_results.ui = "passed"`, `design_direction.status = "approved"`, `design_direction.confirmed_at != null`, and `Design_Direction.md` §§4–5 are approved. Then set `gate_results.step3_complete = "passed"` and mark Step 3 complete.

## State writes (this skill owns)

- `design_direction.concept_direction` after explicit user direction choice
- `design_direction.status` = `"gate_passed"` → `"approved"` (approved only after user Approve)
- `design_direction.confirmed_at` = now (approved only after user Approve)
- `gate_results.concept/ui/step3_complete` = `"passed"` at their gates
- Never set another block's keys; never invent `VD-XXX` (ui allocates)

## Quality Check

- [ ] §§1–3 complete (≥3 directions + gesture vocabulary + Identity + First Glance/Counter Hypothesis + archive)
- [ ] `concept_direction` recorded only after Concept Gate pass + explicit user choice
- [ ] §4 strategy ∈ {Adopt, Blend, Derive}; §5 VD annex complete per allocation (incl. token tables)
- [ ] §6 numbers enforced by pointer at 3G orchestration; ergonomics inputs referenced (not duplicated)
- [ ] State keys written by owner only; no `[TBD]` placeholders

## Approve

Present the direction + scores + annex, then ask user: **Approve / Modify / Pause**. Only on explicit Approve do the approved-side state writes land.
