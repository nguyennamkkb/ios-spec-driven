# Store listing in 12 locales

## Files

Every app has this folder at the project root, with these names. Create it when it is missing. When a project already has store files in another shape, move their content into this one (`git mv` for images) and leave no second copy of the text.

```
store-listing/
├── README.md                 what is live now, what blocks the next submission, evidence
├── app-store-connect.md      decisions, English master text, review notes (from the template)
├── localizations.json        text for all 12 locales, en-US and vi included
├── screenshots/<locale>/     iphone-01…06, ipad-01…03, duo-01…, watch-01…, header, search
├── paywall/                  one review screenshot per product
├── research/                 competitors, keywords, conversion: dated, with sources
└── release-checklist.md
```

`localizations.json` is the only copy of the localised text:

```json
{ "en-US": { "name": "", "subtitle": "", "keywords": "", "promo": "", "description": "", "whatsNew": "",
             "iap": [{ "id": "<product id>", "name": "", "description": "" }] } }
```

## Text

| Field | Limit | Used for search | Rule |
|---|---|---|---|
| Name | 30 | yes | Brand first, then the words people type |
| Subtitle | 30 | yes | A concrete feature; no word from the name |
| Keywords | 100 characters | yes | `a,b,c` without spaces; singular; no word from name, subtitle or category; no other app's name |
| Promotional text | 170 | no | Changes without review; answers the main complaint in the category |
| Description | 4000 | no | First two lines carry the promise; then how it works, free and paid, privacy, links |
| IAP name / description | 30 / 45 | no | Name the plan, then what it gives |

The keyword limit counts characters: Japanese and Korean lists of 121 bytes were accepted.

**Research before writing.** For 8–15 search terms, note who ranks, how many ratings they have and whether the results fit the app. A new app wins narrow terms, not the head term. Public data (App Store search pages, the iTunes Search API, recent reviews) shows competition, never search volume: say so. Read recent 1–3★ reviews of the leaders, and answer their main complaint in the promo text and the first screenshots. Record the date and sources.

**Per locale, choose keywords again.** Look at what ranks in that storefront; a translated English list wastes the field. Name and subtitle are rewritten to fit 30 characters, not cut.

**Every claim is checked against the build**: free and paid parts, ads, limits, devices, number of languages. Paid features are marked as paid (2.3.2). No prices in name, subtitle, keywords, promo or images (2.3.7). Health and mood apps promise no diagnosis or result.

## Images

| File | Pixels | Per locale |
|---|---|---|
| `iphone-NN` | 1206 × 2622 (or 1179 × 2556) | 6 |
| `ipad-NN` | 2064 × 2752 (or 2048 × 2732) | 3, required when the app runs on iPad |
| `watch-NN` | 422 × 514, 410 × 502, 416 × 496, 396 × 484, 368 × 448 or 312 × 390 | 1–5, required with a watch app |
| `duo-NN` | 1398 × 2034 or 2007 × 2853, either orientation | optional, 3 |
| `header` (product page, iOS 27) | 3840 × 1646 or 5244 × 2950 | 1 |
| `search` (search results) | 1920 × 1280, 3840 × 2560 or 5244 × 2950 | 1 |

PNG or JPEG, sRGB, **no alpha channel**. Sizes were read from App Store Connect in late 2026; check there when an upload is refused.

**Storyboard.** Six images, one idea each, one style. Only the first three appear in search, so they tell the whole story: promise → main action → result. The other three: what makes it different, other surfaces (widget, iPad, watch), trust (privacy, honest free and paid line). Each has a headline of two to five words, one short line, and the real app screen filling about two thirds. Break the rhythm once with a dark pair.

**Header and search image** are wide art, not a screenshot: brand, one device or subject near the centre, few or no words, safe when cropped at the edges. Art direction: `mobile-app-imagery`; pictures: `asset-generator`.

**Production in Figma** (`figma-ui-flow`):

1. Build the English set on one page as `402 × 874` frames; export at 3x gives 1206 × 2622. A 430 × 932 frame gives a size this slot refuses.
2. App screens inside the frames are real captures or the real design in **that language**, not the English screen under a translated headline.
3. Get the user's approval of the English set. Then make one frame per language holding header, search and all device rows.
4. Replace text by node, then search every language frame for leftover English. Check the font for `ja`, `ko`, `zh-*` and `vi`; look at every exported `de` and `ja` image.
5. Export into `screenshots/<locale>/` and run the `images` check.

Never show: prices, "#1" or awards without proof, Apple badges, other platforms, a feature that is not in the build, another person's data.
