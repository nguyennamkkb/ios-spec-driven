---
name: pinterest-scout
description: "Scout, review, download and rename images from Pinterest (pinterest.com) via Kimi WebBridge. Use whenever the user wants Pinterest images for a topic — reference boards, onboarding inspiration, hero illustrations, UI screens, moodboards — even if they don't say 'Pinterest' explicitly (e.g. 'find reference images', 'find onboarding styles', 'moodboard for a fintech paywall'). Handles the full loop from brief and multi-query pool to shortlist, download with clean names, and keep/maybe finalize."
---

# Pinterest Image Scout

Turn a reference-image need into a curated, renamed set of Pinterest images.

## Golden rule: one batch = one folder, brief + plan before browser

NEVER open Pinterest before writing. Searching first produces a random pile
with no selection criteria — that mistake already happened once (80 images
across 8 categories, scrapped). The layout rule:

- Topic work happens under `<topic>/research-screen/` (a dedicated container,
  so project docs like PRD stay separate from research output). It holds
  `SEARCH-BRIEF.md` (the visual goal + binding selection criteria) — write it
  first — plus a `SELECTION.md` index across batches.
- **Every search batch gets its own folder** `<topic>/research-screen/batchN-<slug>/`
  containing its own `SEARCH-PLAN.md` (queries, limits, session, merge +
  verdict plan) — write it BEFORE running any scout for that batch.
- Pool dirs (`_pool_qN/`), merged `candidates.json`, `images/`,
  `SELECTION.md` all live INSIDE the batch folder. Nothing mixed across
  batches. Delete `_pool_qN/` once merged (they are reproducible intermediates).

### Pipeline mode (invoked from project-docs Step 3/4/5)

The standalone home above stays for direct use. The project-docs Stage-3
visual hook always invokes this skill in pipeline mode; the batch home
moves under the project so gates can resolve cites:
- Brief rule for pipeline mode: build `SEARCH-BRIEF.md` from the already-read PRD §5 + mobile libraries (DD P0) — never brief blind; a query without product + platform knowledge searches wrong.

- Home: `specs/[project]/references/visual-research/bN-<slug>/` (same
  inside layout: `SEARCH-PLAN.md`, `_pool_qN/`, `candidates.json`,
  `images/`, `SELECTION.md`). Pass it as `--outdir` / `--images` — all
  four scripts take paths as args, so no script change is needed.
- `SELECTION.md` gains an `informs:` column (stage/screen/concept each
  keep serves) plus a `trigger:` line (who asked: user or stage hook).
- Write `ANALYSIS.md` (one section per keep: visible functions + tiers,
  composition axes, steal-vs-avoid, differs-by) — Stages 4–5 read this
  file, never the pixels.
- English-only (pipeline artifacts rule); `pin_url` + collected date per
  row (research hygiene, not evidence).
- Binding contract: `skills/project-docs-contract/references/_visual-research.md`
  (fences: pixels → Stage 3 only; never a behavior source; reference ≠ asset).

```markdown
# SEARCH-BRIEF: <goal>
## 1. What to find
<visual + value it must express>
## 2. Queries
| # | Query | Limit |
## 3. Selection criteria (in order)
1. ...
## 4. File conventions
```

## Workflow (5 phases, in order)

**0. Brief** — write `<topic>/research-screen/SEARCH-BRIEF.md` per template above.

**1. Pool** — create `<topic>/research-screen/batchN-<slug>/`, write its `SEARCH-PLAN.md`,
then run `pinterest_scout.py` once per query (≥2 synonym queries) into
`<batchdir>/_pool_qN/`. Merge with `pinterest_merge.py` (dedupes by pin_id,
keeps first occurrence, re-indexes), delete `_pool_qN/` (reproducible
intermediates), then **close the browser group immediately** — pooling is the
only phase needing the browser; everything after runs offline:

```bash
python3 scripts/pinterest_scout.py "<query1>" --limit 12 --outdir <batchdir>/_pool_q1
python3 scripts/pinterest_scout.py "<query2>" --limit 12 --outdir <batchdir>/_pool_q2
python3 scripts/pinterest_merge.py <batchdir>/_pool_q*/candidates.json --out <batchdir>/candidates.json
# close webbridge session (e.g. close_session) — verify 0 tabs remain
```

**2. Download** — fetch the whole pool at 736x with a short prefix, plus contact sheet:

```bash
python3 scripts/pinterest_download.py <batchdir>/candidates.json --all \
  --outdir <batchdir>/images --prefix <slug> --contact-sheet
```

Filenames: `{prefix}_{index:02d}_{sanitized_title}.jpg`. The `{index:02d}`
segment is load-bearing — `pinterest_finalize.py` maps verdicts to files by
`*_{index:02d}_*` glob, so never rename files by hand outside this pattern.

