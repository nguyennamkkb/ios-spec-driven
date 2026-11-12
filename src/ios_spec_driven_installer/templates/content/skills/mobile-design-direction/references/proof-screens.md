# Proof screens

How step 2 tests the direction before the user approves it. Until the direction carries real screens, it is only words and variables. So three key screens are drawn with **nothing but the draft system** (the draft variables and styles of `figma-read.md` section 4, the Imagery palette) and real PRD content, before the user confirms the foundations and components. Whatever breaks is fixed **in the draft**, while that costs one variable instead of twenty screens.

Tools: the `figma-agent-tools` skill (tool mechanics, `gemini-image-mcp`), the `figma-ui-flow` skill (build loop and quality bar), `asset-generator` (images: Part A prompts, Part B cut-out), `mobile-ui-master` (review). Names follow conventions 13.3 and 13.6.

## 1. Choose the three

Inputs come only from the PRD and the Figma file: the `F` list, the `PER` moments of use, PRD §8 and whether a paid plan is sold. Step 3 has not run yet, so a proof screen has a name but **no `SCR` ID**.

| Role | What it proves | Usually |
|---|---|---|
| **Daily anchor** | hierarchy, type scale, density, the structural signature | the screen the main `PER` returns to most: home, today, overview |
| **Core action** | controls and their states, hit targets, the interaction signature, motion and haptics | the action step of the PRD core loop, the aha moment |
| **Emotional peak** | the imagery style and palette, the visual signature, the brand spirit; the paid lock when the PRD sells a plan | the first-value moment, a success or milestone, or the paywall |

- Pick from MVP `Must` features. Prefer screens the user has **not** drawn, because a drawn screen already proves itself. When the user has drawn one role already, take the next most-used screen and say why. When the source was a reference file — nothing of the product drawn yet — all three are new: they are the only proof that the borrowed system works on this product, so every borrowed value has to be visible on at least one of them.
- Map every `DD` to at least one of the three, and every signature of the Identity Statement to one of them, **before drawing**. A `DD` that fits none of them is a sign it is not a product-wide principle; raise it with the user.
- Give each screen a one-to-three-word Title Case name that the step 3 inventory can keep (`Today`, `Check-in`, `First Insight`).
- Present the trio in one message (name, role, `F` / `PER`, `DD`s and signature it proves, image need) and **stop** for the user to confirm or swap.

## 2. Content before pixels

For each screen, settle these in the conversation, not in the spec, before drawing:

- the goal in one sentence with a number ("log a mood in ≤ 3 taps");
- **First Glance**: the one thing that must win attention in a one-second look;
- **real content** from the PRD: realistic names, numbers and dates, the PRD §8 words, and the longest realistic value. No lorem ipsum, and no features the PRD does not hold. A feature the screen seems to need but the PRD lacks is a `CR` (conventions 10.2), never drawn;
- the regions in order of value, and the component candidate that builds each one. A block the proof needs that the drawn screens lack becomes a new candidate, shown to the user at the confirmation;
- the image need: none, or a role with the one-line meaning it carries (`mobile-app-imagery` `surfaces.md`).

## 3. Assets

Generate an image only where it carries meaning for the screen's job. Geometry (rings, bars, dots, charts), icons (`system-icons`) and loading states are drawn natively, never generated.

| Kind | Example | Chain |
|---|---|---|
| **Scene** that fills its slot | onboarding hero, empty-state scene, header art | `asset-generator` Part A Series mode: the style block from `### Imagery palette`, palette hex only, a solid `Ground` hex background, stated coverage, the negative block → `gemini-image-mcp` `image_generate` with the slot's aspect |
| **Cut-out subject** laid over native UI | mascot, sticker, object, badge | `asset-generator` Part B steps 1–6: subject in palette hex on a chroma key → `image_generate` → `scripts/remove_bg.py` → look at `_preview.png` |

- **Style anchor first.** Generate one image, show it to the user and get it confirmed before generating the others. Later images pass it as `refImagePath`. It stays the style reference for every asset in step 4 (conventions 15).
- Save files under `<project>/generated-images/proof/<screen>-<role>.png`. Skip `asset-generator` Part B step 7: in step 2 nothing goes into a spec asset list. The images become `AST` entries with `Source: figma <node id>` in step 4.
- Check scenes with `python3 {{IDE_CONFIG_DIR}}skills/mobile-app-imagery/scripts/measure_coverage.py <file> --ground <Ground hex>` (add `--bleed` for full-bleed art), and check every image by eye for letter-like marks, hands and clipped edges. Allow one retry per image; if it still fails, show the user.
- Place an image with `render_tree` `{type: "image", src: "/abs/path.png", scaleMode: "FILL"}` (absolute path). Text, chips and buttons over an image stay native layers, never painted in.

