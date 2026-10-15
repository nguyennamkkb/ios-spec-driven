---
name: project-docs-feature-screens
description: Build the Step-4 Feature Screen set — function map with frozen F-XXX, per-screen FS-XXX build contracts with UC/EI trace, and the machine handoff gate — before any FR or wireframe work. Use when specifying per-screen build contracts before FR derivation and wireframe composition.
---

# Create Feature Screen Document Set

## When to Use

- PRD Product Truth (§5 + §8 screen inventory) is approved
- Design Direction §§1–3 are approved (direction + EI Annex with screen-agnostic theses)
- Need the per-screen build contract — trace, sections, fields, actions, states, error cover — before FR derivation and wireframe composition

## Objective

Generate the **split Feature Screen document set** at `specs/[project-name]/`:

```
Feature_Screen.md                       # Master index (≤200 lines): one row per screen, nothing inline
feature-screens/
├── _function-map.md                    # Frozen function inventory (P0; F-XXX minted ONLY here)
├── FS-NNN-[slug].md                    # One file per screen (follows skills/project-docs-feature-screens/references/Feature_Screen.md §§1–10)
└── ...
```

**Outputs:**
- `F-XXX` IDs (minted here, frozen afterwards, cited by FS §5 + carried into FR)
- `FS-XXX` screens (one per PRD §8 inventory entry, in §8 order, with UC + EI trace)
- Per-screen sections, typed fields, actions with enabled-condition + loading/success/failure
- 6 screen states + per-screen error mapping
- Per-screen Function Visibility Matrix + Counter Hypothesis
- 3–6 Given/When/Then acceptance criteria per screen
- Machine handoff gate pass (bare, pre-backfill) recorded in state

## Prerequisites

- `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/Feature_Screen.md` — per-screen build-contract template §§1–10 (read first; copied once per screen, never concatenated)
- `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/_function-map.md` — function-map seed (P0 inventory table + audits)
- `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/_onboarding.md` — onboarding-set contract (read when the PRD §8 inventory holds onboarding screens; §§2–3 bind P0/P4–P5)
- `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/_visual-research.md` — visual-research contract (read when the stage-4 hook triggers; ANALYSIS feeds P0/P1/P4 thinking, never behavior source)
- `{{IDE_CONFIG_DIR}}skills/project-docs-contract/references/_actions-catalog.md` — reaction vocabulary (for citing UI feedback)
- `{{IDE_CONFIG_DIR}}skills/mobile-ui-master/references/12-creative-information-composition.md` — Screen Value Contract, information budget, container justification
- `mobile-ux-fundamentals` — screen hierarchy (§2), component + interaction-state anatomy (§5), presentation surfaces (sheet/dialog/snackbar/banner), and state lifecycle idle/loading/empty/error/offline (§6) — justify §3 sections, §6 states, and §8 visibility with these, not taste
- `project-docs-lifecycle` — Lifecycle: dir setup, file safety, user confirmation (invoke)
- `project-docs-contract` — Workflow contract: slug alignment + sub-spec rule + ID ownership (invoke)
- `specs/[project-name]/PRD.md` — REQUIRED: Product Truth §5 (Source UC refs + feature groups) + §8 screen inventory + §7 navigation model
- `specs/[project-name]/Design_Direction.md` §§1–3 — REQUIRED: approved concept direction + Identity Statement + First Glance/Counter Hypothesis + §2 EI Annex
- `specs/[project-name]/Overview.md` — vision/architecture context (medium/large; skipped when small)

## Non-Negotiable Rules

Shared rules (file location, file safety, user confirmation, chain/ID ownership) → `project-docs-lifecycle` + `project-docs-contract`, never restated here.

