---
name: ios-project-docs
description: Create project documentation (PRD, Overview, Design Direction, screenFeature, wireframe, function, UX Flow, Roadmap) — 8-stage Concept-First pipeline. Use when creating full project documentation for a new project or resuming an interrupted set.
---

# Create Project Documentation

> Entry-point skill. Delegates to `project-docs-workflow`; entry point only — no logic lives here.

Create full project documentation for `<project-name> [options]`. This skill parses options, then delegates every stage to `project-docs-workflow`.

## When to Use

- New project doc set: invoke with `[project-name]`.
- Resume: invoke with `[project-name] --continue` (see Resume below).

## Objective

Parse options and delegate the 8-stage chain. No stage procedure lives here.

## Prerequisites

- Project scope and naming confirmed by the user — see `project-docs-workflow` §Prerequisites for the full read list.

## Options (parse from the skill input)

- `--size small`: skip `overview.md` inside Step 2 after user confirmation, 14-source research target, 1–2 roadmap phases, relaxed sub-spec rule
- `--size medium` (default): full pipeline, 28-source research target, 2–4 roadmap phases, normal sub-spec rule
- `--size large`: full pipeline, 35+ source research target, 4+ roadmap phases, strict sub-spec rule
- `--strict`: verify Suggested (OPTIONAL) checks too (default: REQUIRED only; unchecked REQUIRED holds progression)
- `--continue`: resume from `.project-docs-state.json`

### Unsupported options

- `--design-system [name]`: not accepted — design-system strategy is decided only at stage 3 UI direction (Adopt / Blend / Derive).
- `--visual-direction [id]`: not accepted — Visual Direction cannot be pre-declared because that bypasses stage 3 UI-direction reasoning and violates **No Premature Styling**.

> Screen count is a planning heuristic only — never a pass/fail quality quota.

---

## Step → Skill → Template map (canonical; the step sections below follow it verbatim)

| Step | Owner skill | Template(s) to read | Output | IDs allocated | Gate |
|---|---|---|---|---|---|
| 1 | `project-docs-prd` | `{{IDE_CONFIG_DIR}}skills/project-docs-prd/references/PRD.md` | `PRD.md` incl. Product Truth §5 + state init | UC/GF/AC/AF/BR-XXX (in §5) | PRD Checklist + size confirmed |
| 2 | `project-docs-prd` | `{{IDE_CONFIG_DIR}}skills/project-docs-prd/references/Overview.md` | `Overview.md` (skip iff small + user confirm) | none | Overview Checklist |
| 3 | `project-docs-design-direction` | `{{IDE_CONFIG_DIR}}skills/project-docs-design-direction/references/Design_Direction.md` | `Design_Direction.md` §§1–5 + VD annex | VD-XXX + EI-XXX (only here) | Collection + VD-annex checklists + user Approve + `validate_design_direction.py` |
| 4 | `project-docs-feature-screens` | `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/Feature_Screen.md` | `Feature_Screen.md` index + `feature-screens/` | FS-XXX + F-XXX (only here) | FS Checklist + `validate_handoff.py` |
| 5 | `project-docs-wireframes` | `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/Wireframes.md` + `wireframes/` | `Wireframes.md` + `wireframes/` + WF allocation | WF-XXX (only here, post-Gate) | Low-Fi + Prototype checklists + UX Direction Gate + `validate_wireframe.py` |
| 6 | `project-docs-fr` | `{{IDE_CONFIG_DIR}}skills/project-docs-fr/references/Functional_Requirements.md` + `functional-requirements/` | master + `functional-requirements/` | FR/NFR/ERR/VR-XXX (only here) | FR Checklist + Layout Leakage Test |
| 7 | `project-docs-flows` | `{{IDE_CONFIG_DIR}}skills/project-docs-flows/references/UX_Flows.md` + `ux-flows/` | `UX_Flows.md` + `ux-flows/` | Flow-XXX (only here) | Flow Checklist |
| 8 | `project-docs-roadmap` | `{{IDE_CONFIG_DIR}}skills/project-docs-roadmap/references/Project_Implementation_Roadmap.md` + `roadmap/` | master + `roadmap/` | Spec-XXX + Phase-N (only here) | Roadmap Checklist |

Supporting skills (all steps): `project-docs-lifecycle`, `project-docs-contract`.

---

## Checklist Integration

- After each step, run the corresponding template `## Checklist`.
- Step 3 runs: **concept collection checklist** (concept-sprint.md, at stage 3, applied to `Design_Direction.md` §§1–3) + **VD-annex checklist** (at stage 3 UI direction). Wireframe checklists (Low-Fi, Prototype, UX Direction decision) run at Step 5.
- Unchecked **[REQUIRED]** holds progression; **[OPTIONAL]** items verify unless `--strict` (with `--strict`, unchecked OPTIONAL also holds).

---

## State File (`.project-docs-state.json`)

Schema: `project-docs-state-v5`

Stores:

- `size`, `size_confirmed_at`
- `design_direction.{concept_direction, status, confirmed_at}`
- `featurescreen.{status, confirmed_at}`
- `current_step`, `completed_steps`, `checklists`

### State ownership (two-key protocol — there is no `generated` state)

