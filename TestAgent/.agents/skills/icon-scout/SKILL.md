---
name: icon-scout
description: Find, evaluate, and download visual assets (illustrations, icons, 3D icons, Lottie animations) from IconScout as webp files, driving the user's real browser through kimi-webbridge. Use when the user asks to "find images", "find illustrations/icons", "download webp", "get hero images", "scout assets on IconScout", "get images for an app/landing page", or wants a curated set of images for a product (e.g. "4 hero images for the moodtracker app"). Covers search-URL construction, DOM scraping of asset cards, a selection doctrine for choosing the RIGHT images for a brief, webp download, transparency/alpha verification (`alpha-check`), and a checkerboard contact-sheet review loop.
---

# IconScout Asset Scout

Turn a plain-language visual need ("I need 4 hero images for a mood-tracker app") into a
curated folder of downloaded `.webp` files, by driving the user's logged-in browser.

**Browser driver:** this skill drives the Kimi WebBridge daemon (`~/.kimi-webbridge/bin/kimi-webbridge`).
If browser control isn't working, fix that first (daemon running + extension connected).

---

## 0. Prerequisites (check first)

```bash
~/.kimi-webbridge/bin/kimi-webbridge status
```

Needs `"running":true` **and** `"extension_connected":true`. If not, run
`~/.kimi-webbridge/bin/kimi-webbridge start` and open the browser with the extension.
Also required on the host: `curl`, `jq`, and `python3` with Pillow (for the review sheet and
the `alpha-check` transparency step).

---

## 1. Quick start

```bash
# 1) Search + scrape every asset card on the results page -> JSON
scripts/iconscout.sh search "mood tracker" --type illustrations --out work/cards.json

# 2) Download chosen ids as webp into a folder
scripts/iconscout.sh download work/cards.json output/moodtracker-hero 13532931 11575220 11877619 15389862

# 3) Build a labeled contact sheet (checkerboard + alpha-%) to review the picks visually
scripts/iconscout.sh sheet output/moodtracker-hero output/moodtracker-hero/_review.png

# 4) If the brief needs a transparent background, verify alpha numerically
scripts/iconscout.sh alpha-check output/moodtracker-hero
```

Omit ids in step 2 to download **all** scraped cards.
Session name defaults to `iconscout`; override with `ICONSCOUT_SESSION=foo`.

---

## 2. The workflow (Search → Extract → Select → Download → Review)

### 2.1 Understand the brief BEFORE searching (the important part)

Do not search the raw product name. Translate the need into a **visual brief**:

| Dimension | Question to answer | Mood-tracker example |
|---|---|---|
| Subject | Who/what is in frame? | a calm adult (or diverse set of people) |
| Action | What are they doing? | logging a mood / holding a phone / smiling |
| Subject-matter cues | What objects should appear? | mood scale, emoji faces, phone app UI, brain/heart |
| Tone | Emotional register | positive, calm, wellness — not clinical/sad |
| Composition | Where does text/space go? | single centered subject, clean or pastel background |
| Consistency | One style across the set? | flat vector, similar palette |

Then choose **2–4 word search queries** that match the *cues*, run 1–2 synonyms, and
merge candidates. (For moodtracker: `mood tracker`, then try `emotion`, `mental health app`,
`mood scale`.)

### 2.2 Search + extract

```bash
scripts/iconscout.sh search "<query>" --type <type> [--free] --out work/<name>.cards.json
```

The JSON is `{url, title, count, cards:[{id,title,src,video,href,kind,webp}]}`.
- An existing IconScout tab is reused (`find_tab`) instead of opening a new tab each time.
- `kind` is `free` or `premium`. `webp` is the ready-to-download URL.
- `video` is set only for Lottie cards (mp4 preview; `src`/`webp` empty).

### 2.3 Select

Build a contact sheet and **look at the actual pixels** before committing:

```bash
scripts/iconscout.sh sheet <some-dir-with-webp> _review.png   # then Read the PNG
```

The sheet draws a **checkerboard** behind every cell and prints each asset's
transparency % — so a see-through asset shows the checker through it while an opaque
one fills the cell. Rank by (1) fit to the visual brief, (2) visual consistency across
the shortlist, (3) single clear subject with room for text. Pick exactly the number
requested. For a **multi-image set**, use the candidate-pool workflow in §2.6 (pool first,
then shortlist by style-sync → transparency → brief fit).

