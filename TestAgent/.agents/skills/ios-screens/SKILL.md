---
name: ios-screens
description: Step 3/7 of the iOS SwiftUI spec set — turns the feature list F into a screen inventory and one spec file per screen (spec/03-screens/), stating the goal and First Glance, the functional blocks SCR.B, the best implementation option backed by Pinterest functional-pattern research (mandatory for every screen), the delight moments and a per-file check against the approved design direction, every item carrying an ID that traces to the PRD and design direction; covers the iPhone app plus every declared target surface (watch, widget incl. Live Activities, app extensions); always works in the order splash (optional) → 7–13 onboarding screens designed with ios-onboarding → home → inner screens, with planned image needs. Use whenever the user wants to list screens, analyse "feature screens", decide what each screen holds, design onboarding or a splash, plan widget/watch/extension surfaces, or calls /ios-screens.
---

# ios-screens — Screen inventory and screen specs

Position in the chain: **step 3/7** · Reads `01-prd.md`, `02-design-direction.md` · Writes `spec/03-screens/` · Next step: `ios-wireframe`.

Each screen file answers: **what the user comes here to do**, **which functional blocks the screen offers, in order of value**, and **which implementation is best** for the most important block. A screen file **never describes layout** (top/bottom/left/right, cards, sizes) — that is the wireframe's job. Keeping them apart leaves the wireframe agent room to lay things out instead of copying a rough layout that was fixed too early.

A "screen" here is any user-facing surface: an iPhone screen, a watch screen, a widget kind (including a Live Activity), or an app-extension surface. Each is one `SCR` with a `Surface:` field.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; when it disagrees with this file, it wins), `SKILL_DIR/references/screen-guide.md` and **`SKILL_DIR/references/onboarding-screens.md`** (launch screen, splash, onboarding).
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 01-prd 02-design-direction`. Not `approved` → stop and name the blocking file.
3. Read `spec/00-registry.md` (run `scan` first if it is missing) to see every existing F, PER, DD. Open only the items you need in detail (`trace.py context F-03`).
4. Read `targets:` in the `01-prd.md` frontmatter, the `Target:` of every feature and, when present, `## 7. Platform targets` in `02-design-direction.md`. These decide which surfaces you must cover.
5. Platform knowledge:
   - Always: invoke the `apple-design-iphone` skill and the `mobile-ux-fundamentals` skill.
   - When `targets:` includes `watch`: invoke the `apple-design-watch` skill.
   - When `targets:` includes `widget`: invoke the `apple-design-widget` skill.
   Use them for platform rules and patterns only; this skill still decides the file format.
6. **Direction brief.** Read `### Direction brief` in `02-design-direction.md` (direction, signatures, every DD with its arbitration sentence, anti-goals, motifs, TOK names). Re-read it before every screen file — it is the yardstick for the Direction check (conventions 14).
7. **UI/UX method for every screen:** apply the `mobile-ui-master` skill's perceptual method (First Glance, Screen Value Contract, information budget) to state each screen's intent — as intent, never as layout.
8. **Onboarding:** invoke the `ios-onboarding` skill for the splash and onboarding — research, philosophy, the 7–13 screen sequence, the personalization map, priming and paywall rules. For any block that showcases a system capability (widget, Live Activity, notification, Siri) on a main screen, invoke the `mobile-ui-master` skill with `mode=ui` target `showcase`. Keep their decisions; layout belongs to `ios-wireframe`, values to `02-design-direction`.
9. **Vocabulary and citations:** every scale uses the words of `01-prd` `## 8. Value vocabulary`; never attribute a rule to a section that does not contain it — a missing or contradictory upstream rule becomes a `CR` (conventions 10.8–10.9).

## Process

### Phase A — Screen inventory (internal gate)

**Splash and onboarding always come first.** The first-launch experience decides when permissions are requested and which personalisation data the main screens use, so settle it before everything else.

