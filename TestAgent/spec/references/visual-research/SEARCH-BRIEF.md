# SEARCH-BRIEF: design direction for a mood tracker that costs one tap

Built from `spec/01-prd.md` (approved 2026-10-19). `market: skipped` — competitors named by the user, not researched.

## 1. What to find

- The feeling: the moment of use is PER-01 — 11 pm, in bed, phone face-up, feeling flat and unwilling to write a sentence. The screen must feel light, quiet and finished in one gesture; nothing may look like homework.
- The job: record a feeling in a moment of friction (PER-01, PER-03: bus, locked phone, one tap) and, once a week, read one plain sentence that explains the week (PER-02: Sunday morning with coffee).
- The differentiator (PRD §1): a check-in costs one tap and never asks for a note or a tag first; the paid value is interpretation, not the act of recording.
- **Binding steer from the user (2026-10-19): a light interface on a white ground, playful.** Dark-first, cream/beige and heavy-gradient grounds are out of scope for every batch.

## 2. Queries

| # | Batch | Query | Limit |
|---|---|---|---|
| 1 | b1-direction-light-playful | playful light mood tracker ios app design | 12 |
| 2 | b1-direction-light-playful | bright cheerful mobile application interface light mode pastel | 12 |
| 3 | b1-direction-light-playful | friendly rounded illustration mobile app ui light | 12 |
| 4 | b2-direction-tactile-object | physical object metaphor mobile app ui stones tokens | 12 |
| 5 | b2-direction-tactile-object | tactile mood tracker interface design | 12 |
| 6 | b3-direction-editorial-letter | editorial typography mobile app weekly review | 12 |
| 7 | b3-direction-editorial-letter | single sentence insight data storytelling app | 12 |
| 8 | widget target (any batch) | minimal one tap habit check in ios widget | 12 |

## 3. Selection criteria (in order)

1. Expresses the persona's moment of use — a one-gesture, low-friction check-in or a one-sentence reading of a week.
2. iOS-native structure (no web chrome, no Android navigation, no desktop dashboard).
3. Distinct from the named competitors (Daylio's emoji wall and icon grid, Bearable's clinical rows, Finch's mascot game surface, How We Feel's emotion grid): no reward economy, no streak badge, no dashboard of charts.
4. **Light ground (white or near-white) and legible at small sizes** — the user's binding steer; dark-first or coloured-ground images are dropped.
5. Playfulness carried by artwork or a single character, not by decoration on top of controls.
6. No watermark, no ad overlay, resolution above ~20 KB at 736x.

## 4. File conventions

- Home: `spec/references/visual-research/` — this brief plus one folder per batch `b<N>-direction-<slug>/`.
- Inside a batch: `SEARCH-PLAN.md`, `candidates.json`, `_pool_qN/` (deleted after merge), `images/`, `SELECTION.md`, `ANALYSIS.md`.
- Files: `{prefix}_{index:02d}_{sanitized_title}.jpg`; after finalize, survivors carry `_keep` / `_maybe`.
- Pixels stay here: they inform `02-design-direction.md` only and never become an asset or a requirement.