**If the brief asks for a transparent background**, verify it numerically (see §4) and
follow the type doctrine there before committing.

### 2.4 Download

```bash
scripts/iconscout.sh download work/<name>.cards.json <outdir> id1 id2 ...
```

Files are named `<id>-<slug>.webp`. Record the picks in a `manifest.json`
(id, title, role, href, **transparency**) — see `references/site-map.md` for a template.

### 2.5 Review & hand off

Re-run `sheet` on the output folder, Read it, confirm (checkerboard + alpha labels make
opaque backgrounds obvious), then report the folder path + which image plays which role.
When transparency matters, also run `alpha-check` on the folder and carry the verdict into
the manifest.

### 2.6 Multi-image briefs — the candidate-pool workflow (default)

When the ask is a **set** (N images for one brief — hero/onboarding/feature set), do **not**
commit from the first search. IconScout free results mix packs and styles, so pool candidates
first, then shortlist.

1. **Pool ≥3–5 candidates per slot** before shortlisting (a 3-image set → aim for ~15).
2. **≥2 synonym queries per slot, merged** — e.g. goal: `quran reading` + `reading book calm`;
   reminder: `morning light` + `sunrise window`; reciter: `listening audio` + `headphones music`.
3. **One supplementary same-pack / same-style round** when the top candidates diverge —
   search routine/lifestyle terms, or pull several from one pack (§2.3), to tighten the set.
4. **`alpha-check` every candidate** and drop opaque backgrounds (§4).
5. **Shortlist in this binding order:**
   1. **set-wide style sync** — one flat-vector look + palette across all slots;
   2. **TRANSPARENT** — `alpha-check` `clear%`;
   3. **per-slot brief fit**.
6. **Keep a reject log** — every non-selected candidate: `id` + reason
   (style drift / opaque background / wrong tone / wrong palette). Hand it over with the answer.

**Staging:** candidates go to `<delivery-dir>/_candidates/<slot>/`; the delivery folder holds only
the finals + `manifest.json` + `_review.png`. Delete `_candidates/` once the set is accepted
(unless asked to keep it).

**Example (Quaran onboarding, 2026-10):** 6 primary + 4 follow-up queries → 15 candidates
(5 per slot) → warm-cohesive trio `12462769` / `2330100` / `10147209`, all TRANSPARENT.

---

## 3. Asset types & URL patterns

The search tab URL **is** the API — navigate straight to it:

| `--type` | Results URL |
|---|---|
| `illustrations` (default) | `https://iconscout.com/illustrations/<slug>` |
| `icons` | `https://iconscout.com/icons/<slug>` |
| `3d-icons` | `https://iconscout.com/3d-icons/<slug>` |
| `lottie-animations` | `https://iconscout.com/lottie-animations/<slug>` |
| `all-assets` | `https://iconscout.com/all-assets/<slug>` |

`--free` switches to `https://iconscout.com/free-<type>/<slug>` (e.g. `free-illustrations`).
`<slug>` = query lowercased, non-alphanumerics collapsed to `-`.

Other URL-driven controls (append to the results URL):
- Price already handled by `--free`; sort/type filters are click-only (see references).
- Detail page for one asset: `https://iconscout.com< href >` (e.g. `/illustration/<slug>_<id>`).

Download hosts (all support `?f=webp`):
- Illustrations: `https://cdni.iconscout.com/illustration/<tier>/thumb/<slug>-svg-download-png-<id>.png`
- Icons: `https://cdn.iconscout.com/icon/<tier>/png-256-thumb/<slug>-svg-download-png-<id>.png?f=webp&w=128`
- 3D icons: `https://cdn3d.iconscout.com/3d/<tier>/thumb/<slug>-png-download-<id>.png`
- Lottie: mp4 preview only — `https://cdnl.iconscout.com/lottie/<tier>/thumb/<slug>-gif-download-<id>.mp4`

You never construct these by hand — the scraper reads them from the card. This table is
for verification/debugging only.

---

## 4. Transparency & background (for "transparent webp" briefs)

The pipeline **keeps alpha** — every preview is a `WEBP`/`RGBA` file — but the *artwork*
decides whether the background is transparent or a painted, full-bleed colour. The URL
cannot select it. So for a brief that needs cut-out assets, **verify alpha instead of
assuming it** and prefer the asset types that are reliably transparent.

