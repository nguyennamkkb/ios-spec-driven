---
name: mobile-onboarding
description: Research and design a professional 7–13 screen mobile (iOS or Android) onboarding — a stated philosophy and "aha" moment, a personalization map where every question changes something later, an interactive first-value step, permission priming done the `platform-guidelines` way, honest progress, a soft paywall after value when the app monetizes, and planned hero images — grounded in category leaders' flows and onboarding research, built on the screens already drawn in Figma, and checked against Apple's `platform-guidelines` and store listing Review Guidelines. Used by mobile-wireframe (onboarding plan and wireframe documents) and mobile-screens (drawing them in Figma), or on its own whenever the user wants to design, critique or rebuild an app's onboarding, first-run flow, welcome screens, quiz funnel or onboarding paywall.
---

# mobile-onboarding — Onboarding that earns every screen

Onboarding is the product's first argument. This skill turns the PRD and the approved design direction into a 7–13 screen first-run flow that ends on Home with the user's own data — never a slideshow of features.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md. Read `SKILL_DIR/references/philosophy.md`, `sequence-library.md`, `platform/ios-compliance.md` (the file of the selected platform), `personalization-map.md`, `onboarding-imagery.md` and `visual-patterns.md`.
2. In the `mobile-*` chain also read `{{IDE_CONFIG_DIR}}skills/mobile-trace/references/spec-conventions.md` sections 10.8–10.9, 12, 13 and 15, and confirm `01-prd` and `02-design-direction` are approved (`python3 {{IDE_CONFIG_DIR}}skills/mobile-trace/scripts/trace.py gate 01-prd 02-design-direction`).
3. Read: personas (moments of use), the core job, core loop and aha moment (`## 1. Overview`), Must features, the business model (`00-market` §3) and paid boundary, permission-related NFRs, `01-prd` `## 8. Value vocabulary`, and the `### Direction brief`.
4. Invoke the `mobile-ui-master` skill (`mode=ui`, target `onboarding`; target `splash` for a splash, `showcase` for capability pages) for value-onboarding craft and platform rules. Keep its reasoning; layout and values stay with `mobile-wireframe` and the design direction.

## Process

### 0. What exists and what leaders do

1. Look at the first-run screens already drawn in Figma (figma-agent `find_nodes`, `screenshot`; tool handbook: the `figma-agent-tools` skill) and the components in `02-components.md`. A drawn welcome or question screen is the starting point of its step.
2. Study 2–3 leaders of the category (store listing screenshots, published teardowns) with your web search tool; record each finding with its URL and the date you read it. Never copy a competitor's sequence wholesale.

### 1. Philosophy

