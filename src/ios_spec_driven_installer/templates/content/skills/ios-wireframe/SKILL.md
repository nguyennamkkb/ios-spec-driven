---
name: ios-wireframe
description: Step 4/7 of the iOS SwiftUI spec set — writes a SEMANTIC wireframe for every screen and surface (spec/04-wireframes/WF-SCR-NN-<slug>.md, same number and slug as its screen file) describing regions, hierarchy, content slots, interactions, states and adaptivity through token and principle IDs, never ASCII drawings, coordinates or color codes, so the agent that draws the UI keeps its full creative range. Plans every image as an asset (04-wireframes/_assets.md: role, placement, aspect, size, safe zone, prompt). Always works splash → onboarding (with ios-onboarding) → home → inner screens, then watch, widget (including Live Activities) and extension surfaces. Use whenever the user wants wireframes, a layout spec, a description of how a screen is laid out, splash or onboarding wireframes, widget or watch layouts, or calls /ios-wireframe.
---

# ios-wireframe — Semantic wireframes

Position in the chain: **step 4/7** · Reads `02-design-direction.md`, `03-screens/` · Writes `spec/04-wireframes/` · Next step: `ios-flow`.

## Why wireframes here are never drawn

The agent that draws the UI (human or AI) does its best work when it knows the **intent and the constraints**, and its worst when it is handed a rough sketch to copy. An ASCII frame or a list of coordinates gets copied literally — including the parts the author only sketched as a placeholder. So a wireframe here describes **what matters more than what, why, and which conditions it must survive**, and leaves the concrete layout to the drawing step. The script reports an error when it finds color codes, px/pt sizes, coordinates or box-drawing characters.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md.
2. Read `SKILL_DIR/references/spec-conventions.md` — shared rules for the whole set (IDs, allowed states in 3.2, `Surface:` in 4.1, targets in 5.3, headings in 5.5, splash-first in 12). When it disagrees with this file, it wins.
3. Read `SKILL_DIR/references/wireframe-guide.md` (format, forbidden list, good/bad examples) and `SKILL_DIR/references/onboarding-wireframes.md` (launch screen, splash, onboarding steps).
4. If `01-prd.md` `targets:` declares `watch`, `widget` or `extension:*`, also read `SKILL_DIR/references/surface-wireframes.md` (regions, states and adaptivity per surface).
5. Gate: `python3 SKILL_DIR/scripts/trace.py gate 02-design-direction 03-screens`. Not `approved` → stop and name the blocking file.
6. Read the DD and TOK lists (names and roles only) in `02-design-direction.md`, plus `## 7. Platform targets` when it exists (target-specific DD/TOK). Read `## Splash and onboarding` in `03-screens/_inventory.md` (onboarding type, which screen the launch screen resembles) and `## Other targets` when it exists.
7. Platform knowledge:
   - Always: invoke the `apple-design-iphone` skill and the `mobile-ux-fundamentals` skill.
   - When any screen has `Surface: widget`: invoke the `apple-design-widget` skill.
   - When any screen has `Surface: watch`: invoke the `apple-design-watch` skill.

   Use what they return as grounds for hierarchy and interaction decisions; cite DD/TOK IDs in the file, not the skills.
8. **UI/UX method:** invoke the `mobile-ui-master` skill for its screen-architecture, creative-composition and accessibility methods (regions and relationships, Screen Value Contract, information budget, container justification, accessibility reality check). Take its reasoning, not its values: tokens stay `TOK` IDs, layout stays semantic.
9. **Direction brief and vocabulary:** read `### Direction brief` in `02-design-direction.md` and the surface levels, depth levels and anti-slop list in `{{IDE_CONFIG_DIR}}skills/ios-design-direction/references/style-vocabulary.md`. Re-read the brief before every wireframe (conventions 14).
10. **Patterns:** read the screen's functional cards (`informed-by:` in its SCR file) — the text only, never the images (conventions 13, fence 1).
11. If a `WF-SCR-NN-<slug>.md` already exists, this is an **edit**: keep every ID, edit in place, bump `version` and add a `## Changelog` row.

## Order of work

1. **iPhone splash + onboarding first.** `Kind: splash` / `Kind: onboarding` screens carry the lowest IDs, so ID order puts them first. Invoke the `ios-onboarding` skill (its wireframe step) and apply `onboarding-wireframes.md` on top of this file. The screen the launch screen must resemble gets an extra region `R0 · Launch screen` (the only region allowed to hold no `SCR.B` block). When all splash + onboarding wireframes are written, **show them to the user before continuing** — this is where style drifts most easily.
2. **Home** (`Kind: home`), then the **inner iPhone screens**, in ID order.
3. **Other surfaces** (`Surface: watch`, `widget`, `extension:<type>`), in ID order, applying `surface-wireframes.md`.

