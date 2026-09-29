---
name: project-docs-design-direction
description: Orchestrate stage 3 design direction (concept collection + UI-direction sequencing) into Design_Direction.md. Owns orchestration and state sequencing; VD production stays in project-docs-ui (boundary: this skill decides WHAT/WHEN, ui executes HOW).
allowed-tools: Read, Write, Edit, Grep, Glob
---

# Design Direction Orchestration (Step 3)

> Entry-point owner for the design-direction stage. Orchestrates concept collection and UI-direction sequencing. VD production (Adopt/Blend/Derive, tokens, components, motion, UI validation) stays in `project-docs-ui` — this skill never produces tokens or scores rubrics itself.

## Objective

Produce approved `Design_Direction.md` §§1–5 (concept directions + Identity + folded perceptuals + rejected archive + UI direction + VD annex) with user selection recorded as `concept_direction` and approvals recorded in `design_direction.*` state keys.

## Prerequisites (read in order)

1. `{{IDE_CONFIG_DIR}}doc-templates/Design_Direction.md` — output template (§§1–7)
2. `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md` — Product Concept Sprint protocol (anti-boxing + Identity Statement)
3. `Design_Direction.md` §§1–3 collection checklist (this skill §Phase A — completeness only, no scoring rubric)
4. `{{IDE_CONFIG_DIR}}specs/[project-name]/PRD.md` §5 Product Truth + `Overview.md` (medium/large)

## Phase A — Product Concept Sprint

Invoke `project-docs-wireframes` Phase A:

- generate **≥3 product-level concept directions** with distinct interaction metaphors / navigation models / mental models — never reskins
- run the anti-default-pattern checklist (no tab-bar/list-detail/template starting point without 2 documented rejected alternatives)
- name the **gesture vocabulary** per direction: tap/swipe/hold/drag repertoire plus 1–2 signature gestures (e.g., touch-hold confirm, radial-arc select) the direction depends on
- write the **Identity Statement** ("chất riêng"): one paragraph + 3 signature elements vs top-3 competitors from PRD research
- capture folded perceptual contracts per direction: **First Glance** (what dominates at first sight + why) + **Counter Hypothesis** (one genuinely different attention anchor, its impact, why the chosen thesis wins)
- persist everything in `Design_Direction.md` §§1–3: concept directions + gesture vocabulary + Identity Statement + First Glance/Counter Hypothesis + rejected-directions archive with reasons
- completeness-check §§1–3 against the collection checklist (≥3 directions, anti-default-pattern checklist done, Identity Statement present, rejected archive with reasons, research anchors sourced — no scoring, no weights, no hard-fails)
- present the directions; **user selects the direction**. Record `concept_direction = "Concept-X"` in state (`design_direction.concept_direction`)
- set `checklists.design_direction = "complete"`; ask user: **Approve / Modify / Pause** (orchestrator records `"approved"` only on explicit Approve)

## UI-Direction Orchestration (production delegated)

With the approved concept:

1. Call `project-docs-ui` with approved `Design_Direction.md` §§1–3 as binding input
2. Enforce `Design_Direction.md` §6 numbers by pointer (4.5:1 text, 3:1 non-text, dark-mode luminosity re-measured) — this skill checks the pointer is cited, ui measures
3. Verify VD-annex recording: every allocated `VD-XXX` appears in `Design_Direction.md` §5 with thesis + scope + status + token tables (hex light/dark, typography scale, 4pt spacing grid, motion spring params, haptics per action class)
4. Confirm ergonomics inputs ride along by pointer (44pt targets, thumb-zone CTA, 390pt overflow — checked per-screen in FS checklist, not duplicated here)
5. After VD-annex checklist complete, set `checklists.design_direction = "complete"`; ask user: **Approve / Modify / Pause** (orchestrator records `design_direction.status = "approved"` + `confirmed_at` only on explicit Approve)

## State writes (this skill owns)

- `design_direction.concept_direction` after explicit user direction choice
- `checklists.design_direction` = `"complete"` after this skill's self-verify (`"approved"` is orchestrator-owned, only after user Approve)
- `design_direction.status` / `design_direction.confirmed_at`: orchestrator-owned (approved only after user Approve)
- Never set another block's keys; never invent `VD-XXX` (ui allocates)

## Checklist

> Hỏi user khi thiếu info. Cấm bịa số liệu/URL/names. Ghi `DEFERRED: <câu hỏi>` vào item, không check bừa.

- [ ] **[REQUIRED]** §§1–3 complete (≥3 directions + gesture vocabulary + Identity + First Glance/Counter Hypothesis + archive)
- [ ] **[REQUIRED]** `concept_direction` recorded only after explicit user choice
- [ ] §4 strategy ∈ {Adopt, Blend, Derive}; §5 VD annex complete per allocation (incl. token tables)
- [ ] §6 numbers enforced by pointer at UI-direction orchestration; ergonomics inputs referenced (not duplicated)
- [ ] State keys written by owner only; no `[TBD]` placeholders

## Approve

Present the direction + annex, then ask user: **Approve / Modify / Pause**. Only on explicit Approve do the approved-side state writes land.
