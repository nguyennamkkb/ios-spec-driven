# iOS asset sizing and placement

How to turn an image slot into exact sizes, crops and files. Per-surface sizes are in `surfaces.md`; this file holds the device facts and the placement mechanics. Sources (read 2026-10-18): Apple `platform-guidelines` *Images*, *Layout*, *Dark Mode*, *Accessibility*, *Launching*; Apple phone compare page; useyourloaf.com for safe-area insets; WCAG 1.4.5. Device figures change every September — re-check the compare page before a release.

## 1. Points, pixels, scales

- Layout is in **points (pt)**; a point maps to 2 or 3 pixels depending on the screen. iOS uses **@2x and @3x** assets (`platform-guidelines` *Images*).
- Pixel size = point size × scale. Deliver `@2x` and `@3x` in the asset catalog; app thinning ships only the scale a device needs.
- Generate AI raster images at **at least the @3x pixel size**, then downscale to @2x. Never upscale a generated raster.
- Include a colour profile (sRGB unless the palette needs P3) with every image (`platform-guidelines` *Images*).

## 2. Current phone screens (portrait)

Pixels from Apple's compare page; points derived as pixels ÷ 3.

| Models | Pixels | Points |
|---|---|---|
| 16e, 17e, 14 | 1170 × 2532 | 390 × 844 |
| 16, 15, 15 Pro | 1179 × 2556 | 393 × 852 |
| 17, 17 Pro, 16 Pro | 1206 × 2622 | 402 × 874 |
| phone Air | 1260 × 2736 | 420 × 912 |
| 16 Plus, 15 Plus, 15 Pro Max | 1290 × 2796 | 430 × 932 |
| 17 Pro Max, 16 Pro Max | 1320 × 2868 | 440 × 956 |

**Reference device for specs:** 402 × 874 px. **Design range:** widths 390–440 px; heights 844–956 px. Screens are close to **9:19.5** in portrait.

Safe area (17 Pro, portrait, third-party measurement): about 62 px at the top (Dynamic Island) and 34 px at the bottom (home indicator). In SwiftUI, rely on the system safe area rather than these numbers; use them only to keep an image's subject clear.

## 3. Placement recipes

| Placement | Aspect to generate | Size to record in `_assets.md` | SwiftUI behaviour | Composition rules |
|---|---|---|---|---|
| **Full-bleed** (onboarding hero, background) | 9:19.5, or 2:3 when the subject needs more width | Reference 402 × 874 px → @2x 804 × 1748 px, @3x 1206 × 2622 px; generate at least 1320 × 2868 px to cover the largest phone | `.resizable().scaledToFill()` + `.clipped()`, extending under the bars ("scale it so that it fills the screen completely" — `platform-guidelines` *Layout*) | Subject in the central band, clear of the top ~62 px and bottom ~34 px; the text/CTA zone (usually the lower third) is a quiet, low-detail ground; the subject must survive cropping from 440 px down to 390 px width |
| **Inset** (hero in a content column, insight illustration) | 3:4, 4:3, 1:1 or 3:2 | Width = screen width − 2 × margin (e.g. 402 − 2 × 16 = 370 px → @3x 1110 px); height from the aspect | `.resizable().scaledToFit()` inside the column | Full subject visible; flat or transparent ground matching the page ground; no edge-to-edge detail that clashes with the margin |
| **Spot** (question icon, priming benefit, empty state) | 1:1 | A fixed size, e.g. 120 × 120 px → @2x 240 px, @3x 360 px | `.resizable().scaledToFit()` at a fixed frame | Transparent or exact page-ground background; the subject in action fills 80–90 % of the square with a thin even margin |
| **Background** (texture, ambient field) | match the container | The container's size at @3x | `scaledToFill` + clipped | Low contrast, no subject, never behind body text below 4.5:1 |

## 4. Formats and variants

- **PNG** for flat illustrations and anything with transparency; **HEIC or JPEG** for photographic images; **PDF or SVG** for flat vector artwork that must scale (`platform-guidelines` *Images*).
- **Dark Mode:** an `_assets.md` asset is one image: its ground is removed and its colours are chosen to read on both light and dark screens. The asset catalog can hold a dark variant (`platform-guidelines` *Dark Mode*), but add one only when the user asks for it.
- **No text in images** — it cannot be localised, resized with `text-scaling` or read by `screen-reader` (WCAG 1.4.5; `platform-guidelines` *Launching* notes launch-screen text "won't be localized"). Titles, numbers and labels are real text laid over the image's quiet zone.
- **Accessibility:** a meaningful image gets an accessibility label; a decorative one uses `Image(decorative:)` or `.accessibilityHidden(true)`.
- **App size:** bundle the onboarding images so the first run never waits for a download; prefer vector or palette PNG for flat art to keep the bundle small.

## 5. Spec line format (for `_assets.md`)

The line under each `## AST-NN · <name>` heading: aspect · size in pt with the @3x px · the screen it sits on. Export @2x by halving the @3x px; generate at or above the @3x px (full-bleed: at the largest device, then crop by `scaledToFill`).

```text
9:19.5 · 402 × 874 px (@3x 1206 × 2622 px) · SCR-01
1:1 · 120 px (@3x 360 px) · SCR-10
```

The safe zone (where the subject sits, which zone stays empty for text and controls) is written into the prompt as geometry, and named in the wireframe slot.
