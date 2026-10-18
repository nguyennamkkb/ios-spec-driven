---
name: generating-oneshot-image-prompts
description: Generates production-ready, one-shot AI image prompts optimized for 1:1, 3:4, 4:3, 2:3, 3:2, 16:9, 9:16 and full-screen iPhone 9:19.5 aspect ratios, plus a Series mode that keeps a whole app's image set consistent (style anchor, fixed style block, confirmed hex palette) and records exact iOS sizes (pt, @2x/@3x px), safe zones and placement for each asset. Use when the user asks to write an image prompt, plan onboarding or in-app illustrations, fill an image asset list (_assets.md), create visual art/photography prompts, design marketing visuals, or optimize prompts for Midjourney, Flux, DALL-E, Stable Diffusion, or Imagen. Do NOT trigger on CSS layout, front-end image resizing, or Python image processing code requests.
---

# Purpose
Transform brief user concepts into **One-Shot Image Generation Prompts** with strict medium consistency, exact color control, and tailored spatial composition across the standard aspect ratios (`1:1`, `3:4`, `4:3`, `2:3`, `3:2`, `16:9`, `9:16`, and the full-screen iPhone ratio `9:19.5`). Ensure the image generator produces the exact intended framing and style on the first run without token contradiction.

# Gotchas
1. **Medium Cross-Contamination (CRITICAL):** Never mix 3D/photographic tokens (*lens focal length, f-stop aperture, shallow depth of field, foreground-to-background layering, realistic surface patina/grain, screen glow, environmental portrait, documentary perspective*) into a **2D Flat Vector / UI Illustration** prompt. Doing so breaks flat rendering and causes unwanted 3D shading or photorealistic artifacts.
2. **Aspect Ratio Blindness:** Never simply append `--ar 16:9` or `--ar 9:16` without adjusting spatial composition phrasing. Always use the medium-appropriate framing directives from Step 2.
3. **Inline Negative Phrasing (Zero-"No" Rule):** Never write negative words (*"no", "not", "without", "nothing", "never", "empty of"*) inside the main positive prompt (e.g., never write *"no gradient, no horizon line, nothing placed"*). Diffusion and transformer models attend to the negated nouns and render them anyway. Express all constraints as affirmative states (*"solid uniform flat fill, seamless background"*) and isolate all exclusions inside the Negative Prompt block.
4. **UI Context Leakage:** When generating illustrations or assets meant to be placed inside a mobile or web app, NEVER mention `"mobile app screen"`, `"UI background"`, or `"website layout"` inside the prompt unless an actual device mockup frame is desired. Models will hallucinate phone bezels, status bars, and buttons. Describe only the visual canvas itself.
5. **Color Drift & Abstract Prose:**
   - Never rely solely on vague color names (*"warm cream", "near-black"*) when assets must share a consistent palette or match a UI background. Always pair semantic color descriptions with explicit Hex codes (e.g., `solid uniform warm cream background #FAF6F0`, `charcoal black ink #1A1918`).
   - Eliminate abstract emotional adjectives (*"trustworthy, even-handed, quiet, deliberate"*) and filler buzzwords (*"8k, masterpiece, best quality, trending on ArtStation"*). Every token must describe a visible physical or geometric property.

# Inputs
- **Core Subject:** The main entity, scene, or graphic concept requested by the user.
- **Medium Mode:**
  - **Mode A (Photography / 3D / Cinematic):** Realistic photography, studio still-life, macro, or 3D renders.
  - **Mode B (2D Flat Vector / UI Spot Illustration):** Flat vector graphics, minimalist icons, spot illustrations, and editorial line art.
- **Target Aspect Ratio:** `1:1`, `3:4`, `4:3`, `2:3`, `3:2`, `16:9`, `9:16` or `9:19.5` (Default to `1:1` primary + quick variants if unspecified). For an app asset, the ratio comes from its placement (`references/ios-asset-sizing.md` §3).
- **Color Palette / Hex Tokens (Optional):** Specific Hex codes for background, primary ink/stroke, and accent colors (Default to natural palette for Mode A, or specify cohesive Hex tokens if part of a multi-asset series).

# Procedure

## Step 1: Select the Medium Track
Determine whether the target image belongs to **Mode A (Photography / 3D)** or **Mode B (2D Flat Vector / Illustration)**. All subsequent layers MUST strictly follow the selected track.
- *Engineering Flag:* If the requested asset is purely basic geometric primitives (e.g., a blank rounded rectangle border or an exact $N \times M$ mathematical grid with zero organic illustration), include a brief note recommending native code/Figma rendering alongside the AI prompt.

## Step 2: Apply Aspect Ratio Composition Rules (Medium-Specific)
Select and inject the spatial framing directives matching BOTH the target aspect ratio and the selected Medium Mode:

| Aspect Ratio | Mode A: Photography / 3D Directives | Mode B: 2D Flat Vector / UI Illustration Directives |
| :--- | :--- | :--- |
| **`1:1`** (Square) | `Centered symmetrical composition`, `tight medium or macro shot`, `radial balance`, `clean perimeter negative space`, `shot on 50mm f/4 lens`. | `Centered 2D composition`, `symmetrical geometric balance`, `single focal graphic centered in frame`, `generous uniform negative space around the perimeter`. |
| **`3:4`** (Vertical) | `Vertical portrait framing`, `rule of thirds placement`, `shallow depth of field`, `layered foreground-to-background separation`, `shot on 85mm f/2 lens`. | `Vertical 3:4 layout`, `upper-third or centered vertical graphic alignment`, `clean flat 2D hierarchy`, `generous top and bottom margins`. |
| **`4:3`** (Horizontal) | `Classic horizontal framing`, `balanced mid-ground subject`, `natural studio or documentary perspective`, `shot on 35mm lens`. | `Horizontal 4:3 layout`, `balanced side-by-side or centered 2D graphic arrangement`, `wide even left-and-right margins`, `strictly flat orthographic 2D plane`. |
| **`16:9`** (Widescreen) | `Cinematic widescreen framing`, `off-center rule of thirds subject`, `expansive horizontal environment`, `horizontal leading lines`, `24mm wide-angle lens`. | `Widescreen 16:9 horizontal composition`, `asymmetric rule-of-thirds 2D layout`, `clean horizontal flow with expansive negative space`. |
| **`2:3`** (Tall portrait) | `Portrait framing with headroom`, `subject in the upper middle`, `50mm lens`. | `Vertical 2:3 layout`, `subject in the upper middle`, `empty flat lower third`. |
| **`3:2`** (Wide inset) | `Horizontal 3:2 framing`, `balanced mid-ground subject`, `35mm lens`. | `Horizontal 3:2 layout`, `single centred 2D subject`, `even side margins`. |
| **`9:19.5`** (Full-screen iPhone) | `Full-height vertical composition`, `subject in the central band`, `quiet top and bottom edges`, `35mm lens`. | `Full-height 9:19.5 vertical composition`, `subject in the central band`, `top edge and lower third left as empty flat ground`. |
| **`9:16`** (Tall Vertical) | `Tall vertical composition`, `strong vertical leading lines`, `full-body or vertical studio framing with generous headroom and foreground depth`. | `Tall 9:16 vertical composition`, `vertically stacked 2D geometric arrangement`, `generous upper and lower negative space for UI overlay`. |

## Step 3: Assemble the 5-Layer One-Shot Formula
Construct the prompt as a single cohesive, affirmative English paragraph ordered from highest to lowest token priority:

> **`[1. Medium & Canvas]` + `[2. Subject & Geometry/Details]` + `[3. State & Arrangement]` + `[4. Aspect-Ratio Framing]` + `[5. Color Palette & Lighting/Fill]`**

