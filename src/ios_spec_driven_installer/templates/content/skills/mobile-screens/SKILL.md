---
name: mobile-screens
description: Step 3/7 of the mobile spec set (iOS or Android) — turns the feature list F into a screen inventory with standard screen names, order, feedback surfaces FBK and tips TIP, and one spec file per screen (spec/03-screens/), stating the goal and First Glance, the functional blocks SCR.B with Free/Plus access and platform capability needs, the best option compared against the design direction and the Figma components, the state matrix Figma must draw, the full copy deck, the delight moments and a per-file check against the approved design direction, every item carrying an ID that traces to the PRD and design direction; covers the phone app plus every declared target surface (wearable, widget incl. `ongoing-activity` surfaces, app extensions); always works in the order splash (optional) → 7–13 onboarding screens designed with mobile-onboarding → home → inner screens, with planned image needs. Use whenever the user wants to list screens, analyse "feature screens", decide what each screen holds, design onboarding or a splash, plan widget/watch/extension surfaces, or calls /mobile-screens.
---

# mobile-screens — Screen inventory and screen specs

Position in the chain: **step 3/7** · Reads `01-prd.md`, `02-design-direction.md`, `02-components.md` and the Figma file · Writes `spec/03-screens/` and rows of `spec/00-figma-todo.md` · Next step: `mobile-wireframe`.

Each screen file answers: **what the user comes here to do**, **which functional blocks the screen offers, in order of value**, **which implementation is best** for the most important block, **which states Figma must draw**, and **every word the screen shows**. A screen file **never describes layout** (top/bottom/left/right, cards, sizes) — that is the wireframe's job. Keeping them apart leaves the wireframe agent room to lay things out instead of copying a rough layout that was fixed too early.

A "screen" here is any user-facing surface: an phone screen, a watch screen, a widget kind (including an `ongoing-activity`), or an app-extension surface. Each is one `SCR` with a `Surface:` field.

## Before you start

1. Let `SKILL_DIR` be the directory holding this SKILL.md. Read `SKILL_DIR/references/spec-conventions.md` (shared rules; when it disagrees with this file, it wins), `SKILL_DIR/references/screen-guide.md`, `SKILL_DIR/references/ux-review.md` (journey walkthrough, heuristics, severity, option scoring) and **`SKILL_DIR/references/onboarding-screens.md`** (launch screen, splash, onboarding).
2. Gate: `python3 SKILL_DIR/scripts/trace.py gate 01-prd 02-design-direction 02-components`. Not `approved` → stop and name the blocking file.
3. Read `spec/00-registry.md` (run `scan` first if it is missing) to see every existing F, PER, DD. Open only the items you need in detail (`trace.py context F-03`).
4. Read `targets:` in the `01-prd.md` frontmatter, the `Target:` of every feature and, when present, `## 7. Platform targets` in `02-design-direction.md`. These decide which surfaces you must cover.
5. **Figma.** Invoke the Figma design skill set — each one not loaded yet in this session: `figma-ui-flow` (how to read the file: page order, sections and frame names, the screens already drawn), `figma-agent-tools` (how to call every figma-agent tool), `asset-generator` (what an image need can become, so the Image need line asks only for what can be made). Then `figma_status` to connect. Read `02-components.md` (the `CMP`s that exist) and look at the drawn screens (`get_document_info`, `screenshot`) — a screen the user already drew is the starting point of its file, not something to redesign. No connection → Phase A may run, but stop before Phase B and tell the user to connect the file: a screen file written without looking at its drawing redesigns it. These skills ship with the figma-agent-UI project, not with this toolkit; one of them missing → **stop**, name it, and ask the user to install it from figma-agent-UI. Then check the open file's key equals `figma:` in `02-design-direction.md`; a different file → **stop** and ask (conventions 13.4).
6. **Direction brief.** Read `### Direction brief` in `02-design-direction.md` (direction, signatures, every DD with its arbitration sentence, anti-goals, interaction rules, motifs, TOK and CMP names). Re-read it before every screen file — it is the yardstick for the Direction check (conventions 14).
7. **UI/UX method for every screen:** apply the `mobile-ui-master` skill's perceptual method (First Glance, Screen Value Contract, information budget) to state each screen's intent — as intent, never as layout.
8. **Onboarding:** invoke the `mobile-onboarding` skill for the splash and onboarding — category leaders, philosophy, the 7–13 screen sequence, the personalization map, priming and paywall rules. For any block that showcases a system capability (widget, `ongoing-activity`, notification, `quick-action`) on a main screen, invoke the `mobile-ui-master` skill with `mode=ui` target `showcase`. Keep their decisions; layout belongs to `mobile-wireframe`, values to `02-design-direction`.
9. **Paid plan:** when `01-prd` sells a paid plan, list which features are free and which are paid before Phase A; a missing or unclear entitlement is a `CR` against the PRD, never a guess. The inventory then has a paywall screen that can be opened after onboarding (the onboarding soft paywall alone is not enough), and every `plus-locked` tap names it as its result.
10. **Vocabulary and citations:** every scale uses the words of `01-prd` `## 8. Value vocabulary`; never attribute a rule to a section that does not contain it — a missing or contradictory upstream rule becomes a `CR` (conventions 10.8–10.9).

