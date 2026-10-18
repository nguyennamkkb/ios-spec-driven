---
name: ios-design-direction
description: Step 2/7 of the iOS SwiftUI spec set — the project-wide UI style direction (spec/02-design-direction.md), researched first with pinterest-scout (mandatory), then built like a senior product designer would - brand spirit, visual positioning and an Identity Statement, at least three structurally different directions for the user to choose from, design principles DD and design tokens TOK with IDs, measurable accessibility rules, and per-target rules for watchOS, widgets and app extensions. Use whenever the user wants to settle the style, mood, design language, colors, typography or motion of an iOS app, mentions "design direction", "moodboard" or "design director", or calls /ios-design-direction — even when they only ask "what should the app look like?".
---

# ios-design-direction — Design direction

Position in the chain: **step 2/7** · Reads `spec/00-market.md` (when researched) and `spec/01-prd.md` · Writes `spec/02-design-direction.md` and `spec/references/visual-research/` · Next step: `ios-screens`.

This file is the compass for every agent that draws UI later. It must be **specific enough to decide** (when two approaches compete, which principle wins) but it **never draws for them** — it describes no screen at all. Wireframes in step 4 only call `DD` and `TOK` by name, so everything here needs an ID and a meaningful name.

Work like a senior product designer: research before taste, real alternatives before a choice, rules that arbitrate, numbers instead of adjectives.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; it wins on conflict — section 13 governs visual research), `SKILL_DIR/references/visual-research.md`, `SKILL_DIR/references/direction-method.md`, `SKILL_DIR/references/style-vocabulary.md` and `SKILL_DIR/references/token-guide.md`.
3. Gate: `python3 SKILL_DIR/scripts/trace.py gate 00-market 01-prd`. The gate passes `00-market` automatically when the PRD says `market: skipped`. Anything not `approved` → stop, name the blocking file, write nothing.
4. Read selectively:
   - `01-prd.md`: `targets:` and `market:` frontmatter, `## 1. Overview`, `## 2. Target platforms`, `## 3. Personas`, `## 5. Non-functional requirements`.
   - `00-market.md` (only when `market: researched`): `## 1. Competitors` — especially "Weaknesses (from reviews)" — and the `MKT` titles.
5. Platform knowledge — always invoke the `apple-design-iphone` skill and the `mobile-ux-fundamentals` skill. Depending on `targets:`: `watch` → also invoke `apple-design-watch`; `widget` → also invoke `apple-design-widget`; `extension:<type>` → the iPhone HIG plus the host app's conventions.
6. If `spec/02-design-direction.md` already exists, this is an **edit**: keep every ID, edit in place, bump `version`, add a `## Changelog` row. New IDs come from `python3 SKILL_DIR/scripts/trace.py next-id DD` (or `TOK`).

## Process

### 0. Visual research — mandatory, first

1. Pre-flight: `~/.kimi-webbridge/bin/kimi-webbridge status`. Not running → **stop**: tell the user to start the Kimi WebBridge daemon and re-run. Write nothing, draft nothing — no direction is ever made without research.
2. Write `spec/references/visual-research/SEARCH-BRIEF.md` from the approved PRD and market file (`visual-research.md` section 2).
3. Invoke the `pinterest-scout` skill once per anticipated direction cluster, with batch home `spec/references/visual-research/b<N>-direction-<slug>/` (≥ 2 synonym queries each). Let it run its whole loop: pool → download → shortlist the user confirms → style cards → `## GROUPING` with a `Verdict:` → finalize.
4. Read the style cards and the GROUPING verdicts. Each later direction is built on one group and cites it: `informed-by: references/visual-research/<batch>/ANALYSIS.md#Gx`.

Respect the fences (conventions 13): pixels inform this step only, never a source of behavior, never an asset, never evidence, principles not pixels.

### 1. Brand spirit

From the `PER` moments of use and the `NFR`s, derive 3–5 emotional qualities, each paired with **what it is not** ("calm — not dull"). The opposite tells the drawing agent where to stop.

### 2. Visual positioning and identity

- Describe the visual language of 3–4 competitors and the gap you take. `market: researched` → competitors from `00-market.md`, citing `MKT`; their review weaknesses are the strongest signal. `market: skipped` → ask the user which apps they compare against and mark each line `Assumption:` (conventions 5.2). Never invent competitors.
- List the research batches used (`### Visual research`) with their GROUPING verdicts.
- After the user chooses a direction (step 3), write the **Identity Statement** (`direction-method.md` section 5): the logo-hidden test plus three signatures — visual, interaction, structural — each feasible in SwiftUI and within HIG basics.

### 3. Directions — internal gate

