# IconScout site map & DOM notes

Observed 2026-10 on `iconscout.com` while not logged in. Markup changes over time — if the
scraper breaks, start here.

## Result card anatomy

Card images carry a stable id **on illustration/3D pages**:
`img[id^="plp-asset-card"]` (e.g. `plp-asset-card-13116138`). Icon and Lottie grids render
without that id, so the scraper keys off the **detail-page anchor** instead, which is stable
across all types:

```
/<type>/<slug>_<numeric-id>          # premium   e.g. /illustration/man-using-..._13532931
/free-<type>/<slug>_<numeric-id>     # free      e.g. /free-illustration/free-woman-..._8816317
```

Inside each anchor:
- Illustrations / 3D / icons: `<picture><img src=...>` (sometimes `<source srcset=...>`).
- Lottie: `<video src="https://cdnl.iconscout.com/lottie/<tier>/thumb/<slug>-gif-download-<id>.mp4">`.

Preview `src` shapes (append `?f=webp`):

| Type | Host | Path |
|---|---|---|
| illustration | `cdni.iconscout.com` | `/illustration/<tier>/thumb/<slug>-svg-download-png-<id>.png` |
| icon | `cdn.iconscout.com` | `/icon/<tier>/png-256-thumb/<slug>-svg-download-png-<id>.png?f=webp&w=128` |
| 3d icon | `cdn3d.iconscout.com` | `/3d/<tier>/thumb/<slug>-png-download-<id>.png` |
| lottie | `cdnl.iconscout.com` | `/lottie/<tier>/thumb/<slug>-gif-download-<id>.mp4` |

`<tier>` is `premium` or `free`.

## Detail page

- `og:image` meta gives a webp thumb URL: `.../thumb/<slug>-svg-download-png-<id>.png?f=webp`.
- The on-page preview is overlaid with an "IconScout" watermark (UI only — the CDN thumb is clean).
- Buttons: `Download PNG` (premium), `Watermark PNG FREE` (free tier), plus format/size pickers.
- Removing `thumb/` from the CDN path → HTTP 403 (requires login).

## Filter controls (results sidebar)

Implemented as radio/checkbox inputs (Vue `__BVID__*` ids) — **click-driven, not URL-driven**
(except Price, which changes the path to `/free-<type>/`).

| Group | Values |
|---|---|
| Asset type | `all-asset` \| `lottie` \| `3d` \| `illustration` \| `icon` |
| Sort | `popular` \| `featured` \| `latest` \| `relevant` (default) |
| Kind | `item` \| `pack` (default `item`) |
| Price | `free` \| `premium` \| `all` (default) → free = `/free-<type>/<slug>` |
| Format | `svg` checkbox |

To change sort/type, click the labeled radio in the sidebar (the script only handles
`--free` and `--type` via the URL). Packs appear in a carousel ("Explore <query> Illustration
Packs") above the item grid.

## Pagination

The grid lazy-loads images but a plain `window.scrollTo(bottom)` did **not** grow the result
count in testing (4000px page, fixed ~80 `.cards`). Treat one page as the candidate pool; run
multiple queries instead of trying to page.

## Are preview webps watermarked?

No. The CDN `thumb` webp is clean (contrast with the watermarked on-page viewer). Good for
mockups; still subject to IconScout licensing for production use.

## Transparency notes (2026-10)

- The pipeline keeps alpha (`WEBP`/`RGBA`); the **artwork** decides whether the background
  is transparent or painted full-bleed. The URL cannot select it.
- `alpha-check <file|dir>` reports `transp%` (α=0), `semi%` (0<α<255), `opaque%` (α=255),
  `clear%` (=`transp%+semi%`) and a verdict (`clear%` ≥50 TRANSPARENT, <10 NOT-TRANSPARENT,
  else MIXED). `sheet` draws a checkerboard + alpha labels per cell.
- `w=` is a no-op on the icon `png-256-thumb` path — always 256×256 (measured `w=32…1024`).
- No transparent / background-removed filter exists in the sidebar.

## manifest.json template

`transparency` records the `alpha-check` verdict + numbers for each pick, so a downstream
consumer knows the asset is a real cut-out (not just a white background).

```json
{
  "brief": { "use_case": "", "query": "", "asset_type": "illustrations",
             "source_url": "", "license_note": "" },
  "selection_criteria": ["..."],
  "selected": [
    { "id": "13532931", "file": "13532931-man-using-mental-health-app-illustration.webp",
      "title": "Man Using Mental Health App Illustration",
      "role": "primary hero", "href": "/illustration/man-using-mental-health-app-illustration_13532931",
      "transparency": { "verdict": "NOT-TRANSPARENT", "clear_pct": 4.8, "transp_pct": 2.9, "semi_pct": 1.9, "opaque_pct": 95.2 } }
  ]
}
```

## Known reference run

Query `mood tracker`, illustrations → 80 cards.
Picked: `13532931` (app hero), `11575220` (mood spectrum), `11877619` (mental health),
`15389862` (happy) for a mood-tracker hero set.