**Per-doc skills own:**
- `checklists.<step> = "complete"` (after Checklist self-verify)
- one `validator_runs` entry per gate run at stages 3, 4, 5, 6, 8 — full schema `{"stage", "script", "at", "result", "failures", "engine", "run-id"}` with non-empty `engine` + `run-id` (see `project-docs-workflow` §State writes for the schema + gate bootstrap protocol)

**Orchestrator owns:**
- `status = "approved"` + `confirmed_at` (ONLY after user "Approve")
- `completed_steps`
- `design_direction.concept_direction` after explicit user direction choice
---

## Delegate (no procedure here)

For each step: read only the mapped template(s) + explicitly required upstream artifacts → invoke the mapped per-doc skill → run template Checklist → persist state → ask user **Approve / Modify / Pause**. Never bypass required Concept / Low-Fi / Prototype evidence or UI validation. Stage procedures live in the per-doc skills (step 3 concept protocol: `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md`, read by the design-direction skill; step 5 procedure: `project-docs-wireframes` §§5A–5D). Orchestration, stage stops, and resume are owned by `project-docs-workflow`.

## Stage evidence notes (pointers; procedure lives in per-doc skills)

- Step 4 layout — exactly this, nothing else: `Feature_Screen.md` master index (one row per screen, nothing inline) + `feature-screens/FS-NNN-[slug].md` (one file per screen). Per-screen specificity is the whole point of this stage (see `project-docs-feature-screens`).
- Step 4→5 trace: screens recorded with UC trace only, NO `WF-XXX`/`FR-XXX` links; the wireframe stage allocates `WF-XXX` and back-fills FS↔WF links into the corresponding `FS-XXX` §1 trace (sole exception to feature-screens file ownership).
- Step 5 ergonomics (see `project-docs-wireframes`): touch targets ≥44pt, primary CTA inside the thumb zone, no layout overflow at 390pt width.
- **Target platform** (read PRD §7.1 `Devices`; default iPhone): Stages 3 and 5 pick the matching design knowledge libraries — `apple-design-iphone` (default), `apple-design-ipad` + `tablet-ux-fundamentals`, `apple-design-watch` + `wearable-ux-fundamentals`, `apple-design-widget` + `widget-ux-fundamentals`, or `apple-design-iphone-duo` + `foldable-ux-fundamentals`. `mobile-ux-fundamentals` applies on every platform.
- Step 5 ethics + Step 6 dark-pattern screen (see `project-docs-wireframes`, `project-docs-fr`): flag nagging / streak-anxiety / toxic-positivity / false-hierarchy; every flagged FR requires an explicit exit path or consent record + reviewer sign-off.
- Step 3 contrast (see `project-docs-design-direction`): 4.5:1 text, 3:1 non-text, dark-mode luminosity re-measured.
- Step 6 source: derive FR from PRD Product Truth (§5) + approved FS-XXX screens relevant to the FR set; NEVER derive FR from layout (`WF → FR` banned; design discoveries go FS/DD/Wireframes → candidate → PRD §5 → FR).
- Step 7: TF/SF error cover must cite the FS §7 mapping (see `project-docs-flows`).
- **English only** — every artifact in the set is written in English (contract §Non-Negotiable Rules 21). The product's own name and proper nouns keep their spelling; quoted user-facing copy stays in the product's UI language and is marked as UI copy. The templates ship English skeletons — mirror their language.

## ID ownership

- `WF-XXX`: only `project-docs-wireframes`, after UX Direction Gate
- `VD-XXX`: only `project-docs-design-direction`, after VD-annex checklist
- `FS-XXX`: only `project-docs-feature-screens`, at Step 4, before WF/FR (WF links back-filled at Step 5 by `project-docs-wireframes` — the sole exception to feature-screens file ownership)
- `FR-XXX`: only `project-docs-fr`, at Step 6
- `Flow-XXX`: only `project-docs-flows` (canonical; `TF-/SF-XXX` are deprecated aliases, never minted in new docs)
- PRD Product Truth never references canonical WF
- EI-XXX: only `project-docs-design-direction`, at Stage 3 (`Design_Direction.md` §2 EI Annex) — the `UC- → EI- → WF- → VD-` bridge. Stage 4 cites the EI it serves; Stage 5 cites `Source EI`; no stage after 3 mints one.

## Resume

Pointer — resume is owned by `project-docs-workflow` §Resume protocol (read state → verify artifacts → verify checklist evidence → first incomplete step). `--continue` starts there. UI-direction approval resume requires: `checklists.design_direction = "complete"`, `design_direction.status = "approved"`, `design_direction.confirmed_at != null`, `Design_Direction.md` §§4–5 approved.

## Completion (after Step 8 approved)

Summary shape: see `project-docs-workflow` §Output Contract. Offer next step: the `ios-swiftui-architect` skill on `<feature-name>`. Completion is not Step 9 and must not alter `current_step` to 9.

## Usage

Invoke the `ios-project-docs` skill with `<project-name> [options]`:

```text
MyProjectName
MyProjectName --size small
MyProjectName --size medium
MyProjectName --size large
MyProjectName --strict
MyProjectName --continue
```