1. Draft **at least 3 directions** that differ structurally (`direction-method.md` sections 2–4): mental model, gesture vocabulary with 1–2 signature gestures, information pacing, motion personality, navigation bet. Color, radius or glass alone is not a difference.
2. Run the anti-default checklist on each; give each a structural bet and ≥ 1 quantified anti-goal; cite its GROUPING group and its `MKT` / `Assumption:` anchor; say how it carries to each optional target.
3. Stress-test: invoke the `mobile-ui-master` skill with `mode=review target=concept` and answer the questions in `direction-method.md` section 7. Repair or drop failing directions.
4. Present the complete direction cards, without scores. **Stop and wait for the user to choose** (or blend). This is the most expensive decision to get wrong — never choose on their behalf.
5. Same turn as the choice: record `**Chosen direction:**` with the user's reason, move losers to the Directions archive (name · why rejected · why the winner wins), delete their full cards.

### 4. Design principles → `DD`

5–8 principles for the chosen direction. Each `DD` has:
- `Trace:` to the `PER` or `NFR` it serves; `informed-by:` when it comes from research.
- One principle sentence that can **arbitrate** ("When adding information competes with removing a step, removing the step wins").
- **Do** and **Don't**, at least one concrete example each. The direction's anti-goals become Don'ts; its signature motifs (`style-vocabulary.md` section 3) become Dos.
- At least one `DD` covers surfaces and depth (`style-vocabulary.md` section 4: which surface levels the app uses and when), and none may contradict the anti-slop list (section 5) without evidence.

### 5. Design tokens → `TOK`

Record the strategy (Adopt / Derive), then lay the **foundations** — the concrete values everything later is built from (`token-guide.md` §Foundations). This file is the only place concrete values live (conventions 9), so it must hold them all; nothing downstream may invent a colour, size or gap.

