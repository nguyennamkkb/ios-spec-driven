---
name: mobile-spec
description: Entry point and orchestrator of the mobile spec set (iOS or Android) (mobile-prd → mobile-design-direction → mobile-wireframe → mobile-screens → mobile-flow → mobile-logic → mobile-roadmap). Starts a new spec, resumes an interrupted one at the right step, reports where the spec stands (approved / in review / not started, stale files, open change requests) and hands off to the skill that owns the next step. Use whenever the user wants to start an iOS app spec or project docs, continue or resume the spec, asks "what's next", "where are we", "status of the spec", or calls /mobile-spec.
---

# mobile-spec — Start, resume and route the spec

This skill writes no spec content. It decides **which step comes next** and invokes the skill that owns it. Every step keeps its own rules, gates and stops; this skill only keeps the order and the user's approvals intact.

## The chain

| Step | Skill | Writes | Stops for the user |
|---|---|---|---|
| 1 | `mobile-prd` | `spec/00-market.md` (optional), `spec/01-prd.md` | approve market file · approve PRD |
| 2 | `mobile-design-direction` (+ `asset-generator`) | `spec/02-design-direction.md`, `spec/02-components.md`, `spec/00-figma-todo.md`; foundations, components and three proof screens in Figma | confirm the Imagery palette · confirm the three proof screens and the style anchor image · confirm the drawn proof with the foundations and components · approve |
| 3 | `mobile-wireframe` (+ `mobile-onboarding`) | `spec/03-wireframes/` (inventory with order, names, FBK and TIP, then one semantic document per screen `WF-SCR-NN-<slug>.md` with blocks, information grid, capability states and copy: splash → 7–13 onboarding → home → inner) | approve inventory · approve wireframes |
| 4 | `mobile-screens` (+ `mobile-onboarding`, `asset-generator`) | draws each document in Figma (one frame per `WF.S` in its `SCR-NN` section) → self-review → sync node ids back into the document; `04-screens/_assets.md` | review splash + onboarding · approve drawn set |
| 5 | `mobile-flow` | `spec/05-flows.md`; prototype links and the flow board `00 · Flow · Overall map` in Figma | approve |
| 6 | `mobile-logic` | `spec/06-logic/` | approve |
| 7 | `mobile-roadmap` | `spec/07-roadmap.md` | approve, then hand off to `/q-plan` |

`mobile-trace` checks IDs and traceability throughout. Steps 2–5 work on the user's Figma file through the figma-agent MCP (`figma_status`): step 2 reads either the product's drawn screens or a read-only reference file whose style it inherits, draws the three proof screens itself, and stops only when no file at all is connected (conventions 13.1).

Trace commands below use the copy shipped with `mobile-trace`: `python3 {{IDE_CONFIG_DIR}}skills/mobile-trace/scripts/trace.py <command>`, run from the project root.

## 1. Find out where the spec stands

1. No `spec/` folder → **new spec**, go to section 2.
2. Otherwise run `trace.py scan` and read `spec/00-registry.md` (Files table: version, status, drift) and `spec/00-matrix.md` (coverage, errors).
3. Map files to steps: `00-market` + `01-prd` → 1 · `02-design-direction` + `02-components` → 2 · `03-wireframes/` → 3 · `04-screens/_assets.md` → 4 · `05-flows` → 5 · `06-logic/` → 6 · `07-roadmap` → 7.
4. The **current step** is the first step whose files are missing or not all `approved`. Within it:
   - files in `review` → the step is waiting for the user: present what is ready and ask for approval (or the requested changes);
   - files in `draft`, or missing → the step is unfinished: invoke its skill to continue;
   - scan errors in that layer → invoke its skill to fix them.
5. Also report:
   - **Stale** files (`built_from` older than the upstream version): ask whether to re-run the owning skill or mark them with `trace.py mark-stale`. Never mark stale without the user's agreement.
   - **Open CRs** in `spec/00-change-requests.md` **block progress**: a file an open CR affects cannot be approved and `gate` fails on it. Present every open CR first and ask the user to accept or reject it; an accepted CR sends work back to the affected layer's skill first, then downstream layers follow. Resume the chain only when no open CR touches the next step.

## 2. Start a new spec

1. In one short message: the 7 steps, the stops where the user decides, that every file is English, that step 2 needs a Figma file connected through the figma-agent-UI plugin — the product's own drawn screens, or a reference file whose style it inherits (the user is never asked to draw) — and that nothing advances without their approval.
2. Invoke the `mobile-prd` skill with whatever the user already said about the idea (it runs its own interview).

## 3. Resume or continue

1. Show the status table (section 4).
2. Name the current step and why (missing file, files in review, errors, stale).
3. Ask the user to approve pending files, or confirm to continue, then invoke the owning skill. When the user only says "continue", invoke the owning skill directly.

## 4. Status table

``markdown
| Step | Skill | Files | Status | Next action |
|---|---|---|---|---|
| 1 | mobile-prd | 00-market, 01-prd | approved | — |
| 2 | mobile-design-direction | 02-design-direction | review | waiting for your approval |
| 3 | mobile-wireframe | 03-wireframes/ | not started | blocked by step 2 |
``

Add one line each for: scan errors per layer, stale files, open CRs, the open rows of `spec/00-figma-todo.md`, the Figma connection (`figma_status`) when step 2, 3, 4 or 5 is next, and — once step 7 is approved — how many `<…>` values are still unfilled under `## Project facts` in the project guide (`CLAUDE.md` / `AGENTS.md`).

## Rules

- Never write or edit spec files; never set `status: approved` — only the user approves (conventions 10.4). The one file this skill writes is the project guide's `## Project facts` (below).
- Never skip a step or run a downstream skill while its gate fails; each skill refuses anyway.
- Never answer a step's questions on the user's behalf (foundations, inventory, names, paid boundary).
- When steps 3–4 are delegated to subagents, remind the owning skill's rule: every brief carries the Direction brief from `02-design-direction.md`, and every returned file is checked against it before it is accepted (conventions 14).
- After step 7 is approved, fill `## Project facts` in the project guide (`CLAUDE.md` and/or `AGENTS.md` at the project root): read what the project already states (the architect skill of each selected platform says where: build targets, application id, the `shared-storage` identifiers, the existing token, asset and localization files), ask the user for the rest in one message, and leave a value as `<…>` only when the user does not know it yet — never guess one. The guide is not a spec file; this is the one file this skill writes.
- Then suggest `/q-plan` for `PH-01` with the phase's ID list as context.
- When the features are built and the user asks about release, ads, languages, tracking, store text or store images, invoke the `mobile-release` skill (`ios` platform only); it is not a spec step and needs no gate.
