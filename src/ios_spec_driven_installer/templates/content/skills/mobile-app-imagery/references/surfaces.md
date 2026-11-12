# Surfaces catalogue

Every place a mobile app shows a picture, with the code used in wireframe slots (`surface: <code>`), the size at the reference device (402 × 874 px, 16 px side margins → 370 px content width), the composition, what stays native and the traps. Sizes are starting points: the wireframe's real frame wins. Figures marked *verify* change with devices or the platform's documents — check before release (device facts: `references/platform/<platform>-asset-sizing.md`).

Contents: 1 Quick table · 2 First run · 3 Monetisation · 4 States · 5 Content · 6 Beyond the app

## 1. Quick table

| Code | Surface | Default spec | Picture | Native layers |
|---|---|---|---|---|
| `launch-mark` | Launch screen | centred mark, vector | logo / mark only (usually not generated) | background colour |
| `onb-hero` | Onboarding hero (layouts V1–V5, V8) | 3:4 · 402 × 536 px top zone, or 9:19.5 full-bleed | generated scene / character / collage layer | title, body, progress, CTA, chips, bubbles |
| `onb-tile` | Onboarding choice tile (V6) | 1:1 · 160 px (@3x 480 px) | oversized cropped object | label, selection state |
| `onb-spot` | Priming benefit, recap spot (A9, V7) | 1:1 · 120–200 px | object or character in action | sentence, Continue |
| `paywall-header` | Paywall top art (A12) | 4:3 · 402 × 300 px, fades into the ground | premium scene or object | plan cards, price, trial terms, restore, close |
| `upsell-banner` | Premium / IAP banner on Home or Settings | 5:2 · 370 × 148 px (@3x 1110 × 444 px) | right-side art on a calm field | eyebrow, title, line, CTA, close |
| `unlock-card` | Locked feature card inline | 16:9 · 370 × 208 px | glowing hint of the locked value | lock badge, title, CTA; a real blurred preview beats art |
| `store-promo` | store listing promoted IAP / win-back image | 1:1 · 1024 × 1024 px (*verify*) | the purchase's own art, distinct from the app icon | none inside; store listing adds the frame and icon |
| `empty-state` | Empty list, first-day screen | 1:1 · 200 px, or 4:3 inset | invitation scene with the character | message, primary action |
| `success` | Save, completion, streak moment | 1:1 · 200–240 px | character celebrating / object glowing | confetti and motion (native), numbers |
| `milestone-badge` | Achievements, streak badges | 1:1 · 96–128 px | medallion series sharing one frame | numbers, names, locked state |
| `error-state` | Offline, failure, nothing found | 1:1 · 160–200 px | gentle mishap with the character | message, retry |
| `loading` | Loading | — | **native only** (skeleton, shimmer, progress) | everything |
| `home-header` | Home greeting header | 2:1 · 402 × 200 px, time-of-day set | scene that changes morning / day / evening / night | greeting, date, summary |
| `feature-card` | Feature or collection card | 16:9 · 370 × 208 px, or 1:1 · 177 px in a grid | one concept per feature, shared series | title, metadata |
| `category-thumb` | Category / topic thumbnail | 1:1 · 64–120 px | object icon-illustration series | label |
| `insight-art` | Report / insight illustration | 4:3 · 370 × 278 px | metaphor of the finding | the finding as text, charts native |
| `avatar-default` | Default avatar set | 1:1 · 40–96 px, circle mask native | 6–12 illustrated faces or objects | mask, initials fallback |
| `widget-background` | the widget framework container background | family sizes (*verify*) | quiet field or scene edge | all content; must work with the art removed |
| `notification-attachment` | Rich notification image | 2:1 to 16:9 | wordless picture of the reminder's moment | title and body (system) |
| `share-card` | Exported share image | 9:16 · 1080 × 1920 px story, 1:1 · 1080 px post | background art layer | the user's content, text, branding (rendered by the app at export) |
| `store-screenshot-bg` | store listing screenshot backgrounds | 6.9-inch portrait, e.g. 1320 × 2868 px (*verify*) | field or scene behind the device frame | captions, device frames (design tool) |

## 2. First run