**3. Review** — Read `<batchdir>/images/contact_sheet.png` (grid is file-sorted,
so cell order matches `ls`). Judge every image against the brief's criteria and
write `<batchdir>/SELECTION.md`: one row per file with KEEP / MAYBE / DROP +
one-line reason. Suggested rubric order: (1) brief fit of the hero visual,
(2) correct screen/pin type, (3) no watermark or ad overlay, (4) resolution
(>20KB at 736x), (5) dedupe (same pin_id or same content → keep one).
Always propose YOUR shortlist first — the user confirms or
overrides before anything is deleted.
**3b. Style-card** — for every `*_keep`/`*_maybe` file, append one block to `<batchdir>/ANALYSIS.md` (offline, pixels stay in this batch):
```markdown
## KEEP <nn> — <file> — <pin_url> — collected <date>
Archetype: <onboarding / paywall / feed / detail / ... — one of mobile-ui-style-engine Phase 3>
Layout: <header / hero-ratio / section-order / list-vs-grid / CTA-placement / nav>
Hierarchy: <H1-scale / title-rhythm / CTA-contrast / density airy-balanced-dense>
DNA: <color-roles / type-scale / shape-family / surface-depth / icon-language / imagery-crop / motion-feel>
ValueCarrier: <mechanism + CTA copy observed>
Steal (<=3, structural): <...>
Avoid (<=2, incl. dark-pattern / container-debt): <...>
Informs: <b1-direction-X | b2-§8-tier/hero | b3-grouping>
```
Rules: taxonomy by style-engine names, never invent axes; describe how-it-reads, never mint F/FR/UC (fence 3); pins never become tokens (fence 4).

**3c. Grouping** — closing block of the same `ANALYSIS.md`:
```markdown
## GROUPING — 2-4 groups
- Group <L> "<name>": members <nn,nn> — thesis <one line> — fits <direction/screen> because <reason>
Verdict: <chosen group + what is taken; archived groups + one-line reject reason>
```
No verdict == grouping-missing. Batch slugs: `b1-concept-*` (Stage 3), `b2-onboarding-value-*` + `b3-functional-pattern-*` (Stage 4). Stage 5 reuses groups only, never scouts.

**4. Finalize** — only after the user locks in the group. Apply the verdicts with
`pinterest_finalize.py`: it renames survivors with `_keep` / `_maybe`
suffixes, deletes DROPs, and regenerates `contact_sheet.png` + `downloads.json`
(with a `verdict` field per file). To swap a pick later, download the
replacement by index into `images/` and re-run finalize with updated lists:

```bash
python3 scripts/pinterest_finalize.py <batchdir>/candidates.json --images <batchdir>/images \
  --keep 2,3,4 --maybe 5,7 --drop-rest
```

**5. Cleanup** — after lock-in, delete the working files: `candidates.json`,
`SEARCH-PLAN.md`, `downloads.json`. Keep: `images/` (`*_keep/_maybe` +
`contact_sheet.png`), `SELECTION.md`, `ANALYSIS.md`, brief/synthesis docs.

**5. Report** — folder path, keep/maybe/drop counts, top picks. (Commit only
when the user explicitly asks.)

## Prerequisites

1. Kimi WebBridge daemon: `~/.kimi-webbridge/bin/kimi-webbridge status` →
   `running: true`, `extension_connected: true`. Start if needed.
2. Pinterest login in the browser is optional but improves results.

## Script reference (`scripts/` in this skill dir)

| Script | Purpose | Key flags |
|--------|---------|-----------|
| `pinterest_scout.py` | Drive browser, scroll results, write `candidates.json` | `--limit` (def 24), `--rounds` (def 12), `--sleep`, `--outdir` |
| `pinterest_merge.py` | Merge pool manifests, dedupe by pin_id | `--out` (required) |
| `pinterest_download.py` | Download 736x + rename + contact sheet | `--indices/--ids/--all`, `--thumbs`, `--contact-sheet`, `--prefix`, `--outdir` |
| `pinterest_finalize.py` | Suffix-rename, delete, regenerate sheet+manifest | `--images` (req), `--keep/--maybe/--drop`, `--drop-rest` |

Manifest fields: `index`, `pin_id`, `title`, `thumb_url` (236x), `image_url`
(736x), `pin_url`, `w`, `h`.

## Failure modes

- Empty `candidates.json`: Pinterest showed a consent/login gate. Navigate
  manually once, then re-run.
- Pin pages (`/pin/<id>/`) do not render related grids for automation (empty
  body, zero pin links observed). To find "more like this", describe the
  anchor visual as text queries instead — if a query rediscovers the anchor
  pin itself, the direction is right.
- `extension_connected: false`: open the browser with the extension.
- Slow scrolling missed items: increase `--rounds` / `--sleep`.
- Download 403: re-run (desktop Chrome UA inside); if persistent, fetch via tab.
- Scout already skips promoted/external cards (pins without pin_id are dropped
  during extraction).

## Notes on URL upgrade

Thumbnails are `i.pinimg.com/236x/...`. The download script upgrades to `736x`
by segment replacement — the reliable delivery size. `/originals/` exists for
some pins but is heavier and not guaranteed.
