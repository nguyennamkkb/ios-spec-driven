# Onboarding visual patterns

How a professional onboarding *looks*: the screen layouts that carry images, what makes their images feel crafted instead of basic, and how a series varies without breaking. `onboarding-imagery.md` decides which screen needs an image; this file decides **which layout and which kind of picture**. Prompt recipes for each picture style live in the `generating-oneshot-image-prompts` skill (`references/style-library.md`).

Basis: ten onboarding sets supplied by the user on 2026-10-19 (cards in §6). They show patterns, not rules to copy; every choice still answers to the design direction.

## 1. What separates crafted from basic

Every reference that reads as "designed" does all five; every bland image misses at least two.

1. **A subject that acts.** A character, mascot, hand or concrete object *doing* the screen's job (waving hello, slipping a note into a piggy bank, holding a phone). Never a lone geometric shape, an empty frame or a centred icon on white.
2. **One visual metaphor per screen.** The screen's message turned into a picture: speed → rocket, saving → piggy bank, community → faces around the mascot, choice → flags orbiting a person. Write the metaphor before the prompt.
3. **Depth in three layers.** Backdrop (tinted blob, colour disc, tonal scene, gradient wash) → subject → floating accents (sparkles, coins, squiggles, small props, UI fragments). Flat ≠ shallow.
4. **Colour with a lead.** A restricted palette with one dominant accent carrying the eye (yellow on ink, orange on white, saturated outfits on a tonal lilac scene). Equal-weight pastel everywhere reads as clip art.
5. **The series changes, the style holds.** Each screen changes composition, metaphor or backdrop colour (orbit → card stack → mosaic; pink disc → blue disc → orange disc) while medium, line, palette and character stay fixed.

## 2. Layout patterns

| ID | Pattern | Image zone | Text zone | Seen in | Use when |
|---|---|---|---|---|---|
| V1 | **Hero-top vignette** — illustration floats on the page ground, no frame | top 50–58 %, subject inside the middle 80 % width | bottom: title (1–2 lines), body (2 lines), CTA | reading app, food delivery, literary, fintech | default for promise, insight and benefit screens |
| V2 | **Bleed-top + overlapping sheet** — the illustration fills the top edge to edge on a tinted ground; a white sheet with large top radius rises over it and crops the subject | top 55–60 %, subject cut by the sheet (waist or knee) | inside the sheet | language app, fintech | welcome screens that need energy; scenes with people |
| V3 | **Product collage** — real or generated portraits in circles/capsules + native UI chips/cards + sparkles on a gradient that fades into the ground | top 55 %, bottom edge fades to the `Ground` hex | below the fade | family organiser | social / shared products; proving "real people use the real product" |
| V4 | **Content wall / fanned stack** — the product's own content (covers, cards, entries) as the picture; a wall that fades out, or 3 cards fanned with the middle one forward | top 55–65 % | below | book summaries | apps whose content is visual (books, recipes, places); also a swipe-style preference question |
| V5 | **Mascot stage** — the mascot alone, centred, with a soft ground shadow | centre 40 % | below or none | coding app, meditation app | splash or welcome when the app has a mascot; the mascot returns on later screens |
| V6 | **Illustrated choice tiles** — every answer is a coloured tile with an oversized object or character fragment cropped by the tile edge; label in the tile corner | the answer grid | title and helper above the grid | meditation app, coding app | goal / reason / routine questions (A2–A4, A10): the picture helps choose |
| V7 | **Recap with icon spots** — each answer recalled as a small round illustration + its sentence | 40–48 pt spots in a list | the list itself | meditation app | plan / handover screens (A11, A13) |
| V8 | **Abstract hero** — a gradient field with one glossy orb or soft shape, a diagonal or curved cut into the ground | top 50 % | bottom-left aligned | craving tracker | sensitive subjects (health, addiction, grief, mood) where depicting people would intrude |
| V9 | **Text-first question** — no hero; chips, sliders, rings or tiles are the visual | — | the whole screen | book summaries, craving tracker, meditation app | question screens whose options already carry the visual weight |