**`launch-mark`** — `platform-guidelines`: the launch screen is not a splash or an ad; it mirrors the first screen, has no text and is static. Use the vector mark from the brand files on the background colour; do not generate it. A real splash (if the PRD justifies one) is the first onboarding screen, not the launch screen.

**`onb-hero`** — the layout patterns, their text/image split and the series rhythm live in `mobile-onboarding` `references/visual-patterns.md`. Here: the hero must reach its slot (coverage 85–95 % for V1, bleed for V2/V8), keep the text zone plain, and change composition from the previous hero. A V3 collage is a composite: each portrait is its own asset, chips and masks are native.

**`onb-tile`** — the object is drawn at 110–140 % of the tile and cropped by two named edges; the label corner stays plain. Every tile in a question uses the same frame and crop logic with a different object and tile colour.

**`onb-spot`** — a small scene with action (a hand tapping a ringing clock, a character with a notebook) at 80–90 % coverage; never the system alert itself (`platform-guidelines`).

## 3. Monetisation

Read `premium-recipes.md` and `platform/ios-compliance.md` §2 first.

**`paywall-header`** — sets the aspiration in one glance: the outcome of the paid tier as a picture (a year of evenings lit, the full map unlocked). Fades into the page ground before the plan cards; price, trial and terms stay above the fold.

**`upsell-banner`** — a card on Home or Settings. Text column on the left 55–60 %, art on the right 40 %; the field under the text is calm and dark or tonal enough for ≥ 4.5:1. Wider than any generator: compose inside the final band (`composition.md` §2). One concept tied to what the paid tier unlocks; dismissible.

**`unlock-card`** — first choice is a real blurred preview of the locked feature (native). Use art only when the feature has nothing to preview yet.

**`store-promo`** — shown in the store product page and for win-back offers. Distinct from the app icon (a near-duplicate has been rejected under 2.3.2), subject inside the central ~70 % because the store frames it and overlays the app icon at the lower left (third-party guidance, *verify*), any text large and readable or absent.

## 4. States

**`empty-state`** — an invitation, not an absence: the character mid-gesture toward the first action ("the lamp is on, the notebook is open"). Message and button native below. Avoid magnifiers, empty boxes, tumbleweeds.

**`success`** — the earned feeling: the same character, a warm light, a small reward prop. Confetti, sparkle bursts and counters are native animation (`reduced-motion` fallback) layered over a still image.

**`milestone-badge`** — a series: one medallion frame, one lighting, the same palette; the motif changes per milestone (first entry, 7 evenings, a full month). Numbers and names are native text; the locked state is a native desaturation, not a second image.

**`error-state`** — kind and light: a small mishap in the brand world (the lantern string tangled, the cat on the keyboard), never blame, never a broken robot. Retry is native.

**`loading`** — no picture; skeletons and progress are native.

## 5. Content

**`home-header`** — a living header: a set of 3–4 scenes for time of day (morning, afternoon, evening, night) sharing one composition so the swap feels like the light changing. Greeting and summary native, text zone lower left, bottom edge fades into the ground.

**`feature-card`** / **`category-thumb`** — a series: same frame, same camera, same palette roles; the subject changes per feature or category. Thumbnails need a silhouette readable at 64 px.

**`insight-art`** — illustrates the meaning of a finding, never the numbers; charts are native.

**`avatar-default`** — a diverse set (age, skin, hair) or a set of objects from the brand world; one framing; masks native.

## 6. Beyond the app

**`widget-background`** — the widget framework draws the background through `containerBackground`; in tinted and clear modes the system can remove it, so content must read without the art. Keep art at the edges, never under text; sizes per family from the `platform-guidelines` Widgets table (*verify*: e.g. small ≈ 158–170 px square, medium ≈ 338–364 × 158–170 px, large ≈ 338–364 × 354–382 px).

**`notification-attachment`** — image attachments are files up to 10 MB (JPEG, GIF, PNG); the picture shows the moment, the text lives in the notification. Lock Screen privacy: never put the user's data (a mood, a health value) in the image.

**`share-card`** — the only surface where text appears in the final image, because the app renders it at export time over a wordless background asset. Shared content is opt-in and previewed before sharing.

**`store-screenshot-bg`** — backgrounds behind device frames for store listing screenshots: a calm field per screenshot with the brand world at the edges; captions and frames are added in the design tool, never generated.