1. **Color palette** — every `color.*` role with its **light and dark hex**, the ground it sits on (`Against`) and its contrast minimum (4.5 text, 3 large text and non-text). Derive the hues from the chosen direction and the research (the direction card's colour roles, the kept references), not from a default theme: neutrals (grounds, text, borders), the accent and its on-colour, status colours, and one colour per PRD §8 scale value that is shown in colour. `ios-trace` computes every contrast; fix the hex, never the minimum.
2. **Type scale** — each `type.*` role mapped to a Dynamic Type text style, a weight and a design (default, rounded, serif, monospaced, or a custom font with its Dynamic Type mapping).
3. **Spacing scale** — an even 4-pt scale (`space.xxs` … `space.xxl`) with what each step is for.
4. **Layout metrics** — screen margin, section gap, card padding, control height, touch target (≥ 44 pt), list row height, corner radii per shape family, icon sizes — each with its value and token.

Present the four tables to the user next to the direction card (a rendered swatch sheet helps) and adjust before approval; the user's approval of this file confirms them. Then define the tokens following `token-guide.md`: semantic color, typography, spacing, shape, border, material, elevation, imagery (roles + allowed crops), motion, haptics, icons. Each `TOK` has a `Trace:` to a `DD`, a semantic name (`color.surface.calm`, not `blue-500`), a role, a "Not for" line when misuse is likely, its contrast target for color roles, and its value — the foundation row it uses, or the concrete value (motion: response and damping or duration; elevation: offset, blur, opacity; haptic: the system feedback type; icon: the SF Symbol). Add the state token matrix (rest / pressed / focus / disabled / loading × light / dark).

**Imagery.** Decide the imagery treatment — **one style** from the `generating-oneshot-image-prompts` skill's `references/style-library.md` §2 for the whole app (its tone table is in `ios-onboarding` `references/visual-patterns.md` §5) — the recurring character or mascot with its sheet (or none), and the app's visual metaphors (what the core action, progress and calm look like as pictures), from the research and the DDs; name 2–3 kept research images as the imagery references; define `imagery.*` roles for onboarding and in-app use (hero, illustration, empty-state, success, background). Then propose an **Imagery palette** of 2–5 hex values drawn from the colour tokens — `Ground` is the screen background the images sit on — and **ask the user to confirm it** — it is the one place concrete hex values live, and every generated image prompt (`04-wireframes/_assets.md`) may use only these.

### 6. Motion, feedback and accessibility — with numbers

- Motion: when things move and when they stay still, one `motion.*` kind per purpose (feedback, transition, celebration), the Reduce Motion variant of each, haptics per kind of action.
- Contrast: text ≥ 4.5:1, large text ≥ 3:1, non-text (icons, borders, focus indicators, chart marks) ≥ 3:1 (WCAG 1.4.3 / 1.4.11), re-checked in dark mode and with Increase Contrast.
- Touch targets ≥ 44 × 44 pt. Dynamic Type through the accessibility sizes, stating what reflows at the largest sizes.
- Reduce Transparency fallback for every material; meaning never carried by color alone; VoiceOver labelling principle.

### 7. Platform targets (only when `targets:` has more than `iphone`)

For each optional target, one subsection in `## 7. Platform targets`:
- **Which DDs apply and which are overridden** for that target and why (for example "show the trend, not the number" is overridden on a watch complication, where only one number fits).
- **Target-specific `TOK`s**, each tracing a `DD`: `watch` — glance typography on small faces, complication-safe colors, wrist haptics, always-on dimmed state; `widget` — full-color, accented and tinted rendering, legibility on any wallpaper and in StandBy, no reliance on color alone; `extension:<type>` — inherits the host's chrome; tokens limit themselves to the content area.
- Do not repeat iPhone tokens that apply unchanged — reference them by ID.

When `targets:` is just `iphone`, keep the heading and write `iPhone only.` under it.

### 8. Direction brief

Last, write `### Direction brief` under `## 2. Visual positioning` (≤ 20 lines): the chosen direction in one line, the three signatures, every `DD` on its own line as `DD-NN — <its arbitration sentence>` (ios-trace fails a brief that misses a DD; a name without the sentence is not enough), the anti-goals, the signature motifs and the `TOK` names by group. `ios-screens` and `ios-wireframe` re-read it before every file, and it goes verbatim into every subagent brief (conventions 14). Anything not in the brief is not binding downstream — keep it complete.

## Output

Copy `SKILL_DIR/assets/02-design-direction.template.md` to `spec/02-design-direction.md` and fill it. Keep the template's `##` headings exactly — the script checks them. Frontmatter `built_from` lists `01-prd@<version>`, plus `00-market@<version>` when researched. Research stays under `spec/references/visual-research/`.

## Self-check (already in the template — turn ⬜ into ✅/❌)

- Visual research ran first: ≥ 1 finished batch (KEEP rows + GROUPING verdict) is cited with `informed-by:`.
- ≥ 3 structurally different directions were proposed; each had a structural bet, ≥ 1 quantified anti-goal and a research cite.
- The user chose the direction (recorded with their reason); losers sit in the archive; only the winner's card remains.
- The Identity Statement has three signatures (visual, interaction, structural).
- The Direction brief is complete: direction, signatures, every DD with its arbitration sentence, anti-goals, motifs, TOK names.
- Positioning cites `MKT` / competitor weaknesses, or is marked `Assumption:` when market is skipped.
- Every `DD` has `Trace:`, an arbitration sentence, Do and Don't; one covers surfaces and depth.
- Every `TOK` has a `Trace:` to a `DD` and a semantic name; strategy recorded; state token matrix present.
- Imagery roles defined; the style (from the style library), character, metaphors, references and the Imagery palette are confirmed by the user.
- Foundations hold concrete values: Color palette (light + dark hex, every contrast passes), Type scale, Spacing scale (4-pt), Layout metrics (margin, gaps, padding, control height, 44 pt targets, radii); every `TOK` has a value; the user saw them before approving.
- Accessibility states numbers: 4.5:1 / 3:1 contrast in light and dark, 44 pt targets, Dynamic Type range, Reduce Motion and Reduce Transparency.
- No specific screen is described; no vague words without evidence (conventions 10.7).
- Optional targets only: each has a subsection with DD overrides and target `TOK`s covering small-size legibility and tinted/accented rendering.

## End of step (gate)

1. Set `status: review` (never `approved` yourself). Run `python3 SKILL_DIR/scripts/trace.py scan --layer 02` and fix every error in this file, including `[visual-research]`.
2. Present: research batches and verdicts, the chosen direction and Identity Statement, the DD list (one line each), TOK count per group, per-target overrides, open questions.
3. Stop and wait for approval. Only when the user agrees set `status: approved`. Next step: `ios-screens`.
4. Never change product scope here (features, intents, data, permissions) — that is the PRD's. Missing information in the PRD (no accessibility NFR, a target without a reason in the persona, a feature an image suggests)? Do not add it yourself — record a `CR` in `spec/00-change-requests.md` (conventions 10.2).

## Common traps

- **Taste before research** → step 0 is not optional; with the daemon down, stop.
- **Three palettes on one structure** → that is one direction; regenerate until the mental model, gestures or pacing differ.
- **Empty adjectives** ("minimal, refined, modern") → every quality needs an opposite, every direction an anti-goal with a number.
- **Copying a pin** → extract the principle; never copy a layout, value or behavior from an image.
- **Jumping to color codes** before the user has chosen a direction — and the opposite trap: **leaving values open** ("the drawing agent proposes"), which pushes every colour and gap onto whoever builds the screen.
- **A default theme in disguise** — system blue, grey 8-pt cards and 16 pt everywhere because nobody chose; derive the palette and rhythm from the direction (dense vs airy, warm vs cool, the signature motifs).
- **Ignoring iOS conventions**: Back, tab bars, sheets and system gestures behave as users expect; a DD may break a convention only for a traceable reason.
- **Card soup** → every surface needs a reason (style vocabulary section 4); tonal grouping and spacing come before containers.
- **Porting iPhone tokens to the watch or a widget unchanged** → give each optional target its own legibility tokens.
