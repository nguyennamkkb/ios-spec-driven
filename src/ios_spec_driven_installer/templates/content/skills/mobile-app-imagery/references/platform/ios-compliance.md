# Compliance for app imagery

Rules that decide what may be in a picture and where. Apple's documents change; lines marked *verify* come from secondary sources or were not confirmed against the current official page.

## 1. Platform (`platform-guidelines`)

- **Launch screen** — not a splash, not an ad, no text (it is not localised), close to the first screen, static (`platform-guidelines` *Launching*).
- **No text in images** — text in pictures cannot be localised, scaled with `text-scaling` or read by `screen-reader` (WCAG 1.4.5). The only exception is a share card the app renders at export time.
- **Accessibility** — meaningful images get an accessibility label; decorative images are hidden (`Image(decorative:)`, `.accessibilityHidden(true)`); meaning never depends on the image alone; motion has a `reduced-motion` fallback.
- **Assets** — @2x/@3x raster from an at-least-@3x source, sRGB (P3 only when the palette needs it), PNG for flat art and alpha, HEIC/JPEG for photographs, PDF/SVG for vector marks (`ios-asset-sizing.md`).
- **Widgets** — art goes through `containerBackground`; tinted and clear modes can remove it, so content must work without it.

## 2. Paid surfaces (App Review 3.1.1, 3.1.2)

- Price, billing period, trial length and what happens after the trial are clear, accurate and native (StoreKit product data at runtime) — never painted in an image and never smaller or lower-contrast than the CTA.
- The paywall art never pushes price or terms below the fold; restore and close are visible.
- No fake urgency, fake discounts or invented social proof in art or copy.

## 3. store listing art

- **Promoted In-App Purchase / win-back image** — JPG or PNG (store listing Connect help); 1024 × 1024 px recommended (third-party, *verify*); not a duplicate of the app icon (reported rejections under 2.3.2); text, if any, readable.
- **Screenshots** — show the app in use; generated backgrounds frame the real screens, they never replace them (Guideline 2.3.3, *verify* wording).

## 4. Privacy

- Notification attachments, widgets, `ongoing-activity` surfaces and share cards can be seen by others: never put the user's private data (moods, health values, names) into an image there unless the user chose to share it.
- People in generated imagery are fictional; never generate a likeness of a real person or imply endorsement.

## 5. Generated-image rights

- Check the generator's terms for commercial store listing use before shipping (Gemini outputs carry a SynthID watermark; FLUX [dev] weights are non-commercial — see the prompt skill's `series-consistency.md` §3).
- Keep the prompt, generator, date and anchor image for every shipped asset so it can be regenerated.