### Track A: Photography / 3D Formula
1. **Layer 1 (Medium & Canvas):** Define the exact photographic style (e.g., *Overhead flat lay studio macro photography*, *Restrained studio still-life photograph*).
2. **Layer 2 (Subject & Micro-Details):** Specify physical materials and tactile textures (e.g., *blank handmade cotton paper sheet with subtle laid-paper grain and soft deckle edges*).
3. **Layer 3 (State & Arrangement):** Describe physical placement and stillness or motion (e.g., *resting flat with a clean vertical gap between the journal and envelope*).
4. **Layer 4 (Aspect-Ratio Framing & Optics):** Insert **Mode A** directives from Step 2 (including focal length and depth of field).
5. **Layer 5 (Lighting & Color Palette):** Specify light direction, shadow softness, and tonal palette with Hex anchors if required (e.g., *soft diffused top-left studio daylight, monochromatic warm cream palette #FAF6F0 with gentle natural edge falloff*).

### Track B: 2D Flat Vector / UI Illustration Formula
1. **Layer 1 (Medium & Canvas):** Define the 2D graphic medium and solid background color with Hex code (e.g., *Minimalist 2D flat vector spot illustration on a solid uniform warm cream background #FAF6F0*).
2. **Layer 2 (Subject & Crisp Geometry):** Describe simplified 2D shapes, line weights, and crisp vector edges without 3D textures (e.g., *a single small vintage bell in flat muted ochre brass #C5A059 with a clean charcoal black #1A1918 clapper line and one single thin curved sound-wave arc above*).
3. **Layer 3 (State & Arrangement):** Specify 2D alignment, spacing, and proportions (e.g., *perfectly centered and upright with crisp geometric precision*).
4. **Layer 4 (Aspect-Ratio Framing):** Insert **Mode B** directives from Step 2 (strictly 2D layout and margin geometry — NO camera lenses or depth-of-field terms).
5. **Layer 5 (Color & Fill Rules):** State exact Hex color assignments and affirmative flat-fill rules (e.g., *strictly two-tone palette using warm cream #FAF6F0 and charcoal black #1A1918, uniform flat unshaded solid fills throughout with crisp vector edges*).

## Step 4: Handle Typography (If Requested)
- If text is required: Enclose the exact string in double quotes (`featuring the exact text "YOUR TEXT"`) and specify font style, color Hex, and placement.
- If text must NOT appear: Do not mention text in the positive prompt; place `text, letters, numbers, typography, watermark, signature` in the Negative Prompt block.

## Step 5: Validation Loop
Verify the drafted prompt against this checklist before outputting. Revise immediately if any check fails:
- [ ] **Zero Medium Contamination:** If Mode B (2D Vector), are all camera lenses (`35mm`, `50mm`), depth terms (`foreground-to-background`, `shallow depth of field`, `environmental portrait`), lighting glow, and realistic aging textures (`patina`, `grain`) completely absent?
- [ ] **Zero Inline Negatives:** Is the positive prompt 100% free of words like `"no"`, `"not"`, `"without"`, `"nothing"`, `"unrung"`, or `"empty of"`?
- [ ] **Zero UI Context Leakage:** Are phrases like `"mobile app screen"` or `"app background"` removed from the positive prompt?
- [ ] **Explicit Color Anchors:** Are semantic color names paired with consistent Hex codes (e.g., `#FAF6F0`, `#1A1918`) when consistency across assets is required?
- [ ] **Zero Abstract Filler:** Are non-visual emotional words (*"trustworthy, quiet, deliberate"*) and junk buzzwords (*"8k, masterpiece"*) stripped out?

# Series mode (app asset sets)

Use when the request is a set of images for one app (onboarding heroes, empty states, success moments) or an `_assets.md` file in an `ios-*` spec. Read `references/ios-asset-sizing.md` and `references/series-consistency.md` first.

1. **Style anchor** — write `## Style anchor` once: medium (one for the whole set), the fixed style block, the palette (hex values only from the design direction's `### Imagery palette`, user-confirmed), the character sheet if any, the anchor asset and the generator plus the reference feature it uses.
2. **Per asset** — for each `AST-NN`, from its role and placement:
   - `Aspect` and `Size`: pt at the reference device (402 × 874 pt) or the slot width, plus @2x/@3x px and the generation size (`ios-asset-sizing.md` §3, §5).
   - `Safe-zone`: where the subject sits and which zone stays empty for text and controls.
   - Copy-ready boxes: write the prompt, dark prompt and negative as fenced blocks labelled ```` ```prompt ````, ```` ```prompt-dark ```` and ```` ```negative ```` under the asset's fields (see the `_assets.md` template). A box holds only the text the user pastes into the generator — no labels, sizes or `--ar` flags; those come from `Aspect:` and `Size:`.
   - Prompt box: the style block verbatim + subject (pictorial nouns) + arrangement + composition by geometry for that aspect + palette hex — self-contained and affirmative (UI and text are excluded through the Negative field, never with "no …" inside the prompt — Gotcha 3). Every colour is a palette hex value, and the background is a solid palette `Ground` hex so the image sits on the screen without a seam. Never write "transparent", "transparency", "alpha" or "checkerboard" in a box — models paint a checkerboard; transparency is a generator setting noted in `## How to use` (`series-consistency.md` §1.5).
   - Negative box: text, letters, numbers, logos, watermark, UI, device frame, plus anything the style block excludes.
   - `Alt`: what the image shows for VoiceOver, or `decorative`.
   - `Variants`: light/dark when the ground clashes with the other appearance; a dark variant gets its own ```` ```prompt-dark ```` box on the palette `Dark ground` hex; `Production: prompt-ready`.
3. **Validate the set** — every prompt carries the same style block and only palette hex values; no image depends on baked-in text; full-bleed subjects survive a 390–440 pt crop.

# Output Format
Always return the final response using this exact template:

### Primary One-Shot Prompt (`[Selected Aspect Ratio]` — `[Mode A: Photography | Mode B: 2D Flat Vector]`)
```text
[Complete 5-Layer Affirmative English Prompt] --ar [X:Y]
```

### Negative Prompt
```text
[Comma-separated exclusions only — every "no/without" idea from the request lives here, never in the positive prompt]
```

### Aspect-Ratio Variants (only when the user did not fix one ratio)
For each other requested ratio, repeat the prompt with Layer 4 swapped for that ratio's directives from Step 2 (same medium track, same Hex anchors):
```text
[Variant prompt] --ar [X:Y]
```

### Notes
- Engineering flag from Step 1, when it applies (render natively instead of generating).
- Validation checklist from Step 5: all items passed.