1. **FS-XXX and F-XXX IDs allocate here ONLY.** No other skill allocates FS-XXX or F-XXX — not upstream (PRD, Design Direction), not downstream (FR, wireframes, flows).
2. **No forward links at this stage.** Screens record UC + EI trace only. `WF-XXX` / `FR-XXX` links attach at their stages, never here. (Sole exception, owned elsewhere: at Step 5 the wireframes skill back-fills allocated `WF-XXX` into each `FS-XXX` §1 trace — see P5 and the Output Contract.)
3. **No VD tokens, no visual styling.** Colors, fonts, spacing values, motion curves stay in `Design_Direction.md` §§4–5.
4. **No silent override of PRD §7.** If a screen needs a navigation/architecture model different from PRD §7.2, record a `PDR-` entry and update the PRD first — never apply it in an FS file.
5. **Screen Value Contract is per-screen.** Every FS records primary value/action, minimum evidence, supporting/deferred information, and its dominant information carrier. When the minimum evidence / dominant carrier is an **image**, record its `role` (`evidence` / `illustration` / `empty-state` / `brand`) + `alt-intent` + `source` (`produced` / `in-app`) in §3 — never aspect, prompt, or style (Stage 5 owns the asset spec; §3 carries the role + source only). `source: produced` obliges a Stage-5 `AST-XXX` brief; `source: in-app` is a visual composed from live data and needs none. A missing `source` is read as `produced`.
6. **Function is not control.** Every function is a user-observable capability/outcome (`verb + object`), never a UI control.
7. **Always create split format** — master index + one file per screen in one pass. Never produce a monolithic intermediate.
8. **Missing info stays `DEFERRED: <question>`** — never invented.
9. **Persist before review**: the frozen function map MUST exist before any per-screen file cites it.
10. **No screen inflation.** A new `FS-XXX` is valid only on a change of context. Modal / Bottom Sheet / Accordion / Dialog / Tooltip, and the Error/Empty/Loading states, MUST NOT get their own FS — they are UI States of the parent screen.

## Workflow

### P0: Build Function Map — BEFORE any per-screen file

**Scope.** This procedure runs FIRST, BEFORE writing any `feature-screens/FS-NNN-[slug].md` file. At later stages the map is frozen input: downstream cites `F-XXX` as-is, never re-mints. `F-XXX` (`F-NNN` sequential) is minted ONLY here and is frozen afterwards. Presentation (sheet / fullscreen / inline) is NOT decided here — Step 5 decides.