1. **Splash + onboarding** per `onboarding-screens.md` and the `ios-onboarding` skill: decide whether there is a splash (only with a real job and a reason), design the 7–13 onboarding screens (philosophy, sequence, personalization map), state which screen the launch screen resembles and how returning users are handled. These screens get the lowest numbers (`SCR-01` = splash if there is one, then the onboarding steps consecutively), carry `Kind: splash` / `Kind: onboarding`, and exist **only on the iPhone surface**.
2. **Home:** the first main screen, `Kind: home`, numbered right after the last onboarding step; the onboarding hands over to it.
3. Group the remaining iPhone `F` into inner screens by **user goal**, not by feature: one screen serves one main goal and may hold several F (grouping method in `screen-guide.md`). Number them after home.
4. **Other surfaces** (only when `targets:` declares them): for every feature with `Target: watch`, `widget` or `extension:<type>`, plan the surfaces that serve it — one SCR per widget kind, per watch screen, per extension surface (guidance in `screen-guide.md` section 6). Each optional target needs **at least one** SCR with that `Surface:`, and every feature with `Target: <t>` must map to a screen of surface `<t>`.
5. Get IDs with `trace.py next-id SCR` for each screen, in this order: splash, onboarding, home, inner iPhone screens, then other surfaces (watch, widget, extensions).
6. Write `spec/03-screens/_inventory.md` from `SKILL_DIR/assets/_inventory.template.md`: **Splash and onboarding** first (the onboarding philosophy, sequence and personalization map from `ios-onboarding`, plus the Launch screen and Returning users lines), then the screen inventory with a Surface column, the F → SCR matrix, features intentionally left without a screen (Could/Won't only, with a reason), and **Other targets** (watch/widget/extension surfaces; write `iPhone only.` when `targets:` is just `iphone` — the heading stays).
7. Run `trace.py scan` — every Must/Should F must have a screen in the matrix, and every declared target must have a surface.
8. Set the inventory to `status: review` and **stop for the user to approve the inventory**. Adding or removing a screen now is cheap; after 12 files and wireframes it is expensive.

### Phase B — One file per screen

Start only when `_inventory.md` is `approved`. Write **splash and the onboarding steps first**, in ID order, also applying section 6 of `onboarding-screens.md`; then the iPhone main screens; then the other surfaces. Work **one screen at a time**; before each screen, re-read this section, the Direction brief and the trap list at the end (quality tends to drop on later screens).

**Pattern research — mandatory for every screen** (conventions 13):

1. First re-use the step-2 batches: look through the KEEP/MAYBE images in `spec/references/visual-research/bN-direction-*/` for references that show this screen's job.
2. For what is still missing, check the daemon (`~/.kimi-webbridge/bin/kimi-webbridge status`; not running → stop and ask the user to start it) and invoke the `pinterest-scout` skill with batch home `spec/references/visual-research/bN-pattern-<slug>/` (queries describe the job, e.g. "habit check-in one tap ios"). Related screens may share one pattern batch.
3. Each keep gets a **functional card** (pinterest-scout 3b′): Serves, Job pattern, Blocks, Interaction, States shown, Steal, Avoid, **Fits direction**. A pattern that breaks a DD or an anti-goal is recorded as `Fits direction: no` and never chosen.
4. The screen file cites the batch (`informed-by: …/ANALYSIS.md#Gx`) in `## Implementation options`; ios-trace fails a screen file without a finished batch cited.

**Subagents.** If screens are written by subagents, each brief carries the full Direction brief, the screen's governing DDs, its pattern batch and this Phase B. Re-check every returned file against the brief before accepting it; a file whose Direction check is thin or whose choices contradict a DD is redone (conventions 14).

For each `SCR-NN`, copy `SKILL_DIR/assets/SCR.template.md` to `spec/03-screens/SCR-NN-<slug>.md`:

0. **Definition fields**: `Trace:` to the F (or NFR) it serves; `Kind:` for iPhone screens only (`main`, `home`, `splash`, `onboarding`); `Surface:` — omit the line or write `iphone` for iPhone screens, otherwise `watch`, `widget` or `extension:<type>`, which must be a declared target; `Status:`.
1. **Goal**: one sentence, with a measurable success metric (e.g. "an entry is logged in ≤ 3 taps"), then **First Glance** (what must win attention first and why) and the **value contract** (what the user must understand without reading every block) — intent, not layout.
2. **Usage context**: which persona, when, coming from where, in what mood (trace PER). For non-iPhone surfaces add the host context (wrist raise, Home Screen glance, share sheet inside another app).
3. **Functional blocks** `SCR-NN.BNN` (IDs from `next-id SCR-NN.B`), ordered by value. Each block: trace to F (or NFR for splash/onboarding, permissions, security), its function, the data shown/entered, the actions the user can take. A block that only shows static content gets `Static: true`.
4. **Implementation options**: start with the **Pattern research** table (keeps, job pattern, steal, avoid, fits the direction?) and its `informed-by:` cite. Then, for the most important block (and any block with a hard choice), compare **at least 2 viable options** — usually two researched patterns — assess them against the relevant DD, choose one and give the reason. This is where you answer "what is the best, most valuable way to build this".
5. **Delight moments**: 1–2 moments that create a positive feeling, traced to DD, described as behaviour and feeling, not as visuals.
6. **Image need**: none, or a role (hero · illustration · empty-state · success · background · evidence) and its surface code from the `ios-app-imagery` skill's `surfaces.md`, with the one-line meaning it carries for this screen's job (no meaning, no picture; geometry and loading are native); onboarding screens follow `ios-onboarding` `onboarding-imagery.md`. The wireframe turns it into an `AST`.
7. **Edge cases**: first launch, no data, a lot of data, lost access/permission, errors. For widgets and extensions add stale data and the app never having been opened; for watch add a disconnected phone.
8. **Direction check** (before Self-check): the DDs governing the screen and how each is honoured (name the block, option or delight moment), every anti-goal and how the screen stays inside it, the signature motifs used, a `Vocabulary: PRD §8` line confirming every scale uses the PRD's words, and a verdict. Fix any drift before writing the verdict. `built_from` lists `02-design-direction@<version>`.

## Self-check (each screen file)

- Goal is one sentence with a measurable metric; First Glance and value contract stated as intent.
- Pattern research cited (`informed-by:` a finished batch); every pattern row states whether it fits the direction; the chosen option follows a fitting pattern.
- Direction check cites the governing DDs, every anti-goal and the motifs; verdict "on direction".
- `Surface:` is omitted/`iphone` for iPhone screens, otherwise a target declared in `01-prd` `targets:`; it matches the Surface column in `_inventory.md`.
- (Splash/onboarding) Has `Kind:`, is on the iPhone surface, numbered splash → onboarding → home; 7–13 onboarding screens with their archetype and map row; skippable; no terms, rating prompts or iOS how-to.
- Image need stated (role and reason, or none); scales use PRD §8 words; every "per §X" points to text that really says it.
- (Non-iPhone surface) No `Kind:` other than `main`; the F it serves has a matching `Target:`; blocks respect the surface limits (glanceable, few actions, hand-off to the app).
- Every block has `Trace:` to an F (or NFR); the screen's main F matches `_inventory.md`.
- Blocks are ordered by value and have data and actions.
- At least one comparison of 2 options with a choice and a DD-based reason.
- A delight moment traced to DD.
- Edge cases for: first time, empty, error.
- No words for position, size, colour, or layout component names (card, grid, top bar…).
- No feature added beyond the PRD (if something is missing → write a CR).

## End of step (gate)

1. Every screen file `status: review`. Run `trace.py scan` and fix every error in `03-screens/`.
2. Present: splash + onboarding first (chosen style, number of steps, where permissions are requested), then the main screen table (ID, name, goal, block count), then the other surfaces per target, the key implementation choices with the pattern batches behind them, any drift found and fixed by the Direction checks, any CRs written, open questions.
3. Stop for approval. When the user agrees, set `approved` on the approved files. Next step: `ios-wireframe`.

## Common traps

- **Screen = feature** (one screen per F) → a fragmented app. Group by goal.
- **Drifting into wireframe**: "big button at the bottom, rounded card" → only state function and order of value.
- **Fake options**: two options where one is obviously bad just to have a comparison. Both options must be viable.
- **Forgotten secondary screens**: permissions, settings, app-lock state — if the PRD has a related NFR, it needs a screen.
- **Onboarding as a manual**: feature-tour slides. A long onboarding is fine only when every screen asks, proves or lets the user act (`ios-onboarding`); users remember what they did, not the slides they swiped past.
- **Confusing the launch screen with a splash**: the launch screen has no text, no logo unless the first screen has one, and is not an SCR.
- **Requesting every permission on first launch**: prime a permission right before the step that needs it (one Continue, no cancel); request the rest when the user reaches the feature.
- **Inventing upstream rules**: "per §7 privacy rule" when §7 says no such thing. Write a CR instead.
- **A second vocabulary**: four mood words on the widget, five in the check-in. Use PRD §8 everywhere.
- **Adding features** because "every app has it" → write a CR, do not add it.
- **Copying a pin** → take the job pattern and its structural device, never its layout, style or values; a beautiful pattern that breaks a DD is still rejected.
- **Direction drift across files** → screen 9 quietly stops following the motifs screen 1 used. Re-read the Direction brief before every file; the Direction check is not a formality.
- **Shrunken iPhone screens on other surfaces**: a widget or watch screen that copies the iPhone screen's blocks. Pick the one thing worth a glance and hand off the rest to the app.
- **Undeclared surfaces**: planning a widget or a share extension the PRD did not declare in `targets:` → write a CR instead.
- **Numbering other surfaces in between**: a widget SCR numbered before the iPhone main screens. iPhone screens first, then other surfaces.
