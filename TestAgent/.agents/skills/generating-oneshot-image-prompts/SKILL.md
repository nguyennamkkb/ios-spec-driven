---
name: generating-oneshot-image-prompts
description: Generates ONE copy-paste-ready AI image prompt (any language in, English prompt out) for GPT Image, Gemini/Nano Banana, Midjourney, Flux or SD, including from style reference images. Use when the user asks to write an image prompt or describes an image they want. Do NOT trigger on CSS layout, front-end image resizing, or Python image processing code.
---

# Purpose
Turn a brief user concept (often Vietnamese), optionally with style reference images, into exactly ONE image prompt that can be pasted straight into the user's image tool and produce the intended image on the first run: right subject, right style, right framing, and the canvas used efficiently.

# Output contract (non-negotiable)
1. Exactly ONE code block containing the complete prompt. Nothing else inside it: no headings outside the prompt, no "Prompt:" label, no alternatives, no separate negative block.
2. Below the block, at most 2-3 short lines in the user's language: assumptions (tool, ratio, style, fill), one tweak tip, and for series work which part to keep fixed.
3. No variants unless the user explicitly asks.
4. Do not ask questions by default; infer. Ask ONE question only if a wrong guess makes the image useless (missing exact text to print, etc.).
5. When the user says the result is "too basic / not creative / not like the reference", change the STYLE layer substantially (technique, palette, concept), not just adjectives.

# Gotchas
1. **Aspect ratio blindness:** a ratio parameter alone is not enough; adapt composition wording to the ratio (Step 3).
2. **Shrinking subject:** words like "vignette", "spot illustration floating on white", "generous white space", "compact", "small scene", "minimal composition" make models shrink content to ~50-60% of the canvas. Never use them unless the user wants empty space. Always state fill explicitly (Step 4).
3. **Tool-specific syntax:** `--ar`, `--s`, `--no` work ONLY in Midjourney. Otherwise write `Aspect ratio: X:Y.` as a sentence.
4. **Keyword soup:** no filler (8k, masterpiece, best quality, trending on ArtStation, hyper-realistic). Use concrete physical/visual descriptors. For realism, the single word "photorealistic" works.
5. **Negatives depend on the tool:**
   - GPT Image / Gemini / Nano Banana / Ideogram: prefer affirmative states, then ONE short closing exclusion line inside the block ("No text, no logos, no watermark.").
   - Midjourney: `--no a, b`.
   - SD / Flux with a negative field: block stays affirmative; suggested negatives go in the note line.
6. **Wrong default style:** do not force cinematic photography onto UI illustrations, logos, infographics, icons or stickers.
7. **Camera gear is a look:** at most one lens hint, only for photographic looks.
8. **Generic = boring:** "friendly character with floating app cards" produces stock-looking art. Give the character a concrete identity (age vibe, hairstyle, outfit detail), a specific action, and one memorable visual idea.

# Step 1: Extract the need and fill defaults
Slots: PURPOSE/PLATFORM, SUBJECT, ACTION/POSE/GAZE, SETTING, STYLE/MEDIUM, STYLE REFERENCE (if any), COMPOSITION, FILL, LIGHTING/MOOD, COLOR (hex if given), TEXT IN IMAGE, RATIO, CONSTRAINTS, TOOL.

| Purpose | Default style | Ratio | Default fill |
|---|---|---|---|
| App onboarding / empty state / spot illustration | clean semi-flat vector, thin outlines + flat fills, limited palette, white bg | 1:1 (or 4:3 if the slot is wide) | 90-95% |
| Icon / sticker / logo | flat vector, simple silhouette | 1:1 | 85-90% (logo 70-80%, needs breathing room) |
| Product / e-commerce | commercial studio product photography | 1:1 | product 75-85%, full frame used by surface + backdrop |
| Facebook/Instagram feed | photorealistic or bold graphic | 4:5 | full bleed |
| Story / Reels / TikTok | bold, high contrast | 9:16 | full bleed, key content in central safe zone |
| YouTube thumbnail / web hero / slide | punchy photo or graphic | 16:9 | full bleed, subject 40-55% on one third |
| Poster / flyer | graphic layout or editorial photo | 3:4 | full bleed, reserved text zone stated |
| Infographic | clean flat design, every label listed | 3:4 | 90-95% |
| No purpose given | cinematic editorial photo (real subjects) / high-end concept art (fantasy) | 1:1 | full bleed |

