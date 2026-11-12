# Premium recipes

Pictures for the paid moments: paywall header, upsell banner, unlock card, store listing promotional art. "Premium" comes from light, depth and restraint — and from showing what the tier unlocks — never from crowns, diamonds or gold.

## 1. Principles

- **Show the outcome of paying.** The picture is what the user gets (the whole year visible, every evening lit, the full map open), climbed up the metaphor ladder (`creative-direction.md` §3).
- **Light carries value.** A glow, a warm bloom, rising specks, a lit object on a dark field read as precious; flat even light reads as free.
- **Calm text field.** The offer is text: eyebrow (tier name), title (outcome), one line (what is included), CTA (trial wording true to the `in-app-purchase` product). The field under it is even and ≥ 4.5:1.
- **One accent.** The palette's accent is the light; everything else is the dark or tonal field.
- **Native truth.** Price, period, trial length and terms come from `in-app-purchase` at runtime, never from the image (`platform/ios-compliance.md` §2).

## 2. Recipes

Each recipe is a direction for the prompt skill; the style block comes from the app's chosen style.

### B1 · Aurora field (abstract)

A deep field (charcoal or the darkest palette tone) with a broad bloom of the accent rising from one corner on the art side, thin translucent ribbons of light, a scatter of soft glowing specks, fine grain, gentle vignette; the text side stays even. Survives any crop; works in light and dark appearances; the safest premium banner.

### B2 · Lit object (metaphor)

One object from the brand world lit from within or by a single warm source on a dark field — a journal glowing from its pages, a lantern, a key of light. Object in the art zone only, cut by the outer edge, specks drifting away from the text. Plan the final frame: the object must stay inside the art column after cropping.

### B3 · World scene

A scene in the app's own illustration style showing the outcome (a character hanging a garland of lanterns, half of them lit). Strongest brand fit; the hardest to compose — keep the whole scene inside the art column and the final band, and give the text a plain field.

### B4 · Paywall header fade

B1, B2 or B3 composed for the top of the paywall: the subject in the upper two thirds, the lower third fading into the page ground where the plan cards begin.

## 3. Tested (2026-10-19, Gemini image, MoodTracker palette charcoal #1C1C1E · amber #C77B3F · white)

| Recipe | Result as a 5:2 banner with native text | Lesson |
|---|---|---|
| B1 aurora | text contrast 16.2:1; premium, clean crop | the default when unsure |
| B2 glowing journal | contrast 2.0:1 — the book drifted into the text column after the 16:9 → 5:2 crop | place the object in the right 40 % *inside the middle 70 % of the height* |
| B3 lantern garland (doodle) | contrast 5.4:1, but the crop cut the garland top and lanterns crossed the subtitle | compose the scene for the final band; keep strings away from the text column |
| B2 journal, recomposed (right 38 %, compact) | centre crop to 5:2: contrast 11.6:1, object fully in the art column | object metaphors work once the object is compact and on the art side |
| B3 garland, restaged with `--stage` | 17.0:1, the whole scene inside the right 41 % box | restage solid-ground art instead of cropping it |

## 4. Store promotional art (`store-promo`)

Square, framed by the store listing with the app icon over the lower-left corner (third-party guidance, *verify*): subject inside the central ~70 %, no near-duplicate of the app icon (rejected under 2.3.2 in reported cases), text large or absent. Use the same recipe as the in-app paywall so the promise matches.
