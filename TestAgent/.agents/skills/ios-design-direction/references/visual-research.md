# Visual research for a design direction

Directions are drafted from evidence, not from a model's default taste. Step 0 of this skill always runs the `pinterest-scout` skill first; the rules here say how to brief it, where its output lives, and how its findings turn into `DD` and `TOK`. The binding rules are in `spec-conventions.md` section 13 — this file explains how to apply them.

## 1. Pre-flight (fail-closed)

```bash
~/.kimi-webbridge/bin/kimi-webbridge status
```

Not running → stop. Tell the user to start the Kimi WebBridge daemon and re-run the step. Do not draft brand spirit, directions, principles or tokens without research, and do not substitute images "from memory". `trace.py scan` fails the design direction when no finished batch is cited.

## 2. Brief

Write the brief before opening the browser (pinterest-scout's golden rule). Build it only from approved upstream files:

| Brief field | Source |
|---|---|
| What to find — the feeling and the job | `01-prd` personas (moment of use, mood), `## 1. Overview` differentiator |
| What to avoid | `00-market` competitor weaknesses (or user-named competitors when `market: skipped`) |
| Platform | `01-prd` `targets:` — add a query per optional target (watch faces, widget stacks, share sheets) |
| Selection criteria (in order) | 1. expresses the persona's moment of use · 2. iOS-native structure (no web/Android chrome) · 3. distinct from the named competitors · 4. legible at small sizes and in dark mode · 5. no watermark |

Queries describe the job and the feeling, never a competitor's name ("calm evening journal app ios", "one-tap habit check-in ios dark mode"). At least 2 synonym queries per batch.

## 3. Batches and home

- One batch per anticipated direction cluster, at least one batch in total: `spec/references/visual-research/b1-direction-<slug>/`, `b2-direction-<slug>/`, …
- Run pinterest-scout with that folder as its batch home (`--outdir`, `--images` paths). Inside each batch it writes `SEARCH-PLAN.md`, `candidates.json`, `images/`, `SELECTION.md`, `ANALYSIS.md`; the shared `SEARCH-BRIEF.md` sits in `spec/references/visual-research/`.
- After the user confirms the shortlist and pinterest-scout finalises, the batch keeps `SELECTION.md`, `ANALYSIS.md` and `images/*_keep.jpg` / `*_maybe.jpg`.

A batch counts as finished only when `SELECTION.md` has at least one `KEEP` row and `ANALYSIS.md` ends its `## GROUPING` section with a `Verdict:` line. `trace.py` checks both.

## 4. Reading the style cards

Each kept image has a style card in `ANALYSIS.md`:

| Field | What it tells the direction | Where it lands |
|---|---|---|
| Archetype | Which screen job the reference shows (names from `style-vocabulary.md` section 1) | Context only — never a screen spec |
| Layout | Header, hero ratio, section order, list vs grid, CTA placement, navigation | Structural bet and anti-default checklist of a direction |
| Hierarchy | Title scale, title rhythm, CTA contrast, density | `DD` arbitration sentences, `type.*` roles |
| DNA | Color roles, type scale, shape family, surface depth, icon language, imagery crop, motion feel | `TOK` groups (`color.*`, `type.*`, `shape.*`, `material.*`, `elevation.*`, `icon.*`, `imagery.*`, `motion.*`) |
| ValueCarrier | The mechanism that makes the value visible, and the CTA copy | Identity Statement signatures |
| Steal (≤ 3, structural) | Devices worth adopting | Signature motifs, `DD` Do lines |
| Avoid (≤ 2) | Dark patterns, container debt | `DD` Don't lines, anti-goals |
| Informs | Which direction this keep feeds | `informed-by:` cites |

The `## GROUPING` section clusters keeps into 2–4 groups with a thesis each and closes with a verdict. Each proposed direction is built on one group.

## 5. Citing

Every direction, the Identity Statement and every `DD` that comes from research carries:

```markdown
informed-by: references/visual-research/b1-direction-calm/ANALYSIS.md#G2
```

`G2` is the group label in that batch's GROUPING section. A bare pin URL is not a cite. Cite at least one batch in `## 2. Visual positioning`.

## 6. Fences (spec-conventions 13)

1. Pixels inform this step only. Later steps read `DD` / `TOK`, never images.
2. Never a source of behavior. A reference never adds, removes or reprioritises a feature, block or requirement. If an image suggests a missing feature, record a `CR` against the PRD.
3. Not an asset. Downloaded pins are study material; product imagery comes from original briefs.
4. Not evidence. Pins never become `MKT`; each `SELECTION.md` row keeps `pin_url` and collected date.
5. Principles, not pixels. Turn a card into a rule ("accent is reserved for the single primary action") or a token role, never a copied value.

## 7. Weak vs strong extraction

Weak: "rounded cards, soft colors, nice typography".

Strong: "Keeps 03, 07 and 11 separate groups by tonal surface instead of borders; the title is oversized relative to body copy; accent appears only on the commit action" → `DD` "One accent, one meaning" + `TOK` `material.tonal`, `type.display`.

The strong version states behavior and relationships, so it generalises to screens nobody has drawn yet.