1. **Seed the map.** Copy `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/_function-map.md` to `specs/[project-name]/feature-screens/_function-map.md` (`cp -n`; never overwrite a frozen map).
2. **Extract functions from PRD §5 via UCs.** One function = one user-observable capability/outcome (`verb + object`, e.g. `Generate result`) — never a UI control (no buttons, spinners, cards, animations). One row per function: `UCs` trace, `Type` (`Core` / `Input` / `Browse` / `Configure` / `Transform` / `Review` / `Manage` / `Share` / `Recovery` / `Support` / `System`), scores `GoalCrit` / `UserVal` / `Freq` / `Aha` / `DepUnlock` (1–5), `Biz` (0–5), `Friction` (1–5), `Priority` (`P0`–`P3`), `Evidence` (`PRD` / `INFERRED` / `RECOMMENDED`; missing info stays `DEFERRED: <question>`, never invented), `Depends on`, and `Screen` (`FS-XXX` + role `Primary` / `Secondary` / `Supporting`).
3. **Score, then band.** Bands: `P0` core/required / `P1` high / `P2` useful / `P3` supporting/later. Override the band on hard constraint: legal/safety/auth dependency → at least `P0` where applicable; a required dependency of a `P0` function → at least `P1`. `P0` iff `GoalCrit ≥ 4` or a hard constraint applies. `Friction` is a placement/optimization penalty only — never a reason to delete a valuable function. Never equate high priority with first-screen placement.
4. **Dedup in 4 passes.** (a) Duplicates: same intent/input/output/outcome → `DUPLICATE` / `VARIANT` / `CONTEXTUAL_DUPLICATE`. (b) Missing: walk `trigger → input → decision → action → result → confirm → next` per goal and add absent input/review/manage/recovery/resume/confirm functions. (c) Dependencies: record hard vs soft `Depends on` links. (d) Coverage: every UC maps to ≥1 function, or explicit `NOT MAPPED`.
5. **Screen Necessity Test.** A dedicated screen needs ≥1 strong reason: `distinct-goal` (distinct user goal/context) / `focus-task` (multi-step or prolonged task needs focus) / `distinct-object` (distinct entity with several functions) / `entry-point` (own entry/re-entry or deep-link need) / `persistent-state` (state users return to) / `decision-complexity` (information/decision density deserves space) / `top-level-area` (independently accessed product area). Weak reasons alone NEVER justify a screen: own button, looks-like-a-page, another view is cheap, needs a label/title, cleaner code structure. Record exactly one (the strongest) as the FS §1 `Necessity` line.
6. **Overload check.** Flag `OVERLOADED` when: more than one unrelated primary goal; functions span different user contexts; repeated mental-model switching; critical functions compete for attention; multiple long-running or independent workflows coexist; a secondary flow has its own start/end state; the screen must explain too many unrelated concepts. Function count alone is not the test.
7. **Merge/split.** Merge when: same goal, same object/context, same task session, frequently used together, no independent re-entry, leaving would lose context. Split when: goal changes, object/context changes substantially, cognitive load runs high, workflow is long/prolonged, users/permissions/entitlements differ materially, a branch has independent start/end/re-entry, or the area is a genuine top-level destination. Deciding question: would separation make the task materially clearer, or merely add navigation?
8. **Assign + freeze.** Fill each row's `Screen` (`FS-XXX` + role); every non-obvious assignment gets a one-sentence rationale. A function repeats on two screens only with a contextual reason (different intent/object/stage/frequency); otherwise consolidate. Then freeze: downstream stages cite `F-XXX`, never re-mint or renumber.
- **Onboarding value cover.** When the PRD §8 inventory holds onboarding screens, the map holds ≥1 `P0`/`P1` function per onboarding screen (see `references/_onboarding.md` §2 Rule 3) — the value each screen will prove.
- **Visual-research hook (required, P0).** `ANALYSIS.md` function-distribution informs Necessity/merge-split thinking only — it never creates, deletes, or reprioritizes functions; map rows still derive from PRD §5. The manifest always exists (required Stage-3 output); a missing one fails the gate before P1 (see `_visual-research.md` fence 3/6).
- b2-… batch informs Necessity/hero/tier thinking; b3-… batch informs §3 grouping/Counter (b1-concept batch stays Stage-3 scope, never feeds the map).

Per-screen FS files MUST cite this map: every §5 action carries exactly one `F-XXX`; every §1 carries exactly one closed-list `Necessity` reason (see `skills/project-docs-feature-screens/references/Feature_Screen.md`).

### P1: Restate Intent per Screen — MANDATORY before writing

**Do NOT select design system here.** Design tokens are recorded in `Design_Direction.md` §5 VD Annex at stage 3 UI direction — not at this stage.

For each screen in the PRD §8 inventory:

1. **Read direction intent from `Design_Direction.md` §§1–3** — get selected direction, First Glance, Counter Hypothesis, Identity Statement.
2. **Cite the EI whose thesis describes THIS screen** (from the §2 EI Annex). An EI is a perceptual anchor, not a category — citing an anchor that lands on another screen's job is a wrong trace, not a loose one. If this screen's anchor is not in the annex, that is a Stage-3 gap: raise it, do not stretch an existing EI to cover it.
3. **Restate the Screen Value Contract**: primary value/action, minimum evidence, supporting/deferred information, and memorable carrier. Treat it as an invariant alongside First Glance.
4. **Verify the screen can exist as its own context** via the P0 Necessity Test (exactly one strongest reason recorded in §1). A screen §8 lists but this stage defers is recorded as `deferred` in `Feature_Screen.md` with the reason; a screen this stage adds that §8 does not list is a §8 gap — fix §8 first.
- **Onboarding screens** follow `references/_onboarding.md` §3 on top of the above (hero imagery, value-proof, personalization) — the six read as one first-run argument, each proving one `P0`/`P1` function.
- **Visual-research cites.** §3 grouping, §8 tier rationale, Counter Hypothesis, and hero carrier choice may cite `visual-research/…` ANALYSIS rows as structural precedent; every cite resolves under `references/` or the gate fires `visual-ref-dangling`.
- Cite form: see `visual-research/b2-… (ANALYSIS group Gx)` and `visual-research/b3-… (ANALYSIS group Gx)` (b1-… stays Stage-3 scope); map rows still derive PRD §5.

### P2: Read Context (Selective per Screen)

**Selective-read rule**: for each per-screen FS file you generate, read **only** what that screen needs:

1. `PRD.md` §5 Product Truth (this screen's feature group, UCs, GF flows, ACs) + §8 (inventory position) + §7 (navigation model — cite, never override)
2. `Design_Direction.md` §§1–3 (selected direction, First Glance, Counter Hypothesis, Identity) + §2 EI Annex (this screen's EI thesis)
3. `Overview.md` (vision/architecture context, medium/large)

**Cache once** (do not re-read for every screen):

- `skills/project-docs-contract/references/_actions-catalog.md`
- Frozen `feature-screens/_function-map.md` (P0 `F-XXX` behind every §5 action)

**Do NOT read forward.** No `FR-XXX` / `WF-XXX` sources exist yet at this stage — two-phase trace, phase 1 records UC trace only.

### P3: Create Directory Structure

```bash
mkdir -p specs/[project-name]/feature-screens
```

### P4: Generate Per-Screen Files + Master Index

For each PRD §8 inventory entry (in §8 order):

#### 4.1 Determine file path

```
slug = lowercase(screen_name).replace(" & ", "-").replace(" ", "-")
file_path = feature-screens/FS-NNN-[slug].md
# FS-NNN matches this screen's position in PRD §8
```

#### 4.2 Generate the file using the §§1–10 skeleton
Every per-screen file MUST follow `skills/project-docs-feature-screens/references/Feature_Screen.md` §§1–10:

| Section | Required content |
|---------|------------------|
| **§1. Identity + Trace** | `FS-XXX` + PRD §5 feature group (verbatim) + `UC-XXX` + `EI-XXX` trace + Status + exactly one closed-list `Necessity` reason. NO `WF-XXX`/`FR-XXX` links (back-fill receptacle only — see P5). |
| **§2. Entry / Exit** | Entry points (with params) + exit targets + back behavior. Paths INTO the screen, not a description of its contents. |
| **§3. Sections + Components** | Ordered sections, composition + grouping justification only (no styling). Every section carries BOTH `touch target` (≥44pt or exception + rationale) and `safe-area notes`. |
| **§4. Fields (typed)** | THIS screen's inputs only: type + required + validation + error key. `n/a` with a reason for input-free screens — never copied rows. |
| **§5. Actions** | One row per action: trigger + enabled-condition + loading/success/failure mapping + exactly one `F-XXX` from the frozen map. |
| **§6. Screen States** | Exactly one active at a time: `loading` / `content` / `empty` / `error` / `offline` / `permission-denied` (N/A with reason where inapplicable). |
| **§7. Error Mapping** | Only failures THIS screen can produce: failure → user message → recovery. |
| **§8. Function Visibility Matrix** | One row per element; Visibility cell holds exactly one class token (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`); at most ONE `IMMEDIATE` per screen; rationale cites value, never taste. Plus Counter Hypothesis (mandatory for Core/Supporting; Commodity allows `N/A` + reason). This matrix is an internal toolkit convention for organizing attention, not an ISO/IEEE/W3C standard — never cite it as one. Division of labour: FS sets the display TIER (`IMMEDIATE`…`RARE`); WF chooses the MECHANISM (visible / contextual / defer / inline / sheet). |
| **§9. Acceptance** | 3–6 Given/When/Then, each naming a value/element/state that exists only on this screen. |
| **§10. Checklist** | Self-verify every item before declaring complete. |

**Per-screen specificity is the whole point of this stage.** §2, §4, §5, §7 and §9 read differently on every screen — a block that would read identically on another screen is boilerplate, not a build contract.

#### 4.3 Rewrite Feature_Screen.md as master index

Overwrite with one row per screen and nothing else:

- `FS-XXX` + screen name + PRD §8 position (or `deferred` + reason)
- Source UCs + EI per row (trace only, no detail)

A `Feature_Screen.md` containing screens inline is a monolithic document — no downstream stage can address one screen, and the machine gate refuses to pass it.

### P5: Checklist and Handoff Gate

1. **Run Checklist sections** at end of:
   - `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/Feature_Screen.md` (§§1–10 per screen + cross-document items)
   Self-verify every item before declaring complete.
2. **Run the machine handoff gate BARE (pre-backfill)**: `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>`. Non-zero exit blocks Stage 5. Any `WF-XXX`/`FR-XXX` cite fails here — phase 1 records UC trace only. The run is appended to `state.validator_runs` as `{"stage": 4, "script": "validate_handoff.py", "at": <ISO8601>, "result": "pass|fail", "failures": ["<file>:<line> <check>"], "engine": "<engine-id>", "run-id": "<unique-per-run>"}` (`engine` + `run-id` non-empty, REQUIRED — the gate fails `record-incomplete` without them). A checklist item ticked in prose is not a gate; this is. Bootstrap: the first run on a clean set still reports `gate-not-recorded` (expected) — fix content first, append the pass entry ONLY when it is the sole remaining failure, re-run to exit 0 (full protocol: `project-docs-workflow` §State writes).
2b. **Onboarding sets** additionally satisfy `references/_onboarding.md` §§2–3; the gate enforces `onboarding-min-6`, `onboarding-hero-missing`, `onboarding-value-proof`.
2c. **Visual-research cites** resolve to manifest keeps or the gate fires `visual-ref-no-manifest` / `visual-ref-dangling` (see `_visual-research.md` §6).
2d. Structural visual checks are append-only: the gate additionally fails `visual-analysis-missing` / `visual-grouping-missing` / `visual-informs-missing`; existing `visual-research-missing`, BARE/`--allow-backfill`, `no-state`/`gate-not-recorded` semantics unchanged. Record provenance (`engine` + `run-id`, `record-incomplete`) and the bootstrap protocol apply — see `project-docs-workflow` §State writes.
3. Fix any items that fail the check.
4. Update state file: `checklists.featurescreen = "complete"`, `completed_steps` includes 4.
5. Follow `project-docs-lifecycle` Phase 4: present delivery summary, ask user to approve, modify, or pause.
6. **Back-fill receptacle (written by others, never here).** After Step 5 allocates `WF-XXX`, the wireframes skill writes each `WF-XXX` into the corresponding `FS-XXX` §1 trace (two-phase trace, phase 2). Re-runs of the gate AFTER that back-fill must pass `--allow-backfill`, or the gate correctly fires on the legal back-fill. This skill never writes `WF-XXX` itself — the Step-5 back-fill is the SOLE exception to this skill's file ownership.

## State writes

Owned keys (this skill writes ONLY these):

- `checklists.featurescreen = "complete"`
- `completed_steps` includes 4
- `state.validator_runs` += `{"stage": 4, "script": "validate_handoff.py", "at": <ISO8601>, "result": "pass|fail", "failures": [...], "engine": "<engine-id>", "run-id": "<unique-per-run>"}` (one entry per gate run; `engine` + `run-id` non-empty REQUIRED; see P5 bootstrap)

## Checklist

Validation by (pointer — item texts live in the template; gate commands stay here):

- **Checklist sections** at end of `{{IDE_CONFIG_DIR}}skills/project-docs-feature-screens/references/Feature_Screen.md` (per-screen §§1–10 + cross-document items) — self-verify every item before declaring complete.
- **Machine handoff gate (Stage 4 → Stage 5)** — after Stage 4 is complete, run `python {{IDE_CONFIG_DIR}}scripts/validate_handoff.py <spec-dir>` BARE (pre-backfill: any WF/FR cite fails). Non-zero exit blocks Stage 5. The run is appended to `state.validator_runs` (with `engine` + `run-id`; gate fails `record-incomplete` without them). First clean run still reports `gate-not-recorded` — append the pass entry ONLY when it is the sole remaining failure, re-run to exit 0 (`project-docs-workflow` §State writes). A checklist ticked in prose is not a gate; this is.

## Error Handling

- **No direction intent / no EI Annex from Design Direction**: stop. Direct user to complete concept + Identity + First Glance/Counter Hypothesis + EI Annex first.
- **No EI thesis describes this screen**: STOP. That is a Stage-3 gap — raise it, do not stretch an existing EI to cover another screen's job.
- **Screen needs a different navigation model than PRD §7.2**: STOP. Record a `PDR-` entry and update the PRD first. Do NOT silently override.
- **Screen §8 lists but deferred / screen added but §8 gap**: record `deferred` + reason in the index, or fix §8 first.
- **Visual styling selected outside stage 3 UI direction**: STOP. Design tokens are chosen at stage 3 UI direction and recorded in `Design_Direction.md` §5. Remove any visual styling from feature screens.
- **FS-XXX / F-XXX ID reused**: STOP. IDs are sequential and globally unique. Renumber the newcomer, never the existing.
- **More than one `IMMEDIATE` in §8**: hierarchy failure — demote until exactly one answers the screen's central question.
- **Handoff gate fails**: revise, re-run the gate; never proceed to Stage 5 on a failing gate.
- **Checklist incomplete**: revise, re-run checklist.

## Output Contract

- File set: `specs/[project-name]/Feature_Screen.md` (master index, ≤200 lines, rows only) + `specs/[project-name]/feature-screens/FS-NNN-[slug].md` (one per screen, §§1–10) + `specs/[project-name]/feature-screens/_function-map.md` (frozen inventory, flat — never split per screen)
- **Always split format** — never monolithic
- **FS-NNN numbered in PRD §8 inventory order** (deferred screens recorded, never silently dropped)
- IDs: `FS-XXX` (sequential, never renumbered) + `F-XXX` (sequential, minted ONLY here, frozen after)
- Every FS §1 traces `UC-XXX` + `EI-XXX` and records exactly one closed-list `Necessity` reason
- Every FS §5 action cites exactly one `F-XXX`; every `F-XXX` maps to ≥1 screen (no orphans)
- No `WF-XXX` / `FR-XXX` links written at this stage (phase-1 trace only)
- Machine handoff gate ran clean (bare) and the run is in `state.validator_runs`
- No design tokens, no visual styling in this output (UI Design step concern)
- Every §3 section carries `touch target` + `safe-area notes`; touch targets ≥44pt; primary CTA in thumb zone; no overflow at 390pt width
- Every reaction cites `skills/project-docs-contract/references/_actions-catalog.md §X.Y` (template catalog; the project copy under `use-cases/` is seeded later at Stage 6 — FR P2)
- **Ownership exception (sole):** `FS-XXX` §1 trace receives `WF-XXX` back-fill writes from `project-docs-wireframes` at Step 5. No other skill writes files owned by this skill.