Write, in `_inventory.md` `## Splash and onboarding`:
- **Promise** — one outcome the app can keep, in the user's words.
- **Believe / feel / do** — what the user must believe, feel and have done before Home (`philosophy.md` §1).
- **Aha moment** — the PRD's aha moment (`01-prd.md` §1, the first pass through the core loop): the single action that delivers first value, and the screen where it happens. The PRD decides what the first value is; this step decides the action and screen that reach it. When the category leaders show a stronger first value, raise a CR on `01-prd` (conventions 10.2) instead of changing it here.
- **Will not** — the shortcuts this flow refuses (from `platform/ios-compliance.md` §3 and the direction's anti-goals).
- **Category leaders** — each finding with its URL and the date you read it.

### 2. Sequence (7–13 screens)

1. Start from the minimum set in `sequence-library.md` §2; add archetypes only when the map (step 3) shows what each changes.
2. Apply the ordering rules (§3): value before asks, asks growing in cost, a permission next to its use, the soft paywall last but one, one decision per screen.
3. If fewer than 7 screens pass `philosophy.md` §5, do not pad — ask the user which belief or proof is missing. More than 13 → merge questions that change the same output.
4. Splash (optional) takes the first inventory `Order` row only with a real job; onboarding screens follow consecutively; the next row is `Kind: home` (conventions 12).

### 3. Personalization map

Fill the table in `personalization-map.md` for every input: options (PRD §8 words for scales), default when skipped, the concrete screen and element it changes, and how it is stored. A question without a row is removed.

### 4. Wireframe documents (`mobile-wireframe` Phase B)

For each onboarding `SCR` (`Kind: onboarding`), on top of the normal screen template:
- **Goal** names the archetype and the principle it uses; **First Glance** and **value contract** as intent.
- **Functional blocks** cover the input, the progress (the skeleton's one form, N real), Skip with its default, and the CTA; nothing in the copy says twice what another block already shows (`visual-patterns.md` §4b).
- **Image need** — role and reason from `onboarding-imagery.md` §1, the layout pattern (`visual-patterns.md` §2–§3) and the screen's visual metaphor in five words, or "none". Plan the series rhythm (§4) and fix the series skeleton (§4b) across all onboarding screens before writing the first file.
- Its personalization-map row, the copy draft (marked UI copy), and edge cases (skip, back, interrupted, returning user).
- A9 priming screens follow `platform/ios-compliance.md` §1 exactly; A12 follows the paywall checklist (§4).

### 5. Screens in Figma (`mobile-screens`)

- Regions: content, image (when the archetype has one), progress, Skip, primary action; the text zone and image subject zone never overlap (`onboarding-imagery.md` §2).
- Image slots follow the screen's layout pattern (`visual-patterns.md` §2): they cite their `AST-NN`, give role, placement, aspect and coverage, and list the native layers (text, chips, bubbles, cards) laid over the picture; spec lines and prompts go to `04-screens/_assets.md` via the `asset-generator` skill Part A in Series mode, which applies its taste gate.
- States: default, skipped (default applied), permission declined (the flow continues), paywall closed (Home with the free tier), interrupted (resume at the same step).

### 6. Compliance pass and handover

- Run `platform/ios-compliance.md` §2–§4 line by line and record the result in each file's Self-check.
- **Series review**: after the last onboarding screen is written (and again after it is drawn), lay all of them side by side — the copy decks in step 3, `screenshot` of every frame in step 4 — and check each against the skeleton and "say it once" (`visual-patterns.md` §4b). A screen that drifts is fixed before the step is presented.
- The last onboarding screen hands over to `Kind: home`, whose first state shows the user's own data or the seeded plan.

## Self-check

- Promise, believe/feel/do, aha moment and "will not" are written and cite the category leaders.
- 7–13 onboarding screens; each passes `philosophy.md` §5 and has a map row or a stated non-question job.
- First value precedes every permission and the paywall; the paywall (when the PRD monetizes) is soft, complete and after value.
- Progress is real, every question can be skipped with a stated default, the flow never shows again once finished or skipped.
- Pre-alert screens have one "Continue" and no cancel; no permission at launch unless required.
- Scales use PRD §8 words; no invented statistics; no fake urgency.
- Every screen follows the series skeleton (region order, title above description, one alignment, one progress form) or states why not; no screen says the same thing twice; the series review was run on the copy and on the drawn frames.
- Every image need is decided with a layout pattern and a metaphor; consecutive image screens differ in composition; image slots cite assets; no text inside images.

## Common traps

- **Feature tour in disguise** — screens that explain instead of asking, proving or letting the user act.
- **Questions that change nothing** — the user notices; remove them.
- **Paywall before value** — the user has not done the core action yet.
- **Permissions upfront** — three system alerts in a row on first launch.
- **Padding to reach 7** — a filler screen is worse than a missing one; find the missing belief instead.
- **Copying Noom's tricks** — long can be fine, countdowns and invented numbers are not.
- **A different screen every time** — the description above the title on one screen, centred text on the next, a step label beside the progress bar; the user re-reads the layout instead of the message.
- **Clip-art onboarding** — a lone icon or shape centred on white, the same pose on every screen, art shrunk inside its slot; use `visual-patterns.md` §1 and the prompt skill's taste gate.
