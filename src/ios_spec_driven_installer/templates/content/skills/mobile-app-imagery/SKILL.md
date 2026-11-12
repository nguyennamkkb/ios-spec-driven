---
name: mobile-app-imagery
description: Plans and art-directs every image a mobile (iOS or Android) app shows — launch mark, onboarding heroes and choice tiles, paywall headers and IAP / premium upsell banners, store listing promoted-purchase art, empty / success / error states, milestone badges, home headers, feature cards, insight art, default avatars, widget backgrounds, notification attachments, share cards and store listing screenshot backgrounds. For each surface it decides whether a picture is needed at all, the concept and visual metaphor, the exact size and composition, which layers are generated and which are native SwiftUI, and how the result is checked (coverage, ground, text contrast), then hands the prompts to asset-generator. Use whenever the user needs a background, banner, illustration, hero, empty-state art, badge, widget art or any app image — "I need a background for the premium banner", "make the empty state less boring", "what images does my app need" — and from mobile-screens / mobile-wireframe whenever a screen has an image need.
---

# mobile-app-imagery — every picture earns its place

An app's images are not decoration added at the end: they are the moments where the product shows its personality — the first promise, the empty page that invites, the success that feels earned, the premium offer that feels worth it. This skill decides **where** pictures go, **what idea** each one carries and **how** it sits in the layout. Writing the prompt itself belongs to the `asset-generator` skill Part A.

Let `SKILL_DIR` be the directory holding this SKILL.md. Read only what the task needs:

| File | Read when |
|---|---|
| `references/surfaces.md` | always — the catalogue of surfaces with sizes, composition, native layers and traps |
| `references/creative-direction.md` | always — how to turn a message into a striking concept; the brand world; craft tests |
| `references/composition.md` | laying out a picture with text, cropping to a ratio the generator lacks, fades, contrast |
| `references/premium-recipes.md` | paywall, upsell banner, unlock card, store listing promotional art |
| `references/platform/<platform>-compliance.md` (only `ios-compliance.md` exists; for another platform raise a CR) | launch screen, paywall / IAP, store listing art, widgets, notifications, share cards |
| `references/platform/<platform>-asset-sizing.md` (only `ios-asset-sizing.md` exists) | turning a slot into pt, @2x/@3x px and a generation size |

## Inputs

- **The app's visual language.** In the `mobile-*` chain: `02-design-direction.md` — the imagery style (from the prompt skill's style library), the character sheet, the visual metaphors, the 2–3 imagery references and the confirmed `### Imagery palette`. Standalone: ask for the app, its audience, one screenshot or brand colour set, and the style they like; if none exists, propose one style from `asset-generator` `references/style-library.md` §2 and get a yes before drawing anything.
- **What each surface must say.** The screen's job (SCR goal or the user's request), the value words of the product (PRD §8 when present), and for paid surfaces exactly what the paid tier unlocks.

## Process

### 1. Surface plan

List every place a picture could appear for the request (one banner, one screen, or the whole app) using the codes in `surfaces.md`. For each, decide **picture, native or none**:
- Pure geometry (dots, rings, bars, progress, charts) and loading states are **native** — drawn natively with tokens, never generated.
- The product's own content (covers, photos, entries, the user's data) is **real**, not generated.
- A picture is justified only when it carries a meaning the text alone cannot: a promise, a feeling, a metaphor, a reward. Say that meaning in one line; no line, no picture.

### 2. Brand world

Before the first concept, fix the app's **world** from the design direction (`creative-direction.md` §2): the recurring character or mascot, its setting, 4–6 signature props and the light. Every surface draws from this world, so a banner, an empty state and a badge feel like scenes of one story rather than three stock images.

### 3. Concept per surface

For each picture surface, write **three concepts on different rungs of the metaphor ladder** (`creative-direction.md` §3: literal → object metaphor → scene → world moment), then pick one and say why it wins on clarity, surprise and fit. Name the surprise device it uses (§4). Reject anything on the cliché list (§5).

### 4. Composition

From the surface's row in `surfaces.md` and `composition.md`:
- the ratio and size at the reference device (spec line `<aspect> · <size> · SCR-NN`);
- the text zone and its contrast target, the subject zone, the coverage and which edges crop the art;
- **final-frame composition** when the slot is wider or taller than the generator allows (§2);
- the **native layers** laid over the picture — title, price, CTA, badge, chips, numbers, masks, animation — never painted in;
- the generated layers: one asset per independently placed picture (a composite slot has several).

### 5. Prompts

Invoke the `asset-generator` skill Part A in Series mode with: the style and its style block, the character sheet, the chosen concept, the composition and coverage, the palette hex and the `Ground`. It applies its taste gate. In the `mobile-*` chain each generated layer becomes an `AST` in `spec/04-wireframes/_assets.md`; the wireframe slot names the surface code (`surface: <code>`), the concept and the native layers.

### 6. Check the result (when images are generated)

Generate with the tool the user has (e.g. the `gemini-image-mcp` server, or the user's own generator), then check every file:

``bash
python3 SKILL_DIR/scripts/measure_coverage.py <image> --ground '<Ground hex>' --target <coverage %> \
  [--text-zone x,y,w,h --text-color '<hex>'] [--fit OUT.png] [--bleed]
``

- `--text-zone` takes fractions of the frame (e.g. `0,0,0.58,1` for a left text column) and fails below 4.5:1 for the worst pixel.
- `--fit` repairs an under-filled image on a solid ground; `--stage` restages solid-ground art into the final frame (banners and other ratios the generator lacks); `--bleed` is for full-bleed or edge-cut art.
- Then look at it at its real size on a phone-sized preview and run the craft tests in `creative-direction.md` §6 (silhouette, squint, thumbnail, three-second). Regenerate rather than accept a picture that only passes the script.

## Output

In the `mobile-*` chain: `AST` blocks in `_assets.md` (spec line, prompt, negative) and wireframe slots with `surface:`, concept, coverage, text zone, native layers and alt. Standalone, use this structure:

``markdown
# Imagery plan · <App>

## Brand world
<character · setting · props · light · palette roles>

## Surfaces
| Code | Screen / place | Picture? | Meaning in one line |

## <surface code> · <name>
Concepts: 1 <…> · 2 <…> · 3 <…> → chosen <n> because <…> · surprise: <device>
Spec: <aspect> · <size> · <screen>
Composition: text zone <…> (contrast ≥ 4.5:1) · subject <…> · coverage <…> · crop <…>
Native layers: <title, price from `in-app-purchase`, CTA, badge, …>
Prompt / negative: from asset-generator Part A
Check: <measure_coverage result, craft tests>
``

## Common traps

- **Decorating instead of saying something** — a picture with no one-line meaning; cut it or find the meaning.
- **Every surface designed alone** — a stock-photo banner beside a doodle empty state; draw from one brand world.
- **First idea wins** — the literal concept (a lock for premium, a magnifier for empty search); climb the ladder.
- **Text, prices or numbers painted into the art** — they cannot localise, scale or stay true; keep them native.
- **Composing for the generator's frame, not the slot's** — a 16:9 image cropped to a 5:2 banner loses its head and top; compose inside the final band.
- **Art in the text zone** — passes the eye on a large monitor, fails 4.5:1 on a phone; measure it.
- **Sensitive data on public surfaces** — a mood, a health value or a name in a notification image, widget or share card the user did not ask to share.
