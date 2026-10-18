---
name: ios-design-direction
description: Step 2/7 of the iOS SwiftUI spec set — the project-wide UI style direction (spec/02-design-direction.md) covering brand spirit, visual positioning against competitors, design principles DD and design tokens TOK with IDs, built from the PRD's personas, NFRs and target platforms (iPhone plus optional watchOS, widget, app extensions) and, when researched, the market file's competitor weaknesses. Use whenever the user wants to settle the style, mood, design language, colors, typography or motion of an iOS app, mentions "design direction" or "design director", or calls /ios-design-direction — even when they only ask "what should the app look like?".
---

# ios-design-direction — Design direction

Position in the chain: **step 2/7** · Reads `spec/00-market.md` (when researched) and `spec/01-prd.md` · Writes `spec/02-design-direction.md` · Next step: `ios-screens`.

This file is the compass for every agent that draws UI later. It must be **specific enough to decide** (when two approaches compete, which principle wins) but it **never draws for them** — it describes no screen at all. Wireframes in step 4 only call `DD` and `TOK` by name, so everything here needs an ID and a meaningful name.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` — shared rules for the whole set. When it disagrees with this file, it wins.
3. Gate: run `python3 SKILL_DIR/scripts/trace.py gate 00-market 01-prd`. The gate passes `00-market` automatically when the PRD says `market: skipped`. Anything not `approved` → stop, name the blocking file, write nothing.
4. Read `SKILL_DIR/references/token-guide.md` — token groups and naming.
5. Read selectively:
   - `01-prd.md`: the `targets:` and `market:` frontmatter, `## 2. Target platforms`, `## 3. Personas`, `## 5. Non-functional requirements`. No need to read each `F` in detail.
   - `00-market.md` (only when `market: researched`): the competitor table in `## 1. Competitors` — especially the "Weaknesses (from reviews)" column — and the `MKT` titles. That is enough for visual positioning.
6. Platform knowledge — always invoke the `apple-design-iphone` skill and the `mobile-ux-fundamentals` skill. Depending on `targets:`:
   - `watch` → also invoke the `apple-design-watch` skill and the `wearable-ux-fundamentals` skill.
   - `widget` → also invoke the `apple-design-widget` skill and the `widget-ux-fundamentals` skill.
   - `extension:<type>` → no extra skill: extensions follow the iPhone HIG plus the conventions of the host app they appear in.
7. If `spec/02-design-direction.md` already exists, this is an **edit**: keep every ID, edit in place, bump `version` and add a `## Changelog` row (conventions section 8). Get new IDs with `python3 SKILL_DIR/scripts/trace.py next-id DD` (or `TOK`).

## Process

### 1. Brand spirit
From the `PER` moments of use (when, where, which mood) and the `NFR`s, derive 3–5 emotional qualities the app must convey, each paired with **what it is not** (for example "calm — not dull"). The opposite tells the drawing agent where to stop.

### 2. Visual positioning against competitors
Describe in a few words the visual language of 3–4 main competitors, point out the gap and choose your position.
- `market: researched` → take the competitors from the `00-market.md` table. Their review weaknesses are the strongest signal ("users complain the charts are unreadable at night" is a positioning opportunity). Cite the `MKT` IDs that support the gap.
- `market: skipped` → ask the user which apps they compare against, and write each line about them as `Assumption:` (conventions 5.2). Never invent competitors.

### 3. Propose directions — internal gate
Offer **2–3 style directions** that genuinely differ (not three shades of one idea). Each direction: name, 3-sentence description, which persona it fits best, risk. If optional targets exist, add one line per direction on how it carries over to them (a texture-heavy direction may not survive a tinted widget or a small watch face). **Stop and wait for the user to choose** (or blend). This is the most expensive decision to get wrong, so never choose on their behalf.

### 4. Design principles → `DD`
5–8 principles for the chosen direction. Each `DD` has:
- `Trace:` to the `PER` or `NFR` it serves.
- One principle sentence that can **arbitrate** ("When adding information competes with removing a step, removing the step wins").
- **Do** and **Don't**, at least one concrete example each.

