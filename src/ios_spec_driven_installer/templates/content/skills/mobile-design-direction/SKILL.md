---
name: mobile-design-direction
description: Step 2/7 of the mobile spec set (iOS or Android) — the project-wide design direction (spec/02-design-direction.md) and component catalogue (spec/02-components.md), read from the product's Figma file — or, when nothing of the product is drawn yet, from a read-only reference file whose style the product inherits — through the figma-agent MCP. It reads the few screens the product or the reference holds, clusters their raw values into draft foundations (colour, type, spacing, layout) written into the product's file as variables and styles, distils the design philosophy as principles DD with Figma evidence and interaction rules, and proves the draft by drawing three key screens in Figma with it (generated assets where a picture carries meaning), fixing what breaks in the draft. Only then does the user confirm the sample, foundations and components together; the system is locked in Figma (bound screens, component sets) and recorded as tokens TOK with variable ids, components CMP and measurable accessibility rules. The user is never asked to pre-draw screens: the proof screens are the gate. Stops only when no Figma file — product or reference — is connected. Use whenever the user wants to settle the style, design language, colours, typography or motion of an iOS app, mentions "design direction", "design system from Figma" or "design director", or calls /mobile-design-direction.
---

# mobile-design-direction — Design direction from Figma

Position in the chain: **step 2/7** · Reads `spec/00-market.md` (when researched), `spec/01-prd.md` and the Figma file · Writes `spec/02-design-direction.md`, `spec/02-components.md`, `spec/00-figma-todo.md` and the Figma file's foundations and components · Next step: `mobile-wireframe`.

The direction starts from what exists, in one of two forms: **the product's own drawn screens**, or — when nothing of this product is drawn yet — **a read-only reference file**, another product whose style this one inherits. Either way the output is the same: foundations and components that live in the product's Figma file, and principles that let every later screen be decided the same way. Appearance goes Figma → spec, never the other way (conventions 13.2); a reference lends appearance only, never content, screens or flow (13.2 rule 5). The direction **never specifies a product screen** — wireframes in step 4 call `DD`, `TOK` and `CMP` by name, so everything here needs an ID and a meaningful name — and it **never asks the user to draw**: the three proof screens (step 7) are where the borrowed or clustered values are judged and where the user decides.

Work like a senior product designer: read before judging, numbers instead of adjectives, rules that arbitrate.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; it wins on conflict — section 13 governs Figma), `SKILL_DIR/references/figma-read.md`, `SKILL_DIR/references/direction-method.md`, `SKILL_DIR/references/style-vocabulary.md`, `SKILL_DIR/references/token-guide.md`, `SKILL_DIR/references/color-guide.md` and `SKILL_DIR/references/proof-screens.md`.
3. Gate: `python3 SKILL_DIR/scripts/trace.py gate 00-market 01-prd`. The gate passes `00-market` automatically when the PRD says `market: skipped`. Anything not `approved` → stop, name the blocking file, write nothing.
4. Read selectively:
   - `01-prd.md`: `targets:` and `market:` frontmatter, `## 1. Overview`, `## 2. Target platforms`, `## 3. Personas`, `## 5. Non-functional requirements`, `## 8. Value vocabulary`, and whether a paid plan is sold.
   - `00-market.md` (only when `market: researched`): `## 1. Competitors` — especially "Weaknesses (from reviews)" — and the `MKT` titles.
5. **Figma skills — required before the first figma-agent call.** Invoke each one not loaded yet in this session:
   - `figma-ui-flow` — **how** to build in Figma; this skill decides **what**. Follow it, do not restate it: page order and naming (`references/file-standards.md` §1–2), frame sizes and templates (§4, `assets/frames/`), the three-tier variables, modes, text styles and component construction (`references/design-system.md`), the build loop and Definition of Done (`references/build-loop.md`), the QA checklist (`references/handoff-qa.md`). Where it and this skill differ, conventions 13 wins (spec IDs, `CMP-NN` names, the flow board, the largest-text clone).
   - `figma-agent-tools` — the parameters and pitfalls of every figma-agent tool; read its entry before each tool's first use.
   - `asset-generator` — Part A image prompts for the style anchor and the proof screens, Part B cut-out art and background removal.

   These three ship with the figma-agent-UI project, not with this toolkit. One of them missing → **stop**, name it, and ask the user to install it from figma-agent-UI; never draw from memory of it.
6. If `spec/02-design-direction.md` already exists, this is an **edit**: keep every ID, edit in place, bump `version`, add a `## Changelog` row. New IDs come from `python3 SKILL_DIR/scripts/trace.py next-id DD` (or `TOK`, `CMP`).