## Process — one screen at a time

For each approved `SCR-NN`. **Before each screen, re-read the "Forbidden list" section of `wireframe-guide.md`.**

1. Run `trace.py context SCR-NN` and read that screen's file (goal, blocks, chosen option, `Surface:`).
2. Copy `SKILL_DIR/assets/WF.template.md` to `spec/04-wireframes/WF-SCR-NN-<slug>.md`, with the **same number and slug** as `03-screens/SCR-NN-<slug>.md` (ios-trace checks it). Trace to `SCR-NN` and the `DD`s that govern the screen (for non-iPhone surfaces, include the target-specific DD when `## 7. Platform targets` defines one).
3. **Layout regions**: split the screen into named regions (R1, R2…). Each region: role, the `SCR-NN.Bxx` blocks it holds, visual priority (`primary` / `secondary` / `tertiary`), surface level (L0 none · L1 tonal · L2 primary · L3 elevated · L4 expressive) with its reason, governing DD, relation to other regions ("R2 must be visible without scrolling while R1 is collapsed"). Every block of the screen sits in exactly one region; add no element that belongs to no block.
   - Widget: regions **per supported family** (small / medium / large / accessory for the lock screen); Live Activity: compact / minimal / expanded / lock screen presentations.
   - Watch: one glance region is `primary`; everything else is reachable by scrolling or the Digital Crown.
   - Extension: name the host-provided chrome (not drawn by the app), keep the app's own regions minimal, and name the hand-off to the main app.
4. **Content slots**: each piece of content: kind (text, number, icon, image, control), data source, realistic length/value range, type and color token by ID, overflow behaviour. For widgets and watch, size slots to **real data** at the smallest family/case (the longest realistic name, the largest number). Words for scales come from `01-prd` `## 8. Value vocabulary`.
   - **Image slots** (from the screen's Image need): `· image · AST-NN · <role> · <placement> · <aspect>` plus the surface code (`surface: <code>` from the `ios-app-imagery` skill's `surfaces.md` — invoke that skill to choose the concept, composition and native layers), the layout pattern (onboarding: `ios-onboarding` `visual-patterns.md` §2), the coverage (how much of the slot the art fills, or which edges crop it), which zone stays free for text and controls, the native layers laid over it (text, chips, bubbles, cards — never painted in), and the alt text or `decorative`. Mint the `AST-NN` (`trace.py next-id AST`) in `spec/04-wireframes/_assets.md` (from `SKILL_DIR/assets/_assets.template.md`) and invoke the `generating-oneshot-image-prompts` skill in Series mode to write, per asset and in order, its spec line `<aspect> · <size> · SCR-NN` and its copy-ready ```` ```prompt ```` and ```` ```negative ```` blocks — one image per asset, only the hex values of the design direction's `### Imagery palette`, the `Ground` hex as a solid background. Sizes and hex never appear in the wireframe file itself.
5. **Interactions**: each control: gesture, result, feedback (haptic/motion TOK), intent ("one tap saves, because DD-01"). Widget: every tap target names the deep-link intent it opens (which iPhone screen, which state). Watch: Digital Crown and scroll behaviour. Extension: what is handed back to the host or off to the app.
6. **States**: write the required `WF-SCR-NN.S-<state>` from the allowed list (`default`, `empty`, `loading`, `error`, `success`, `offline`, `permission`, `placeholder`). Each state: which regions change, what content replaces them, what the user does next. Widget surfaces **must** have `S-placeholder` (redacted/placeholder content shown before data loads and in the widget gallery). Watch surfaces describe short-session states (the user glances for a few seconds, data may be stale or still syncing from the phone).
7. **Adaptivity**:
   - iPhone: largest Dynamic Type size, smallest supported screen, dark mode, VoiceOver reading order (by region/slot name), Reduce Motion.
   - Widget / watch: tinted and accented rendering modes, always-on / luminance-reduced display, smallest family or case size, largest Dynamic Type the surface supports, VoiceOver. Drop iPhone-only items that do not apply (for example orientation or scrolling for a widget) instead of filling them with "not applicable" padding.
   - Extension: host size limits, dark mode, Dynamic Type, VoiceOver.