Rules:
- The text zone stays the page `Ground`; titles never sit on busy art. V1/V3/V4 fade or end the art before the text; V2 uses the sheet.
- One primary CTA, full-width pill or bar, at the bottom; Skip top-right, back top-left from screen 2.
- A splash (when the PRD needs one) is the wordmark or mascot alone on the ground — the first visual of the sequence, never a tutorial.
- Text, chips, speech bubbles, flags, UI cards and badges are **native views laid over** the picture, never painted into it (no text in images; it must localise and scale).

## 3. Pattern per archetype

| Archetype (`sequence-library.md`) | First choice | Alternatives |
|---|---|---|
| A1 Welcome | V2 or V5 (mascot apps) | V1, V3, V4, V8 (sensitive) |
| A2–A4 Questions | V6 when options have a picture | V9 |
| A6 Insight | V1 | V8 |
| A7 Social proof | V3 (real, dated, sourced) | V4 |
| A8 First value | none — the real UI | — |
| A9 Permission priming | V1 (the benefit, small) | V5 |
| A10 Commitment | V6 | V9 |
| A11 Plan building / A13 Handover | V7 | V5 |
| A12 Paywall | V1 or V3 above the plan cards | none |

## 4. Series rhythm

- Across the 7–13 screens, no two **image** screens in a row share the same composition; alternate V1 ↔ V2/V3/V4, and let V6/V9 questions breathe between heroes.
- Keep fixed: medium, line weight, palette, character sheet, ground, CTA style, progress style.
- Vary deliberately: metaphor, framing (full figure ↔ close-up hands ↔ objects), backdrop colour within the palette (one accent per screen is allowed when the palette names several), crop.
- A mascot or recurring character appears at least on the welcome, one middle screen and the handover — it is the thread.

## 4b. Series skeleton and "say it once"

Images vary; the text and chrome around them do not. Fix the skeleton once, before the first onboarding screen file, under `_inventory.md` `## Splash and onboarding`:

| Fixed | One answer for the whole series |
|---|---|
| Region order, top to bottom | e.g. back · progress · Skip → image (when the screen has one) → title → description → main content → primary action |
| Text block | title above description, always; one alignment (leading or centred); one text style each for title and description (`TOK`) |
| Progress | **exactly one of two**, chosen with the user: a designed progress pattern (bar or segments, a `CMP`) **or** text (`Step x of N`) — never both, never switching between screens; one place, from the first question on (`sequence-library.md` §5); either way VoiceOver reads "Step x of N" |
| Chrome | Back, Skip and primary action in the same place and style on every screen that has them |

A screen leaves the skeleton only with a reason written in its file (a permission pre-alert has no Skip; a V9 question has no image). Everything else follows it.

**Say it once.** Every piece of information appears once per screen:
- The progress is the only step marker: a bar never carries a "2 / 7" or "Step 2" next to it, a text progress never sits beside dots or a bar, and no eyebrow, note or caption repeats the step.
- The description adds what the title does not say; it never restates the title in other words.
- The primary action names what happens next; it does not repeat the title.
- No helper note, badge or caption repeats something the screen already shows (an option label, the progress, the title).
- A sentence that adds nothing is cut, not shortened.

## 5. Tone by category

| Category | Picture style that fits (style-library) | Avoid |
|---|---|---|
| Wellness, mood, meditation | S6 soft mascot or S1 editorial line-and-fill, muted warm palette; V8 for heavy topics | clinical icons, stock smiles, faces showing distress |
| Health with stigma (addiction, grief) | S8 abstract gradient object | people performing the behaviour |
| Finance | S3 duotone ink + brand accent with strong metaphors | coins-and-charts clip art without a subject |
| Food, delivery, commerce | S2 bold doodle + one accent | photoreal food mixed with flat UI |
| Learning, language | S4 saturated characters on a tonal scene, or S6 mascot | generic "person at laptop" without the subject matter |
| Reading, content | S1 editorial vignette or real content (V4) | invented book covers or fake brands |
| Social, family | S7 warm portrait collage | mismatched stock photos |