## Process

The system is proved before it is locked: read the source screens (the product's own, or a reference's) into a **draft** (variables and styles only), distil the direction, draw three proof screens with the draft, and only then ask the user to confirm the sample, the foundations and the components together. Values are judged on real screens, not in tables.

### 0. Figma precondition — stop without a file

`figma_status`, then `get_document_info` (`figma-read.md` section 1). Step 2 accepts either source, and only needs one:

- **the product's file** with at least a few drawn screens, or
- **a reference file** (another product) worth inheriting the style from, when the product's file is empty or yet to be created.

No file connected, or neither kind of screen to read → **stop**: say which of the two is missing and re-run. Write nothing, draft nothing. With a reference only, the user creates an empty product file (or one free page) — that is the whole request: never ask them to draw a screen.

Record both keys for the frontmatter: `figma:` for the product's file and, when used, `reference: <file key> · <file name> · <node ids>`. The key comes from `figma_status`; when it gives none (a local or unsaved file), ask the user for the file link (`figma.com/design/<key>/<name>`) or to save the file to the cloud — never write a placeholder (conventions 13.4).

### 1. Read and cluster

Follow `figma-read.md` sections 2–3: screenshot every drawn screen — the product's, or the reference's when that is the source — read the raw values with their node ids, read the existing variables, styles and components, cluster colours, type, spacing and radii, list repeated blocks as component candidates, and propose a value for each gap the screens do not show (second appearance, error and status colours, PRD §8 scale colours, pressed / disabled / focus). **A reference is read for appearance only**: colour, type, spacing, radius, component shapes and imagery treatment — its copy, content, screens and flow are skipped, and its nodes are never renamed, bound or edited. Colours: check the read palette against `color-guide.md` sections 1 and 6 and build every missing colour from the drawn ones (sections 2–4); note each finding for step 8. No stop here: the user judges these values on the proof screens (step 7).

### 2. Draft the foundations in Figma

Follow `figma-read.md` section 4: the standard pages, primitive and semantic variables (`figma-ui-flow` `design-system.md` §1) with one mode per appearance in `appearances:`, text and effect styles. Settle `appearances:` first: `dark, light` by default, one value when the user ships a single theme — each extra appearance doubles colour and review work (`figma-ui-flow` *Theme scope*); the frontmatter records it — the clustered values plus the proposed gap values. Everything is written into the **product's** file, never into the reference. The draft never touches what the user drew or the reference holds: no binding of the drawn screens, no component set, no foundations sheet before step 8. Keep every returned id.

### 3. Brand spirit and positioning

- From the `PER` moments of use and the `NFR`s, derive 3–5 emotional qualities, each paired with **what it is not** ("calm — not dull"), and check each against the drawn screens.
- Describe the visual language of 3–4 competitors and the gap the drawn screens take. `market: researched` → competitors from `00-market.md`, citing `MKT`. `market: skipped` → ask the user which apps they compare against and mark each line `Assumption:` (conventions 5.2). Never invent competitors.
- Run the colour positioning check (`color-guide.md` section 5): competitor primary hues, the Safe / Distinct label with its numbers.

### 4. Distil the direction → `DD`

Follow `direction-method.md` sections 2–5: observations → patterns seen on ≥ 2 screens → the user gives the reason and the anti-goal → principles. Write the direction line, the Identity Statement with its three signatures (each pointing at node ids), the personality levers and the anti-goals. Patterns the user disowns go under `### Rejected patterns` and into `00-figma-todo.md` as fixes.

5–8 principles. Each `DD` has:
- `Trace:` to the `PER` or `NFR` it serves, and `Evidence:` with ≥ 2 Figma node ids where it can be seen.
- One principle sentence that can **arbitrate** ("When adding information competes with removing a step, removing the step wins").
- **Do** and **Don't**, at least one concrete example each. Anti-goals become Don'ts; signature motifs (`style-vocabulary.md` section 3) become Dos.
- At least one `DD` covers surfaces and depth (`style-vocabulary.md` section 4), and none may contradict the anti-slop list (section 5) without evidence.

Stress-test the result with the `mobile-ui-master` skill (`mode=review target=concept`, `direction-method.md` section 7) before drawing the proof.

### 5. Interaction rules

Write `### Interaction rules` under `## 2. Visual positioning` (`direction-method.md` section 6): tappable text, hit targets, navigation chrome, dismissal, and — when the PRD sells a paid plan — how a locked feature looks and behaves. Each rule cites a node id where it already shows, or adds a row to `00-figma-todo.md`.