Tool default: unknown = natural-language format (works in GPT Image, Gemini, Flux, Ideogram, Seedream).

# Step 2: Style reference images (when the user provides them)
Reference images can arrive two ways; handle both.

**A. Images shared with Claude in chat.** Analyze them and translate the style into text, because the image tool may never see them. Build a "Style DNA" covering:
- Medium & technique (semi-flat vector, gouache, 3D clay, isometric, line art...)
- Line work: outline presence, weight, color (e.g. thin dark-navy strokes, mixed with unoutlined shapes)
- Fills & shading: flat / soft gradient / grain / cel shading, highlight style
- Palette: 3-5 colors with approximate hex, plus the role of each (dominant, accent, background)
- Character design: proportions (small head, elongated limbs), face detail level, clothing simplicity
- Background treatment: pure white, blob shape, circle, gradient, scenery detail level
- Detail density & decorative motifs (dots, sparkles, dashed lines, tiny clouds)
- Composition & FILL: measure how much of the frame the artwork occupies in the reference and match it unless the user asked otherwise
- Mood

When several references are given, extract only the shared traits and state the palette choice explicitly if they differ.
Describe the style in generic terms; never name a brand, the app in the reference, or a living artist, and never copy the reference's logos, text or exact subject.

**B. The user will attach the reference in the image tool.** Still write the Style DNA in text (it makes the prompt robust), and add near the start:
`Use the attached image only as a style reference: match its line work, color palette, shading, character proportions and level of detail. Do not copy its subject, layout, text or logos.`
With multiple attachments: `Image 1: style reference. Image 2: character reference...` and say what each controls.
If it is unclear whether they will attach it, write the text-only version and mention in the note which line to add if they attach the image.

**Series consistency:** put the Style DNA in a fixed `Style:` paragraph that the user reuses verbatim for every screen; only the `Subject:` line changes. Say this in the note.

# Step 3: Aspect ratio composition rules
| Ratio | Geometry | Composition directives |
|---|---|---|
| **1:1** | Central equilibrium | centered composition, balanced radial arrangement, content spread toward all four sides |
| **4:5 / 3:4** | Editorial portrait, product showcase | vertical framing, rule of thirds, three-quarter body or vertical studio shot, layered foreground-to-background |
| **4:3** | Documentary, lifestyle, wide UI slot | classic horizontal framing, environmental scene, balanced mid-ground subject |
| **16:9** | Cinematic panorama, hero banner | widescreen, subject on a third, environment fills the rest (not blank), horizontal leading lines, copy area on the opposite side if needed |
| **9:16** | Mobile story, towering scale | tall vertical composition, vertical leading lines, low/high angle, full-body framing, essential content inside the central safe zone (top/bottom ~15%) |

# Step 4: Fill & margin control (always include)
Models follow percentages only loosely, so combine three anchors:
1. **Framing phrase:** "tightly zoomed-in, edge-to-edge composition" (or "full-bleed" for photos/posters).
2. **Percentage:** "the artwork fills about 90-95% of the canvas width and height, leaving only a thin margin of about 3-5%".
3. **Edge anchors:** name which elements touch which edges, e.g. "the top of the pin sits near the top edge, the feet near the bottom edge, buildings extend to the left and right edges". Add "No large empty areas anywhere in the frame."

- Background shape (blob/circle) should stretch almost to the edges or be slightly cropped by them.
- For reserved text areas (poster, banner): state the zone and size instead ("the left 35% is a calm, uncluttered area for headline text; the subject and scene fill the remaining 65%").
- For logos keep 70-80% with even padding, stated explicitly.
- Tweak tip for the note: if still too small, use "fills 95-98%, the background shape is slightly cropped by the edges".

# Step 5: Assemble the prompt (fluent English, priority order)
`[1 Medium & style + purpose] + [2 Subject & details] + [3 Action, pose, gaze] + [4 Composition, fill & camera] + [5 Environment & depth] + [6 Lighting, color, mood]`

1. First sentence = medium/style + purpose ("A clean semi-flat vector illustration for a mobile app onboarding screen..."). Never open with "Please generate".
2. Subject with concrete identity and textures/details.
3. Action and gaze; for people add body framing ("full body visible, feet included").
4. Step 3 + Step 4 directives (+ one lens hint only for photos).
5. Foreground / mid-ground / background layers (for flat UI art: background shape + small motifs).
6. Light, palette (hex if known), mood.