8. **Direction check** (before Self-check): the governing DDs and how each region / slot / interaction honours them, every anti-goal measured here, which region carries which signature motif, an anti-slop scan against the style vocabulary, a `Vocabulary: PRD §8` line, and the lowfi review result. Fix drift before writing the verdict. `built_from` lists `02-design-direction@<version>`.

**Subagents.** If wireframes are written by subagents, each brief carries the full Direction brief, the screen's SCR file, its functional cards (text) and this process. Every returned wireframe goes through `mobile-ui-master` `mode=review target=lowfi` and a check against the brief before it is accepted; a drifting file is redone (conventions 14).

## Self-check (already in the template — turn ⬜ into ✅/❌)

- File named `WF-SCR-NN-<slug>.md` like its screen; order splash → onboarding → home → inner screens.
- Every image slot cites an `AST`, names its surface code, concept, text zone and alt (or `decorative`); the `AST` in `_assets.md` has its spec line and a prompt using only the Imagery palette.
- Traces to the right `SCR-NN` and at least one DD.
- (Splash/onboarding) Meets the criteria of section 6 of `onboarding-wireframes.md`; the first screen has region R0 · Launch screen.
- Every `SCR-NN.Bxx` block sits in exactly one region; no element outside a block.
- Every region has a visual priority, a surface level (L0–L4) with a reason, and a governing DD.
- Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict "on direction".
- Color, type, spacing, motion and haptics are referenced only by `TOK` ID.
- Has `default` and every state the screen's edge cases require.
- Adaptivity complete for the surface (iPhone: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion).
- (Widget) Regions per supported family (or per Live Activity presentation); slots sized to real data; `S-placeholder` present; every tap target names its deep-link intent; tinted/accented rendering and smallest family covered.
- (Watch) One primary glance region; Digital Crown/scroll interactions described; short-session states; always-on and smallest case covered.
- (Extension) Host-provided chrome named and not redrawn; regions minimal; hand-off to the app or host described.
- No ASCII, coordinates, px/pt, color codes or "like app X".

## End of step (gate)

1. Review before presenting: invoke the `mobile-ui-master` skill with `mode=review target=lowfi` on the wireframes (first on the splash + onboarding set, then on the rest). Fix every BLOCKER and HIGH finding inside this layer; a finding that sits upstream becomes a `CR`.
2. Set every file to `status: review` (never set `approved` yourself).
3. Run `python3 SKILL_DIR/scripts/trace.py scan`. Fix every `[wireframe-forbidden]` error. Review the `[coverage] DD/TOK-NN is not used by any wireframe` warnings: an unused token may be superfluous, or a screen may be missing a principle.
4. Present: a table (WF, surface, region count, state count, governing DD), the hierarchy decisions worth discussing, open questions, scan result.
5. Stop. Ask the user to approve. Only when they agree set `status: approved` and name the next step: `ios-flow`.

## Common traps

- **Image as an afterthought**: "hero illustration here" with no asset. Every image is an `AST` with role, placement, aspect, size and prompt.
- **Sizes in the wireframe**: pixel or point sizes belong in `_assets.md`, not in the wireframe (the forbidden-pattern scan fails them).
- **Sneaky drawing**: using `|`, frames of `+` and dashes, or `[ Button ]` inside a code block "to illustrate". Do not illustrate — describe.
- **Too vague**: "the main content area displays information". Slots need real data and real limits.
- **Adding elements**: a button, banner or promo card that belongs to no block → raise a CR if it is needed.
- **Repeating the screen file**: do not copy the goal or options; reference IDs and add layout information only.
- **Forgotten states**: a screen with a list almost always needs `empty` and `loading`.
- **Permission step as a dead end**: the user declines and cannot continue. Declining always has a way forward.
- **Launch screen turned into a splash**: putting a logo and a greeting into the launch screen. The launch screen only keeps the unchanging parts of the first screen.
- **Widget as a shrunken iPhone screen**: copying the iPhone screen's regions into a small widget. A widget shows one glanceable answer per family; anything interactive beyond a tap or a simple intent button belongs in the app.
- **Widget without a placeholder**: the gallery and the first load show an empty or broken widget. `S-placeholder` is mandatory.
- **Watch screen that needs reading**: long text or several equal-priority regions. One glance region wins; the rest scrolls.
- **Extension redrawing the host**: describing a navigation bar or a Cancel button the host already provides.
- **Card soup**: every region at surface L2 with no reason. Start from L0 (spacing and type), climb only with a reason from the style vocabulary.
- **Direction drift across files**: later wireframes forget the motifs and anti-goals the first ones respected. Re-read the Direction brief before every file.