## 4. Draw

Use the `figma-ui-flow` build loop for each screen (New build: layout → fill → lock), one screen finished before the next:

- Page `06 · Explore (WIP)` — the proof is a draft until the user confirms it (`figma-ui-flow` rule 8) — section `Direction proof`, frames `Proof · <Name> · Default[ · <Dark|Light>]` (conventions 13.3). Start each frame from `figma-ui-flow` `assets/frames/mobile.render-tree.json` (size and safe areas: `file-standards.md` §4).
- Build only from the draft variables and styles. A repeated block is a plain frame bound to them; it becomes a component set once the user confirms (`figma-read.md` section 6). Build in the first value of `appearances:`; the second, when declared, is a copy with the variable mode switched, never a repaint.
- On the screen with the most text, check the largest accessibility size on a temporary clone of `Default` (section 5), then delete it: no `Largest Text` frame is kept (conventions 3.2).
- Images from section 3, copy from section 2, verbatim.

## 5. Review — the quality bar

Every screen must pass all of these:

| Check | Tool | Pass when |
|---|---|---|
| Build | the `figma-ui-flow` Definition of Done (`references/build-loop.md` §9): `audit_design`, `get_node`, `stress_test` | every DoD line holds; the values equal the draft variables |
| Largest text (temporary) | `clone_node` Default → largest `text-scaling` → `stress_test` + `screenshot` → fix in the variable, style or block → `delete_nodes` the clone and the `Stress / …` section | the screen reflows without clipping; the result is in the Review column; no clone or stress section is left on the page |
| Look | `screenshot` → `mobile-ui-master` `mode=review target=highfi` with the DDs, signatures, anti-goals and interaction rules | no BLOCKER or HIGH finding |
| Direction | the scorecard below | every line answered yes, with a node id |

**Direction scorecard** (per screen):

1. **First Glance**: in a one-second look at the screenshot, the intended thing wins.
2. Each `DD` mapped to this screen is visible; name the node.
3. The signature mapped to this screen is visible.
4. Every anti-goal holds, counted ("1 accent colour in this view").
5. **Logo-hidden test**: next to the competitors named in `## 2`, a user could tell this screen apart; name what differs.
6. **Brand spirit**: each quality reads and its "not" does not ("calm — not dull").
7. Every declared appearance reads; contrast passes in each.
8. Every tappable element is ≥ 44 px and tappable text follows the interaction rule.
9. Imagery: palette hex only, the ground matches the screen behind it, the art fills its slot, no text inside the image.

## 6. Fix the system, not the frame

- A finding that comes from the system goes back to its source: a variable, a text style, a repeated block or a `DD` sentence. Change it in Figma and in the spec; bound frames update themselves.
- Only a finding local to one screen (a word, the order of two blocks) is fixed in the frame.
- A change to what the user already confirmed (the Imagery palette, the style anchor) is **asked first**. Changes to the draft foundations are made freely and listed for the confirmation.
- Stop after at most three rounds. A finding still open goes to the user with the options.
- The proof is worth what it changed. Record each system change ("`space.l` 24 → 32: groups merged on Today") in the proof table and in `## Changelog`. Patterns the proof shows to be wrong go to `### Rejected patterns`, and missing states go to `00-figma-todo.md`.

## 7. Record and present

Under `## 2. Visual positioning`, add:

```markdown
### Direction proof

| Screen | Role | Serves | Proves | Light | Dark | Review |
|---|---|---|---|---|---|---|
| Today | daily anchor | F-01, PER-01 | DD-01, DD-03 · structural signature | 40:12 | 40:13 | pass · changed space.l 24 → 32 |
```

The table holds names, IDs, node ids and results, **never a layout description**. The direction stays product-wide. The node ids stay valid when the system is locked: binding and swapping in instances keep the frames.

At the confirmation (`figma-read.md` section 5) and again in the end-of-step message, show the three screens side by side in every declared appearance (`select_nodes` plus screenshots), the scorecard per screen, what the proof changed, and the style anchor image.

## 8. Hand-over

- **Step 3** (`mobile-screens`) treats the approved proof frames as drawn screens: each one is the starting point of its screen file and keeps its name unless the user renames it.
- **Step 4** (`mobile-wireframe` 4b) moves each proof frame to `05 · Screens & Flows`, into its `SCR-NN · <Name>` section, and renames it to the standard frame name, where it becomes `Default`. It records the placed art as an `AST` with `Source: figma <node id>`.