### 6. Imagery

Name the imagery already in the file (node ids) and decide the treatment for images not drawn yet — **one style** from the `asset-generator` skill's `references/style-library.md` §2 (its tone table is in `mobile-onboarding` `references/visual-patterns.md` §5), the recurring character or mascot with its sheet (or none), and the app's visual metaphors. Propose an **Imagery palette** of 2–5 hex values from the draft colours — `Ground` is the screen background the images sit on — and **ask the user to confirm it**; the proof assets and the generated image prompts (`04-screens/_assets.md`) may use only these.

### 7. Proof screens — three key screens drawn with the draft

Follow `proof-screens.md`. Until the direction carries real screens, it is only words and variables. So before anything is locked, draw three key screens with nothing but the draft and real PRD content, and fix what breaks in the draft while that is still cheap.

1. **Choose** one daily anchor, one core action and one emotional peak from the MVP `Must` features and the `PER` moments of use. Together they must show every `DD` and the three signatures. When the source was a reference file nothing of the product is drawn yet, so all three are new and they are the only proof the borrowed system works here. They get names, never `SCR` IDs. Present the trio and **stop** for the user to confirm or swap.
2. **Assets**, only where a picture carries meaning. Scenes: the `asset-generator` skill Part A in Series mode (Imagery palette, `Ground` hex, coverage) → `gemini-image-mcp` `image_generate`. Cut-out subjects: the `asset-generator` skill Part B (chroma key → `remove_bg.py`). The first image is the style anchor: the user confirms it before the rest are generated.
3. **Draw** with the `figma-agent-tools` and `figma-ui-flow` skills (build loop: layout → fill → lock) on `06 · Explore (WIP)`, in the section `Direction proof`, with frames named `Proof · <Name> · <State>[ · <Dark|Light>]` (conventions 13.3). Use the draft variables and styles only, copy from the PRD; the second appearance, when there is one, is a variable-mode switch on a copy. Repeated blocks are plain frames for now; step 9 turns them into component sets.
4. **Review** each screen: `audit_design`, `stress_test`, largest text on a temporary clone that is deleted afterwards (conventions 3.2), the `mobile-ui-master` skill `mode=review target=highfi` with the DDs, signatures, anti-goals and interaction rules, and the direction scorecard (First Glance, every mapped DD and signature visible, anti-goals counted, logo-hidden test against the competitors, brand spirit, both appearances, the profile's `min-touch-target`, imagery). Fix findings **in the draft** (variable, style, block, DD). Ask before changing the Imagery palette or the style anchor. At most three rounds.
5. **Record** `### Direction proof` under `## 2. Visual positioning`: one row per screen with its name, role, the `F`/`PER` it serves, the `DD`s it proves, the node id of each declared appearance, the review result, and what the proof changed.

### 8. Confirm the sample and the foundations — internal gate

Present in one message (`figma-read.md` section 5): the three proof screens side by side in every declared appearance with their scorecard and what the proof changed; then the four foundation tables with use counts and merges, the gap values with the proof nodes where they show, the colour findings with their proposed fix and the Safe / Distinct label (`color-guide.md`), and the component candidates with the node ids of their copies on the proof screens (and on the drawn screens when the product has them). **Stop and wait** for the user to confirm, change or drop each item. Never decide a visual value on the user's behalf.

### 9. Lock the system in Figma

Follow `figma-read.md` section 6: apply the user's changes to the draft variables and styles, bind the product's drawn screens (when it has any) and the proof screens, create the component sets `CMP-NN <Name>` and replace the copies with instances, standard names, the foundations sheet, then `audit_design` until no raw value is left. Keep every returned id.

### 10. Tokens → `TOK`

Record the strategy (Adopt / Derive). The foundations tables hold the values locked in Figma (`token-guide.md` §Foundations); every Color palette row names its variable in the `Figma` column. Then define the tokens following `token-guide.md`: semantic colour, typography, spacing, shape, border, material, elevation, imagery, motion, haptics, icons. Each `TOK` has a `Trace:` to a `DD`, a semantic name that mirrors its Figma variable path, a role, a "Not for" line when misuse is likely, its contrast target for colour roles, its value, and — for colour — `Figma: <variable name> · VariableID:<id>`. Motion, timing and haptics have no Figma source; their values are set here (conventions 13.2 rule 4). Add the state token matrix (rest / pressed / focus / disabled / loading × light / dark). Define `imagery.*` roles for onboarding and in-app use from the treatment, character and palette confirmed in step 6.

### 11. Motion, feedback and accessibility — with numbers

- Motion: when things move and when they stay still, one `motion.*` kind per purpose (feedback, transition, celebration), the `reduced-motion` variant of each, haptics per kind of action.
- Contrast: text ≥ 4.5:1, large text ≥ 3:1, non-text (icons, borders, focus indicators, chart marks) ≥ 3:1 (WCAG 1.4.3 / 1.4.11), in light, dark and `increased-contrast`.
- Touch targets ≥ `min-touch-target` square (the selected profiles' value). `text-scaling` through the accessibility sizes, stating what reflows at the largest sizes.
- `reduced-transparency` fallback for every material; meaning never carried by colour alone; `screen-reader` labelling principle.

### 12. Platform targets (only when `targets:` has more than `phone`)

For each optional target, one subsection in `## 7. Platform targets`:
- **Which DDs apply and which are overridden** for that target and why.
- **Target-specific `TOK`s**, each tracing a `DD`: `wearable` — glance typography on small faces, complication-safe colours, wrist haptics, always-on dimmed state; `widget` — full-colour, accented and tinted rendering, legibility on any wallpaper and in StandBy, no reliance on colour alone; `extension:<kind>` — inherits the host's chrome; tokens limit themselves to the content area.
- Do not repeat phone tokens that apply unchanged — reference them by ID.

When `targets:` is just `phone`, keep the heading and write `phone only.` under it.

### 13. Components → `02-components.md`

Copy `SKILL_DIR/assets/02-components.template.md` to `spec/02-components.md`. One `### CMP-NN · <Name>` per component set created in step 9: `Trace:` to the `DD` or `TOK`s it embodies, `Figma:` the node id of the set, its variant properties and values, the tokens it binds, its accessibility (label, traits, minimum target), and where it is used (node ids of instances on the drawn and the proof screens). Screens later cite these IDs instead of describing the block again.

### 14. Direction brief

Last, write `### Direction brief` under `## 2. Visual positioning` (≤ 20 lines): the direction in one line, the three signatures, every `DD` on its own line as `DD-NN — <its arbitration sentence>` (mobile-trace fails a brief that misses a DD), the anti-goals, the interaction rules in one line each, the signature motifs, and the `TOK` and `CMP` names by group. It is written after the proof and the lock, so it already carries what they changed. `mobile-wireframe` and `mobile-screens` re-read it before every document and every Figma screen, and it goes verbatim into every subagent brief (conventions 14).

### 15. What Figma still has to draw

Write `spec/00-figma-todo.md` (conventions 13.5): one row per gap found here — missing appearance, missing component state, a pattern the user disowned, an interaction rule with no example yet.

## Output

- `spec/02-design-direction.md` from `SKILL_DIR/assets/02-design-direction.template.md`. Keep the template's `##` headings exactly — the script checks them. Frontmatter: `figma: <file key> · <file name>`, plus `reference: <file key> · <file name> · <node ids>` when the direction was read from a reference file; `built_from` lists `01-prd@<version>`, plus `00-market@<version>` when researched.
- `spec/02-components.md` from `SKILL_DIR/assets/02-components.template.md`; `built_from` lists `02-design-direction@<version>`.
- `spec/00-figma-todo.md` from `SKILL_DIR/assets/00-figma-todo.template.md` (no frontmatter); keep existing rows.
- In Figma: the standard pages (`figma-ui-flow` `references/file-standards.md` §1.2), variables, styles, component sets and names, and the `Direction proof` section with the three proof screens in every declared appearance.

## Self-check (already in the templates — turn ⬜ into ✅/❌)

- The Figma file was connected and read; `figma:` is in the frontmatter, and `reference:` with its node ids when a reference file was the source.
- A reference file was read for appearance only: no content, copy, screen or flow of it appears in the direction, none of its nodes was renamed, bound or edited, and every borrowed value is visible on a proof screen or was dropped.
- The draft held only variables and styles; the user confirmed the proof screens, foundations, merges, gap values and components (step 8) before any drawn screen was bound or any component set created.
- Figma holds the variables (one mode per declared appearance), styles and component sets; `audit_design` reports no raw value on the drawn screens.
- Every Color palette row and colour `TOK` names its Figma variable and id; every `CMP` names its set's node id.
- Every `DD` has `Trace:`, `Evidence:` with ≥ 2 node ids, an arbitration sentence, Do and Don't; one covers surfaces and depth.
- The Identity Statement has three signatures with node ids; interaction rules cover tappable text, hit targets, navigation chrome, dismissal and (paid plan) the lock.
- The Direction brief is complete: direction, signatures, every DD with its arbitration sentence, anti-goals, interaction rules, motifs, TOK and CMP names.
- Positioning cites `MKT` / competitor weaknesses, or is marked `Assumption:` when market is skipped.
- Every `TOK` has a `Trace:` to a `DD` and a semantic name; strategy recorded; state token matrix present.
- Imagery roles defined; style, character, metaphors and the Imagery palette are confirmed by the user.
- Colours pass `color-guide.md`: one primary, no status colour doubling it, every gap built from a ramp of the drawn colours, dark appearance per section 3, domain set per section 4; every finding was shown to the user, none applied silently.
- Accessibility states numbers: 4.5:1 / 3:1 contrast in light and dark, the `min-touch-target`, `text-scaling` range, `reduced-motion` and `reduced-transparency`.
- Three proof screens (daily anchor, core action, emotional peak), confirmed by the user, are drawn in Figma from the draft variables and styles only, in every declared appearance, and bound to the locked system. Every `DD` shows on one of them. `audit_design`, `stress_test`, the `mobile-ui-master` highfi review and the scorecard are clean. Every system change they caused is recorded.
- No screen layout is described (the Direction proof table lists only names, IDs, node ids and results); no vague words without evidence (conventions 10.7).
- Every open gap is a row in `00-figma-todo.md`.
- Optional targets only: each has a subsection with DD overrides and target `TOK`s covering small-size legibility and tinted/accented rendering.

## End of step (gate)

1. Set `status: review` on both spec files (never `approved` yourself). Run `python3 SKILL_DIR/scripts/trace.py scan --layer 02` and fix every error in these files, including `[figma]`, `[foundation]` and `[proof]`.
2. Present: the Figma file and what was written into it, the three proof screens side by side in every declared appearance with their scorecard and what they changed in the system, the direction and Identity Statement, the DD list (one line each), TOK count per group, the CMP list, interaction rules, per-target overrides, the open rows of `00-figma-todo.md`, open questions.
3. Stop and wait for approval. Only when the user agrees set `status: approved`. Next step: `mobile-wireframe`.
4. Never change product scope here (features, intents, data, permissions) — that is the PRD's. Missing information in the PRD (no accessibility NFR, a paid plan with no entitlement list, a feature a drawn screen suggests)? Do not add it yourself — record a `CR` in `spec/00-change-requests.md` (conventions 10.2).

## Common traps

- **Inventing a value** → every colour, size and gap is read from Figma or proposed as a draft, judged on the proof screens and confirmed before the spec records it.
- **Locking before the proof** → until step 8 the Figma file holds only draft variables and styles: no binding of the user's screens, no component set, no foundations sheet. Bulk tools run with `dryRun: true` first.
- **One screen is a pattern** → a principle needs evidence on ≥ 2 screens; one occurrence is a question for the user.
- **Empty adjectives** ("minimal, refined, modern") → every quality needs an opposite, every direction an anti-goal with a number.
- **Merging too eagerly** → two greys with different jobs are two roles; show the merge list and let the user decide.
- **A default theme in disguise** — system blue, grey cards and 16 px everywhere because nobody chose; name what the screens actually do.
- **Ignoring platform conventions**: Back, `primary-nav`, `modal` layers and system gestures behave as users expect on the selected platform; a DD may break a convention only for a traceable reason.
- **Card soup** → every surface needs a reason (style vocabulary section 4); tonal grouping and spacing come before containers.
- **Porting phone tokens to the watch or a widget unchanged** → give each optional target its own legibility tokens.
- **Fixing the proof frame instead of the system** → a fix made only in one frame is lost on the next twenty screens; change the variable, style or DD, or the block that becomes a component in step 9.
- **Proof with fake content** → lorem ipsum, invented features or round numbers hide what breaks; use real PRD content and the longest value. A feature the screen seems to need is a `CR`.
- **A reference copied as a template** → its screens, copy, flow and layout are not yours; read colour, type, spacing, radius, component shape and imagery treatment only, then prove the borrowed values on this product's proof screens.
- **Asking the user to draw first** → the proof screens exist so nobody has to: with an empty product file and a reference, step 2 draws them itself and the user only confirms.
- **Generating what should be native** → rings, charts, icons and dots are drawn in Figma; only a picture with a one-line meaning is generated.