Use short labeled lines for complex prompts: `Style:` / `Subject:` / `Framing:` / `Text:` / final exclusions / `Aspect ratio:`. Labeled lines are mandatory when a style reference or series is involved. Midjourney: always one paragraph.

# Step 6: Typography (if requested)
- Exact string in double quotes, original language: `Text (exact, verbatim): "Cà phê muối - 29K"`; for Vietnamese add `with Vietnamese diacritics rendered correctly`; add `Render this text exactly once.`
- Font style, color, size, placement inside the reserved zone.
- Spell uncommon brand names letter by letter.
- UI illustrations (onboarding, empty states): default NO text; titles live in the app UI.
- Midjourney is weak at text: few words only, or suggest GPT Image / Nano Banana in the note.

# Step 7: Special modes
- **Editing an attached image:** "Change only X. Keep everything else exactly the same: face, identity, pose, background, lighting, framing, colors."
- **Same character across images:** fixed character block reused verbatim + "same character, do not redesign"; suggest attaching the first result as character reference.
- **Originality:** no copyrighted characters, real brands the user doesn't own, or real identifiable people in misleading/sexual contexts; offer an original alternative. Logos and mascots get "original, non-infringing design".

# Step 8: Tool formatting (end of block)
- **Unknown / GPT Image / Gemini / Flux / Ideogram:** final lines `No text, no letters, no logos, no watermark.` (adapt) then `Aspect ratio: X:Y.`
- **Midjourney V7:** one paragraph, parameters last, nothing after: `--ar X:Y --s N` (0-250 faithful, 300-1000 artistic) `[--no a, b] [--raw] [--sref URL if the user provides a hosted reference]`. No `::` multi-prompts.
- **SD / SDXL:** comma-separated descriptive phrases, subject first; negatives in the note line.

# Step 9: Validation loop (revise before output if any fails)
- [ ] Exactly one code block, pasteable as-is into the target tool?
- [ ] Style + purpose in the first sentence?
- [ ] Composition matches the ratio?
- [ ] Fill stated with all three anchors (framing phrase, %, edge anchors) and no shrinking words (Gotcha 2)?
- [ ] If references given: Style DNA covers technique, lines, fills, palette, proportions, background, density, fill; no brand/artist names; attach-line handled?
- [ ] Character/subject specific, not generic?
- [ ] Ratio syntax right for the tool; negatives handled per Gotcha 5?
- [ ] In-image text verbatim with placement, or explicitly no text?

# Output Format

```text
[Complete prompt formatted for the target tool]
```
[2-3 short lines in the user's language: assumptions, tweak tip, what to keep fixed for a series / line to add if attaching the reference]

# Example (style reference shared in chat: teal semi-flat onboarding illustrations)

```text
A clean semi-flat vector illustration for a mobile app onboarding screen.
Style: modern product onboarding art with crisp thin dark-navy outlines combined with flat color fills, minimal soft shading, no gradients or textures. Limited monochrome teal palette: deep teal #1F7A72, mint #A8E6CF, pale aqua #DFF5F0, charcoal #2B2D33 accents, on a pure white background. Slim stylized characters with small heads, elongated limbs and simple facial features. Light decorative motifs: tiny dots, small line-art clouds, dashed route lines.
Subject: a young woman with a messy bun, mint T-shirt and deep-teal trousers walks confidently while looking at her smartphone; a large teal location pin floats above her hand. Behind her, line-art city buildings and simple round trees with pale aqua fills sit on a large soft mint blob shape, with a dashed route curving across the ground.
Framing: tightly zoomed-in, edge-to-edge composition. The artwork fills about 90-95% of the canvas width and height with only a thin white margin of 3-5%. The mint blob stretches almost to all four edges; the top of the pin sits near the top edge, her feet near the bottom edge, buildings and trees extend to the left and right edges. No large empty areas anywhere in the frame.
Mood: calm, friendly, trustworthy, polished.
No text, no letters, no logos, no watermark.
Aspect ratio: 1:1.
```
Giữ nguyên dòng Style và Framing cho cả bộ, chỉ thay dòng Subject cho từng màn. Nếu đính kèm ảnh mẫu vào công cụ, thêm câu "Use the attached image only as a style reference..." ngay sau dòng đầu. Ảnh còn thụt thì tăng lên 95-98%.