## 6. Reference cards

Each card: layout · picture style · what makes it work · what to avoid.

1. **Family organiser (3 screens).** V3 product collage on a peach-to-white gradient. Portraits cut into circles and tall capsules, native chips ("Family, Simplified"), a calendar card stack, 4-point sparkles in peach and sage, dark-brown pill CTA, segmented progress. Works: real people + real product fragments; each screen re-arranges the same parts (orbit around a chip → card stack over an avatar row → capsule mosaic). Avoid: painting the chips into the image; mixing portrait lighting.
2. **Language app "Verbivy" (splash + 2).** Splash = wordmark alone. V2: a lilac tonal scene (city skyline, bench, plants all in lilac shades) with diverse characters in saturated outfits (yellow, purple, orange, red) cut by a white sheet; greeting bubbles and flag circles float above. Works: saturated subject on a monochrome scene, waving gestures, confetti dots. Avoid: speech-bubble text inside the image — make them native.
3. **Book summaries (3).** V4 content wall of real covers fading to white with the logo badge at the fade line; V9 topic chips; V4 fanned three-card stack with Yes/No. Works: the product's content is the art; a black-and-white UI lets the covers carry colour. Avoid: generating fake covers.
4. **Reading app (3).** V1 editorial vignette on cream: thin dark outline, flat muted fills (mustard, sage, dusty pink, sky blue), one full-figure character reading / working on stacked books / walking past a planet, small floating props (bird, cloud, clock, plant, lamp). Left-aligned serif title, orange progress segment, Skip + Next pill. Works: the action and props tell the story; plenty of air. Avoid: identical poses across screens.
5. **Fintech "ekambia" (3).** V1/V2 with a white bottom sheet. Duotone ink illustration (black line and fills, white) with the brand yellow as the only colour, on a pale-yellow organic blob. Metaphors: woman riding a rocket among coins (speed), hand dropping a note into a piggy bank (saving), two hands on a phone (ease). Works: one accent + a strong metaphor per screen. Avoid: more than one accent.
6. **Food delivery (3).** V1 bold doodle: thick variable black marker line, one orange-red accent fill, white ground, loose squiggle strings and + badges; a big-nosed playful character, a phone printing a receipt, a person hugging a parcel with a check badge. Works: expressive line and humour. Avoid: thin uniform lines in this style — the weight is the charm.
7. **Literary resources (3).** V1 with a colour disc backdrop that changes per screen (pink, blue, orange); glossy gradient objects (phone, book, cards, coins), a hand gesture (thumbs-up, holding), floating chat bubbles and sparkles, soft coloured glow. Left-aligned heavy title, round arrow button. Works: per-screen colour rhythm. Avoid: gradients on every element — keep flat UI around it.
8. **Mimo, coding (8).** V5 mascot splash; V1 heroes on a pale circle with the mascot inside each scene (with devices, with a crane building a project, among community faces); V6 goal tiles each with its own spot illustration; a books-stack spot over Yes/No; the mascot again on sign-up; ends in the personalised course. Works: mascot continuity and images inside answers. Avoid: mascot changing proportions between screens.
9. **Headspace, meditation (8).** V5 character welcome (round orange figure, closed eyes, headphones); V6 reason tiles in distinct pastel colours, each with an oversized cropped face fragment; routine tiles colour-coded morning (warm yellow) vs evening (slate) with objects (sun, egg, toothbrush, shower); V7 recap with round icon spots; a medical disclaimer under the sleep option. Works: imagery inside every choice, colour as meaning, calm muted palette. Avoid: decorative images on the recap that do not echo the answers.
10. **Craving tracker, health (4).** V8 abstract hero: blue gradient, diagonal white cut, one glossy peach orb; then V9 emotion chips (multi-select + "add own"), a ring gauge with a number and a word ("53 · Quite intense"), step "2 / 7". Works: abstraction keeps a stigmatised topic gentle; the gauge is the visual. Avoid: illustrating the drinking itself.