### 4.1 Type doctrine (pick in this order)

| Brief needs | Type to use | Why |
|---|---|---|
| transparent cut-out | **`icons`, then `3d-icons`** | designed as glyphs on a transparent canvas |
| transparent cut-out | **`illustrations` — check each asset** | format keeps alpha, but some artworks are full-bleed opaque (reject those) |
| anything | **`lottie-animations` — skip** | no webp; preview is an opaque `.mp4` |

### 4.2 Verify alpha (`alpha-check`)

```bash
scripts/iconscout.sh alpha-check <file.webp|dir>      # dir scans **/*.webp recursively
```

Prints one row per file: `transp%` (fully transparent), `semi%` (0<α<255), `opaque%`
(α=255), `clear%` (= `transp% + semi%`, i.e. non-opaque) and a verdict:

- `clear% ≥ 50` → **TRANSPARENT**
- `clear% < 10` → **NOT-TRANSPARENT** (opaque background — reject for a cut-out brief)
- otherwise → **MIXED** (large opaque subject, e.g. a filled icon — look at the sheet)

Read `clear%` as the headline "is this a cut-out?" number: it is robust for both line
icons (mostly `semi%` from anti-aliasing) and full-bleed illustrations (mostly `opaque%`).
A full-bleed illustration lands at `clear% < 10` even though its corners may still be
transparent — the `%` catches it, a corner check alone would not.

**Measured reality (2026-10):** illustrations that keep transparency land at ~57–93%
`clear%`; a full-bleed one measured 4.8% (`clear%`) / 2.9% `transp%`. Icons land at
~50–100% `clear%` — transparent, but a *filled* icon can be as low as ~33% `clear%`
(large opaque glyph), so judge icons by the sheet + `clear% > 0`, not by `transp%` alone.

### 4.3 What the URL does NOT control

- **Background** is decided by the artwork; no query param selects transparent vs white.
- **`w=` is only a size hint, and on icons it is ignored** — the `png-256-thumb` path
  always returns **256×256** regardless of `w=32…1024` (measured). There is no bigger
  raster without login.
- **No transparent / background-removed filter exists.** Sidebar filters (Asset type /
  Sort / Kind / Price / Format) are click-driven and none is "transparent".
- Removing `thumb/` from the CDN path → **HTTP 403** (needs login). See §5.

---

## 5. Download mechanics & sizes

- **webp**: append `?f=webp` to the preview `src` (the scraper already does this).
- **Resolution**: illustration/3D thumbs are ~450px tall (width varies); icons come from the
  `png-256-thumb` path and are **always 256×256**. The `w=` query is a no-op here (measured
  identical at `w=32…1024`) — do **not** rely on `w=512` to get a bigger icon.
- **Bigger than the thumb needs a login** — the non-`thumb` CDN path returns HTTP 403.
  Fetching the **PNG** (drop `?f=webp`) is still the 256px thumb, just PNG.
- Everything downloaded here is the **clean preview** (no watermark overlay), suitable for
  mockups/placeholders.

### Licensing (always state this to the user)
Preview thumbs are for design/mockup use. **Commercial use requires an IconScout license**:
free assets use the Free License; premium assets must be licensed/downloaded while logged in.
Prefer `--free` when the user needs license-safe assets.

---

## 6. Troubleshooting

| Symptom | Fix |
|---|---|
| `daemon not running` / `extension not connected` | `~/.kimi-webbridge/bin/kimi-webbridge start`; open the browser |
| `0 cards` but page has results | First call after a cold tab often renders late — **retry once**; confirm the URL slug is right |
| Icons page returns cards but with empty `src` | Extractor reads `<img>`/`<source>`/`<video>`; update if IconScout changes markup |
| Very few results | Query too narrow — broaden keywords or drop `--free` |
| `sheet` / `alpha-check` fails | `python3 -c "import PIL"` must succeed (`pip install pillow`) |
| Picked asset has an opaque background | It is a full-bleed artwork — `alpha-check` it, then re-pick per §4 |

---

## 7. Files

- `scripts/iconscout.sh` — CLI: `search` | `download` | `sheet` | `alpha-check` | `open`
- `scripts/extract-cards.js` — the in-page DOM scraper (anchor-based, all asset types)
- `references/site-map.md` — DOM selectors, filter controls, manifest template, observed data shapes