### 5. Design tokens → `TOK`
Define tokens following `token-guide.md`: semantic colors, typography (on Dynamic Type text styles), spacing, corner radius, material, elevation, motion, haptics, icons. Each `TOK` has a `Trace:` to a `DD`, a semantic name (`color.surface.calm`, not `blue-500`), a role, and a value **only when the user has confirmed it**; otherwise write "Value: drawing agent proposes per DD-xx".

### 6. Motion, feedback and accessibility
Motion principles (when things move, when they stay still), haptics per kind of action, behaviour with Reduce Motion on, minimum contrast, support for the largest text sizes, dark mode, VoiceOver labelling.

### 7. Platform targets (only when `targets:` has more than `iphone`)
For each optional target, write one subsection in `## 7. Platform targets`:
- **Which DDs apply, and which are overridden** for that target and why (for example DD-03 "show the trend, not the number" is overridden on the watch complication, where only one number fits).
- **Target-specific `TOK`s**, each still with a `Trace:` to a `DD`. Typical needs:
  - `watch`: typography that stays readable at a glance on small faces, complication-safe colors (legible when the watch face tints them), short haptics on the wrist, always-on dimmed state.
  - `widget`: rendering in full-color, accented and tinted (monochrome) modes, legibility on any wallpaper and in StandBy, no reliance on color alone.
  - `extension:<type>`: inherits the host's chrome and system appearance; tokens limit themselves to the content area (brand accent, content typography).
- Do not repeat iPhone tokens that apply unchanged — reference them by ID.

When `targets:` is just `iphone`, keep the `## 7. Platform targets` heading and write `iPhone only.` under it.

## Output

Copy `SKILL_DIR/assets/02-design-direction.template.md` to `spec/02-design-direction.md` and fill it. Keep the template's `##` headings exactly — the script checks them. Frontmatter `built_from` lists `01-prd@<current version>`, plus `00-market@<current version>` when `market: researched`.

## Self-check (already in the template — turn ⬜ into ✅/❌)

- The user chose one of the proposed directions (recorded in section 2).
- Visual positioning cites `MKT` / competitor weaknesses, or is marked `Assumption:` when `market: skipped`.
- Every `DD` has `Trace:`, an arbitration sentence, Do and Don't.
- Every `TOK` has a `Trace:` to a `DD` and a semantic name, never named after its value.
- No concrete value the user has not confirmed.
- Dynamic Type, dark mode, Reduce Motion and contrast are covered.
- No specific screen is described.
- No vague words without evidence (conventions 10.7).
- Only when optional targets exist: each optional target has a subsection stating which DDs apply or are overridden.
- Only when optional targets exist: every target-specific `TOK` traces a `DD`; watch/widget tokens cover small-size legibility and tinted/accented rendering.

## End of step (gate)

1. Set `status: review` (never set `approved` yourself). Run `python3 SKILL_DIR/scripts/trace.py scan --layer 02` and fix every error in this file.
2. Present: the chosen direction, the DD list (one line each), TOK count per group, per-target overrides, open questions.
3. Stop and wait for approval. Only when the user agrees set `status: approved`. Next step: `ios-screens`.
4. Missing information in the PRD (for example no accessibility NFR, or a target without a reason in the persona)? Do not add it to the PRD yourself — record a `CR` in `spec/00-change-requests.md` (conventions 10.2).

## Common traps

- **Empty adjectives** ("minimal, refined, modern") → every quality needs an opposite and Do/Don't examples.
- **Jumping straight to color codes** before the user has chosen a direction.
- **Copying a famous app verbatim** → positioning must name the difference.
- **Ignoring iOS conventions**: Back button, tab bar, sheets and system gestures behave the way users expect; a DD may break a convention only for a traceable reason.
- **Porting iPhone tokens to the watch or a widget unchanged** → a gradient card or thin body text breaks in tinted widgets and on a 41 mm face; give each optional target its own legibility tokens.
- **Invented competitors when research was skipped** → ask the user and mark each line `Assumption:`.
