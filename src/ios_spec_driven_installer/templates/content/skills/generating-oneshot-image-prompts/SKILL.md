---
name: generating-oneshot-image-prompts
description: Generates production-ready, one-shot AI image prompts optimized for 1:1, 3:4, 4:3, 16:9, and 9:16 aspect ratios. Use when the user asks to write an image prompt, create visual art/photography prompts, design marketing visuals, or optimize prompts for Midjourney, Flux, DALL-E, Stable Diffusion, or Imagen. Do NOT trigger on CSS layout, front-end image resizing, or Python image processing code requests.
---

# Purpose
Transform brief user concepts into **One-Shot Image Generation Prompts** with high visual precision and strict spatial composition tailored to five standard aspect ratios (`1:1`, `3:4`, `4:3`, `16:9`, `9:16`). Ensure the image generator produces the exact intended framing on the first run without requiring iterative fixing.

# Gotchas
1. **Aspect Ratio Blindness:** Never simply append `--ar 16:9` or `--ar 9:16` at the end of a prompt without adjusting the spatial composition phrasing. Failing to adapt the camera framing causes cropped heads in widescreen (`16:9`) or awkward empty headroom in vertical (`9:16`) formats.
2. **Keyword Soup:** Eliminate filler buzzwords (*"8k, ultra HD, masterpiece, best quality, trending on ArtStation, hyper-realistic"*). Modern diffusion and transformer models (Flux, Midjourney v6+, Imagen 3) respond to physical optical specifications (lens focal length, aperture, surface micro-textures, lighting direction), not vague superlatives.
3. **Flat Depth of Field:** Always specify foreground, mid-ground, and background separation so the subject does not blend into a flat backdrop.
4. **Inline Negative Phrasing:** Never write negative constraints like *"no text, no blur, no extra limbs"* inside the main positive prompt, as models attend to the nouns and accidentally render them. Convert inline negatives into affirmative physical states (*"clean unbranded surface, tack-sharp focus"*) and place exclusions in the dedicated Negative Prompt block.

# Inputs
- **Core Subject:** The main entity, scene, or product requested by the user.
- **Target Aspect Ratio:** One or more of `1:1`, `3:4`, `4:3`, `16:9`, `9:16` (Default to `1:1` primary + quick variants for all other four ratios if unspecified).
- **Visual Style (Optional):** Default to *Cinematic Editorial Photography* for realistic subjects or *High-End Digital Concept Art* for illustrative subjects when not specified.

# Procedure

## Step 1: Apply Aspect Ratio Composition Rules
Select and inject the exact spatial framing directives corresponding to the target aspect ratio:

| Aspect Ratio | Spatial Geometry | Mandatory Composition & Framing Directives |
| :--- | :--- | :--- |
| **`1:1`** (Square) | Central equilibrium, direct focus | `Centered composition`, `symmetrical framing`, `tight medium shot`, `radial balance`, `clean negative space around the perimeter`. |
| **`3:4`** (Classic Vertical) | Editorial portrait, product showcase | `Vertical portrait framing`, `rule of thirds`, `three-quarter body or vertical studio shot`, `shallow depth of field`, `layered foreground-to-background`. |
| **`4:3`** (Classic Horizontal) | Documentary, street & lifestyle scene | `Classic horizontal framing`, `environmental portrait`, `balanced mid-ground subject`, `natural documentary perspective`, `35mm lens field of view`. |
| **`16:9`** (Widescreen) | Cinematic panorama, hero banner | `Cinematic widescreen panorama`, `off-center subject placement (rule of thirds)`, `expansive horizontal environment`, `horizontal leading lines`, `anamorphic wide-angle lens feel`. |
| **`9:16`** (Tall Vertical) | Mobile story, poster, towering scale | `Tall vertical composition`, `strong vertical leading lines`, `low-angle or high-angle perspective`, `full-body framing with generous headroom and foreground depth`. |

## Step 2: Assemble the 6-Layer One-Shot Formula
Construct the prompt as a cohesive English paragraph ordered strictly from highest to lowest token priority:

> **`[1. Medium & Style]` + `[2. Subject & Micro-Details]` + `[3. Action & Pose]` + `[4. Aspect-Ratio Composition & Camera]` + `[5. Environment & Depth]` + `[6. Lighting, Color & Atmosphere]`**

1. **Layer 1 (Medium & Style):** Define the artistic or photographic medium upfront (e.g., *Commercial studio product photography*, *Editorial fashion portrait*, *3D isometric render in Octane*).
2. **Layer 2 (Subject & Micro-Details):** Specify tactile surface textures and physical imperfections (e.g., *condensation droplets on matte aluminum*, *fine skin pores*, *weathered brushed brass*).
3. **Layer 3 (Action & Pose):** Define dynamic movement or posture to prevent stiff generation (e.g., *captured mid-stride*, *glancing over the shoulder*, *suspended in mid-air*).
4. **Layer 4 (Aspect-Ratio Composition & Camera):** Insert the spatial directives from **Step 1** paired with matching optical gear (e.g., *Shot on 85mm f/1.4 lens* for `3:4` portraits; *24mm f/2.8 wide-angle lens* for `16:9` landscapes).
5. **Layer 5 (Environment & Depth):** Establish foreground elements, mid-ground context, and background bokeh (e.g., *soft out-of-focus foliage in the foreground, misty Brutalist concrete courtyard in the background*).
6. **Layer 6 (Lighting, Color & Atmosphere):** Specify light source direction, quality, and color grading (e.g., *warm golden-hour rim lighting, soft diffused key light, volumetric haze, muted Kodachrome color palette*).

## Step 3: Handle Typography (If Requested)
If the user requests text inside the image:
- Enclose the exact string in double quotes: `featuring the exact text "YOUR TEXT"`.
- Specify font style, material, and placement relative to the aspect ratio's negative space (e.g., *bold minimalist sans-serif typography cleanly integrated into the upper negative space of the 9:16 vertical frame*).

## Step 4: Validation Loop
Verify the drafted prompt against this checklist before outputting. If any check fails, revise the prompt immediately:
- [ ] Does Layer 4 explicitly include spatial framing keywords matching the target aspect ratio (`1:1`, `3:4`, `4:3`, `16:9`, or `9:16`)?
- [ ] Are all junk buzzwords (*8k, masterpiece, best quality*) removed and replaced with optical/physical descriptors?
- [ ] Are negative constraints isolated into the Negative Prompt block rather than mixed into the main prompt?
- [ ] Is the main prompt written in fluent, descriptive English?

# Output Format
Always return the final response using this exact template:

### 🎯 Primary One-Shot Prompt (`[Selected Aspect Ratio]`)
```text
[Complete 6-Layer English Prompt + --ar X:Y parameter at the end]