## Process

### Phase A — Screen inventory (internal gate)

**Splash and onboarding always come first.** The first-launch experience decides when permissions are requested and which personalisation data the main screens use, so settle it before everything else.

1. **Splash + onboarding** per `onboarding-screens.md` and the `mobile-onboarding` skill: decide whether there is a splash (only with a real job and a reason), design the 7–13 onboarding screens (philosophy, sequence, personalization map), state which screen the launch screen resembles and how returning users are handled. These screens take the first rows of the inventory's `Order` column (splash if there is one, then the onboarding steps consecutively), carry `Kind: splash` / `Kind: onboarding`, and exist **only on the phone surface**.
2. **Home:** the first main screen, `Kind: home`, the row right after the last onboarding step; the onboarding hands over to it.
3. Group the remaining phone `F` into inner screens by **user goal**, not by feature: one screen serves one main goal and may hold several F (grouping method in `screen-guide.md`). Order them after home.
4. **Other surfaces** (only when `targets:` declares them): for every feature with `Target: wearable`, `widget` or `extension:<kind>`, plan the surfaces that serve it — one SCR per widget kind, per wearable screen, per extension surface (guidance in `screen-guide.md` section 6). Each optional target needs **at least one** SCR with that `Surface:`, and every feature with `Target: <t>` must map to a screen of surface `<t>`.
5. Get IDs with `trace.py next-id SCR`. IDs only grow and are never renumbered; the order users meet the screens lives in the `Order` column (conventions 12).
6. **Name every screen** (conventions 13.3): one to three words, Title Case, unique — `Today`, `Check-in`, `Entry Detail`. The name is used unchanged in the screen file, the Figma section and frames, and conversation; a screen the user already drew, or a step 2 proof screen, keeps the name it has in Figma unless the user renames it.
7. **Feedback surfaces and tips:** every toast, banner, dialog, popover and system alert the features need is an `FBK` (`next-id FBK`), every first-visit tip a `TIP` (`next-id TIP`), each tracing its screen, with trigger, copy keys and dismissal.
8. Write `spec/03-screens/_inventory.md` from `SKILL_DIR/assets/_inventory.template.md`: **Splash and onboarding** first (the onboarding philosophy, sequence and personalization map from `mobile-onboarding`, plus the Launch screen and Returning users lines), then the screen inventory with `Order`, `Name`, `Kind` and `Surface` columns, the F → SCR matrix, the feedback surfaces and tips, features intentionally left without a screen (Could/Won't only, with a reason), and **Other targets** (watch/widget/extension surfaces; write `phone only.` when `targets:` is just `phone` — the heading stays).
9. **Journey walkthrough** (`ux-review.md` §1): walk the core loop and the 1–3 most important other tasks through the inventory as a first-time and a returning user, asking the four walkthrough questions at every step; fill `## Journey walkthrough`, run the `mobile-ui-master` skill `mode=review target=prototype` on the same paths, and fix every BLOCKER and HIGH finding by changing the inventory now.
10. Run `trace.py scan` — every Must/Should F must have a screen in the matrix, every declared target a surface, and the order must hold.
11. Set the inventory to `status: review` and **stop for the user to approve the inventory**, showing the journey walkthrough and its remaining findings. Adding or removing a screen now is cheap; after 12 files and wireframes it is expensive.

### Phase B — One file per screen

Start only when `_inventory.md` is `approved`. Write **splash and the onboarding steps first**, in `Order`, also applying section 6 of `onboarding-screens.md`; then the phone main screens; then the other surfaces. Work **one screen at a time**; before each screen, re-read this section, the Direction brief and the trap list at the end, then answer the pre-flight questions in `ux-review.md` §0 for yourself (quality tends to drop on later screens).

**Start from what exists.** Before each screen: `find_nodes` for its section or frames by name, `screenshot` what is drawn, and `search_design_system` for components that already solve its blocks. A drawn screen, including an approved `Direction proof` frame from step 2 (`### Direction proof` in `02-design-direction.md`), fixes the blocks it shows; the file records them and adds what the PRD needs that the drawing lacks (states, errors, copy). A difference between the drawing and the PRD is a `CR`, never a silent choice.

**Subagents.** If screens are written by subagents, each brief carries the full Direction brief, the screen's governing DDs, its Figma section (name and node id, if drawn) and this Phase B. The subagent answers the `ux-review.md` §0 questions before it starts. Re-check every returned file against the brief before accepting it; a file whose Direction check is thin or whose choices contradict a DD is redone (conventions 14).

For each `SCR-NN`, copy `SKILL_DIR/assets/SCR.template.md` to `spec/03-screens/SCR-NN-<slug>.md`:

0. **Definition fields**: `Name:` — the standard name from the inventory; `Figma:` — the node id of its section when it already exists in Figma (otherwise leave the line out; step 4 adds it); `Trace:` to the F (or NFR) it serves; `Kind:` for phone screens only (`main`, `home`, `splash`, `onboarding`); `Surface:` — omit the line or write `phone` for phone screens, otherwise `wearable`, `widget` or `extension:<kind>`, which must be a declared target; `Status:`.
1. **Goal**: one sentence, with a measurable success metric (e.g. "an entry is logged in ≤ 3 taps"), then **First Glance** (what must win attention first and why) and the **value contract** (what the user must understand without reading every block) — intent, not layout.
2. **Usage context**: which persona, when, coming from where, in what mood (trace PER). For non-phone surfaces add the host context (wrist raise, Home Screen glance, share sheet inside another app).
3. **Functional blocks** `SCR-NN.BNN` (IDs from `next-id SCR-NN.B`), ordered by value. Each block: trace to F (or NFR for splash/onboarding, permissions, security), its function, the data shown/entered, the actions the user can take — each action with its result: `→ SCR-NN` (opens a screen), `→ FBK-NN` (shows a feedback surface), `→ data: <what changes>` or `→ system: <alert, system share panel…>`. Step 4 turns these into interactions, step 5 into edges, step 6 into FRs, so an action without a result is a gap in all three. A block that only shows static content gets `Static: true`. When the PRD sells a paid plan, every block gets `Access: free | plus | plus-locked — <what the free user sees and what a tap does>`. A block that needs a permission, system capability or `permission-manifest` entry names it in `Capability:` — and if a selected platform cannot do what the block promises (background limits, widget refresh budgets, missing API), say so now and write a `CR`.
4. **Options**: for the most important block (and any block with a hard choice), compare **at least 2 viable options**, argued with the `mobile-ui-master` skill and the relevant DDs; reuse a `CMP` or a drawn frame where one fits and cite its ID or node id; state the platform feasibility of each; score them with `ux-review.md` §5, choose one, give the reason and a revisit condition. This is where you answer "what is the best, most valuable way to build this".
5. **Delight moments**: 1–2 moments that create a positive feeling, placed at the core-loop reward or the end of the task (Peak-End), traced to DD, described as behaviour and feeling, not as visuals. Each names its haptic (`TOK` or none) and what replaces its motion under `reduced-motion` (conventions 13.2: motion and haptics live in the spec).
6. **Image need**: none, or a role (hero · illustration · empty-state · success · background · evidence) and its surface code from the `mobile-app-imagery` skill's `surfaces.md`, with the one-line meaning it carries for this screen's job (no meaning, no picture; geometry and loading are native); onboarding screens follow `mobile-onboarding` `onboarding-imagery.md`. The wireframe turns it into an `AST`.
7. **Edge cases**: first launch, no data, a lot of data, lost access/permission, errors, and success when an action needs a confirmation the user can see. For widgets and extensions add stale data and the app never having been opened; for watch add a disconnected phone. Each edge case says which state of `## States` shows it, or why the screen does not change. Largest text is not an edge case here: `mobile-wireframe` checks it in 4c.
8. **States**: the state matrix Figma must draw — `default` in Dark and Light, and one row for every edge case that changes what the screen shows (the shared list in conventions 3.2 — `empty`, `loading`, `error`, `success`, `offline`, `permission`, `placeholder`, `locked` — or a screen-specific state in lowercase-hyphen such as `heavy-day`). A widget screen always has `placeholder`. Every state will need a wireframe state (step 4) and an FR that says when it shows and how the user leaves it (step 6). Each row: why it exists and its frame name `SCR-NN · <Name> · <State> · <Dark|Light>`; leave `Node` empty — step 4d fills it. A state that is missing in Figma becomes a row in `00-figma-todo.md`.
9. **Copy**: every string the screen shows, in English, keyed `area.screen.element` — titles, labels, buttons, placeholders, empty and error texts, FBK and TIP texts on this screen, accessibility labels, and the longest realistic value used for stress tests. Also the strings the system shows for this screen: the purpose string of every permission (a `permission-manifest` entry) its blocks name in `Capability:` (`system.permission.<name>`), and the notifications it sends or that open it (`notification.<kind>.title`, `.body`, `.hiddenPreview`). Wireframes and Figma use these texts verbatim.
10. **UX pass**: check the file against `ux-review.md` §2, §3 and §6; fix every BLOCKER and HIGH finding (a cause upstream is a `CR`) and record the result in the Direction check's `UX pass:` line.
11. **Direction check** (before Self-check): the DDs governing the screen and how each is honoured (name the block, option or delight moment), every anti-goal and how the screen stays inside it, the interaction rules it uses, the signature motifs used, a `Vocabulary: PRD §8` line confirming every scale uses the PRD's words, and a verdict. Fix any drift before writing the verdict. `built_from` lists `02-design-direction@<version>`.

## Self-check (each screen file)

- Goal is one sentence with a measurable metric; First Glance and value contract stated as intent.
- `Name:` matches the inventory; a drawn screen was the starting point, and every drawing-vs-PRD difference is a CR.
- Direction check cites the governing DDs, every anti-goal, the interaction rules and the motifs; verdict "on direction".
- `## States` covers default (Dark and Light) and every edge case that changes the screen, with no `largest-text` row (largest text is a 4c check in `mobile-wireframe`, conventions 3.2); a widget has `placeholder`; frame names follow conventions 13.3.
- Every action names its result (`→ SCR-NN`, `→ FBK-NN`, `→ data`, `→ system`); every edge case names the state that shows it.
- `## Copy` holds every string, error and accessibility label, keyed `area.screen.element`, plus the permission purpose strings and notification texts of this screen.
- `Access:` on every block when a paid plan is sold; `Capability:` on every block that needs a permission or system API; platform limits raised as CRs.
- `Surface:` is omitted/`phone` for phone screens, otherwise a target declared in `01-prd` `targets:`; it matches the Surface column in `_inventory.md`.
- (Splash/onboarding) Has `Kind:`, is on the phone surface, ordered splash → onboarding → home in the inventory; 7–13 onboarding screens with their archetype and map row; skippable; no terms, rating prompts or how-to for the device.
- Image need stated (role and reason, or none); scales use PRD §8 words; every "per §X" points to text that really says it.
- (Non-phone surface) No `Kind:` other than `main`; the F it serves has a matching `Target:`; blocks respect the surface limits (glanceable, few actions, hand-off to the app).
- Every block has `Trace:` to an F (or NFR); the screen's main F matches `_inventory.md`.
- Blocks are ordered by value and have data and actions.
- UX pass (`ux-review.md` §2, §3, §6) leaves no open BLOCKER or HIGH; the chosen option has a §5 score and a revisit condition.
- At least one comparison of 2 options with a choice and a DD-based reason; existing CMPs reused where they fit.
- A delight moment traced to DD, with its haptic and `reduced-motion` behaviour.
- Edge cases for: first time, empty, error.
- No words for position, size, colour, or layout component names (card, grid, top bar…).
- No feature added beyond the PRD (if something is missing → write a CR).

## End of step (gate)

1. Every screen file `status: review`. Run `trace.py scan` and fix every error in `03-screens/`.
2. Present: splash + onboarding first (chosen style, number of steps, where permissions are requested), then the main screen table (order, ID, name, goal, block count, states), then the other surfaces per target, FBK and TIP counts, the key option choices, any drift found and fixed by the Direction checks, any CRs written, open questions.
3. Stop for approval. When the user agrees, set `approved` on the approved files. Next step: `mobile-wireframe`.

## Common traps

- **Screen = feature** (one screen per F) → a fragmented app. Group by goal.
- **Drifting into wireframe**: "big button at the bottom, rounded card" → only state function and order of value.
- **Fake options**: two options where one is obviously bad just to have a comparison. Both options must be viable.
- **Forgotten secondary screens**: permissions, settings, app-lock state, the paywall — if the PRD has a related NFR or sells a plan, it needs a screen.
- **Dead-end actions**: "Tap to see more" with no `→ SCR-NN` — the flow step cannot connect it and the logic step cannot test it.
- **Onboarding as a manual**: feature-tour slides. A long onboarding is fine only when every screen asks, proves or lets the user act (`mobile-onboarding`); users remember what they did, not the slides they swiped past.
- **Confusing the launch screen with a splash**: the launch screen has no text, no logo unless the first screen has one, and is not an SCR.
- **Requesting every permission on first launch**: prime a permission right before the step that needs it (one Continue, no cancel); request the rest when the user reaches the feature.
- **Inventing upstream rules**: "per §7 privacy rule" when §7 says no such thing. Write a CR instead.
- **A second vocabulary**: four mood words on the widget, five in the check-in. Use PRD §8 everywhere.
- **Adding features** because "every app has it" → write a CR, do not add it.
- **Redesigning a drawn screen** → the user's drawing is the starting point; record it, add what the PRD needs, raise a CR for real conflicts.
- **States only in prose** → an edge case that changes the screen is a row in `## States`, or Figma never draws it.
- **Copy left to the wireframe** → every string is decided here, including errors and accessibility labels.
- **Free/Plus left implicit** → each block says what a free user sees; the lock is designed, not discovered during coding.
- **Direction drift across files** → screen 9 quietly stops following the motifs screen 1 used. Re-read the Direction brief before every file; the Direction check is not a formality.
- **Shrunken phone screens on other surfaces**: a widget or watch screen that copies the phone screen's blocks. Pick the one thing worth a glance and hand off the rest to the app.
- **Undeclared surfaces**: planning a widget or a share extension the PRD did not declare in `targets:` → write a CR instead.
- **Ordering other surfaces in between**: a widget SCR ordered before the phone main screens. Phone screens first, then other surfaces.
- **Renumbering to fix the order** → IDs never change; move the row's `Order` instead.
