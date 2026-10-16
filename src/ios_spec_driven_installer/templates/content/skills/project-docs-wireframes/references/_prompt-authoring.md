# Prompt Authoring — image briefs (`AST-XXX`)

> **How to write the `prompt` and `negative` fields of each `_asset-registry.md` block.** Read this when composing asset briefs at Stage 5. The prompt is produce-ready: paste it straight into an image tool and it should land on the first run. It is a *brief*, not a design token — its medium and style come from `Design_Direction.md` §5 imagery, and the `style source` field cites that section so drift is checkable.

## Knowledge library (invoke)
- **`generating-oneshot-image-prompts`** — the one-shot prompt craft. Follow its 9-step procedure (need → style-ref → aspect rules → fill/margin → assemble → typography → modes → tool format → validation loop) and its output contract (exactly ONE code block + ≤3 lines notes). Its Step 9 validation loop is the acceptance test for every prompt here.
- **Style catalog (pick ONE card per brief)** — `_style-catalog-index.md` + `_style-flat-scenic.md` / `_style-flat-spot.md` / `_style-flat-duo.md` / `_style-flat-line.md` / `_style-flat-sticker.md` / `_style-flat-workplace.md` / `_style-flat-doodle.md` / `_style-flat-editorial.md`. Same lock mechanism as DD §5 (verbatim open, hex provenance) in a different idiom: scenic for onboarding heroes with a human actor (default), spot for object-only payoffs/empty states, duo for data-carrying insight surfaces, line for brand/symbolic marks, sticker for achievement badges and compact seals, workplace for B2B/productivity vignettes with a realistic figure, doodle for learning/idea moments with hand-ink sketch, editorial for cozy reading/journal vignettes on paper grain. At most TWO cards per screen-flow (hero + supporting); never three or more in one flow. The card's `style source` cites the card file + `§Lock` (the gate accepts a DD §5 lock or a catalog card lock). You will add cards here over time — one file per style, same shape (Lock / Composition language / Negative / Palette).
  - **Medium override (mandatory).** That skill defaults to *editorial photography / concept art*. `Design_Direction.md` §5 decides the medium — when DD §5 says *flat vector spot illustration*, that wins and the photography framing (focal length, aperture, depth of field, bokeh) does **not** apply. Take the skill's *structure and spatial discipline*, never its default medium.
  - **Negatives are isolated.** The skill keeps exclusions in a Negative block; here that is the `negative` field — **never inline in `prompt`** (an inline "no text, no logo, no people" makes the model render those nouns).

## Inputs
- `Design_Direction.md` §5 imagery — the style contract (imagery type, crop/aspect, treatment, palette, hierarchy). **Read this sub-section only** — the rest of §§4–5 stays unread at Stage 5.
- The owning `FS-XXX` §3 `imagery` sub-line — the role (`evidence` / `illustration` / `empty-state`) + the alt-intent.
- The wireframe slot (`NN-[slug].md §C` / `§D`) — placement, focal point, and the region reserved for overlay content.
- The row's `aspect` (∈ the DD §5 set) and `variants`.

## Anatomy — five layers, highest priority first (mirrors the library's formula)
1. **Medium & style** — lead with the medium (flat vector spot illustration / tonal duotone / photography), then the DD §5 palette and treatment.
2. **Subject & state — pictorial nouns.** What the image *shows*, in visual terms, plus its state (a flat illustration is `static`; say so, never invent an action). Banned: product jargon without a picture ("reel-tick marks", "mood-frame cells"); required: concrete shapes ("seven rounded-square tiles in one vertical column, each a flat fill of a distinct muted hue").
3. **Composition & framing** — the per-aspect directives from the library's Step 3, plus the slot's focal point and the **empty region stated geometrically** ("subject in the lower two-thirds, clean empty upper third") — never by UI reference.
4. **Environment & depth** — for flat illustration: "flat paper surface, single flat plane"; for photographic DD §5 types: foreground / mid-ground / background separation.
5. **Lighting & colour** — light direction and quality, plus the concrete DD §5 palette (name the values, not "the accent").

**`negative` field** — the isolated exclusions: baked-in text, letters, logo, watermark, people, faces, photorealistic detail, drop shadow, extra limbs, etc. `prompt` itself stays **all-affirmative**.

## Rules
- **Self-contained (copy-paste once).** `prompt` + `negative` are everything the image tool needs — no external references (`per DD §5`, `see Design_Direction`, `per spec`, `same as screen X`). Medium, palette values (concrete hex/names), treatment, aspect, background, lighting must be literal inside the block. Whoever holds the block pastes straight into the tool, opening no other file.
- **Lock the background (no background drift).** Every prompt states: background type (flat paper / gradient wash / scene), concrete background color (hex or DD §5 palette name written out), texture/depth (`flat paper surface, single flat plane` or foreground/mid-ground/background separation), geometric safe region (where the subject sits, where the empty area is, inset %). Phrase it affirmatively — `no depth` contains the word `no` and fails the zero-"no" rule; describe the flat surface itself.
- **Lock the figure (no figure drift).** Subject = countable pictorial nouns (count + shape + arrangement + per-part color), pose/action state (static work says `static`), aspect-bound framing (`vertical 3:4 framing`, focal point, geometric empty region). No UI references (`for the headline`, `neighbouring button`).
- **Lock the style (no style drift).** The first line of every prompt is the DD §5 `Style lock block` copied **verbatim** (medium + treatment + palette with hex + surface/canvas rules; the wireframe gate fails `asset-style-drift` when it is absent). Never a paraphrase, never `on-brand`, `app palette`, `modern style`, or a cite to the section. A palette/treatment absent from DD §5 is style drift → rewrite.
- **Deterministic.** Same inputs → same prompt; no improvisation.
- **Machine-checked fields.** The gate reads the block, fail-closed: `asset-prompt-no-background` (the prompt states no `#hex`), `asset-inline-negative` (a `no`/`not`/`without`/`never` in the prompt), `asset-ui-leak` (a bare `screen`/`button`/`navbar`/`headline`/`label`/`caption`), `asset-no-blend` (no `edge-to-edge` / `tone-match #hex`), `asset-blend-drift` (a `tone-match` hex the DD §5 does not declare — the app background is immutable), `asset-no-style-source` (no §5 cite).
- **No invented subject.** The subject traces to the screen's evidence role; never add an element the screen does not carry.
- **Medium and style are not free.** Both mirror `Design_Direction.md` §5 imagery; never invent a medium, palette, or treatment — but copy the concrete values into the prompt, never cite the section name.
- **Pictorial, not conceptual.** If a term names a product concept, translate it into shapes / arrangement / colour before it enters the prompt.
- **No letter-suggesting words without an affirmative no-text shape (lesson 1).** Words like `headline`, `label`, `caption`, `title block`, `quote`, `sign` make the model render real letters even when `negative` bans text — the negative block alone does NOT suppress them. Either avoid the word entirely, or bind it to a **textless shape in the SAME sentence**: `a headline shape rendered as solid bars`. The binding words are `shape` / `bars` / `blocks` / `silhouette` / `redacted`, and the sentence stays affirmative (the gate fails `asset-ui-leak` on a bare UI noun, and `asset-inline-negative` on any `no` / `not` / `without` / `never`).
- **Subject must read as a separate raised object (lesson 2).** A weak `resting on` gets swallowed — the model merges the subject into the surface. Force separation: `clearly a separate raised object resting ON the surface, visible edge shadow, distinct silhouette against the background`. If the subject cannot be described as detachable from the background, the brief is wrong.
- **No contradictory directives (lesson 3).** `filling the entire frame` + `clean negative space around the perimeter` in one brief fight each other — the model picks one, usually the wrong one. One spatial thesis per brief: either full-bleed (then say what crops) or contained (then state the margin %). Scan every brief for two spatial claims before finalizing.
- **All-affirmative `prompt`; negatives isolated** in the `negative` field — no "no …" clause inside `prompt` (exception: the affirmative no-text shape above, which states what IS there — bars, not letters — rather than what is absent).
- **No layout coupling.** Never write UI references ("for the neighbouring promise line"); describe the empty region geometrically.
- **No keyword soup.** No "8k / masterpiece / ultra HD / hyper-realistic / trending on ArtStation".
- **One prompt per `AST-XXX`.** Variants are fields, not new blocks.
- **English.**

## Anti-patterns
| Don't | Why |
|---|---|
| "beautiful / modern / nice illustration" | taste words, no instruction |
| product jargon without a picture ("reel-tick", "mood-frame") | the model renders a wrong plausible thing |
| "empty space for the headline button" | layout coupling — the model cannot honour UI |
| inline negatives in `prompt` | the model renders the nouns (library Gotcha #4) |
| "8k, masterpiece, ultra HD" | keyword soup (library Gotcha #2) |
| a subject unconnected to the screen's role | invents content |
| a palette / treatment absent from DD §5 | style drift |
| `per DD §5` / `on-brand` / `app palette` / `modern style` inside `prompt` | external reference — tool cannot resolve, background/style drifts |
| missing background type or hex | background drifts run-to-run |
| missing count/shape/arrangement of subject | figure drifts run-to-run |
| bare `headline` / `label` / `caption` / `title` / `quote` / `sign` in `prompt` | model renders real letters despite `negative` — bind to a textless shape or drop the word |
| `filling the entire frame` + `negative space` in one brief | contradictory spatial directives — model picks one, usually wrong |
| weak `resting on` / `placed on` with no separation language | subject swallowed into background — force raised-object + edge shadow |

## Definition of ready — tick every line BEFORE generating

- [ ] `aspect` ∈ the DD §5 set, and `placement` is typed with numbers: `cover-crop <file W>×<file H> → <slot W>×<slot H>` (texture/background) or `aspect-lock <slot W>×<slot H>, file <file W>×<file H>` (content, file at @3x — `@2x` only when `variants` says so)
- [ ] slot width read from the screen's `§C`/`§D` slot; `slot_h = slot_w × aspect` computed, never the file cropped to a fixed slot
- [ ] `prompt` opens with the DD §5 `Style lock block`, copied verbatim (medium + treatment + palette hex)
- [ ] background stated: type (flat paper / gradient wash / scene) + concrete `#hex` + surface rule — every colour comes from the DD §5 palette
- [ ] safe region stated geometrically (subject position + empty area + inset %) — no UI reference
- [ ] subject = countable pictorial nouns (count + shape + arrangement + per-part colour), and `static` where it does not move
- [ ] exactly one spatial thesis (full-bleed or contained — never both)
- [ ] `negative` holds every exclusion; the prompt stays affirmative (no `no` / `not` / `without` / `never`)
- [ ] `blend` decided: `edge-to-edge`, or `tone-match <hex>` with a hex the DD §5 declares
- [ ] `role` matches the owning `FS-XXX §3 imagery` line, with `alt` text or `decorative`

## After generating — before `status: placed`

- [ ] measure the delivered file: real `W×H`, the @3x pixel target (or the declared @2x), and that the ratio still matches `aspect`
- [ ] sample the delivered background hex and confirm it is the hex the prompt locked — a drifted background is regenerated, never tone-matched onto the app
- [ ] write the measured numbers back into `placement` / `blend` and only then set `status: placed` (a block whose numbers were never measured stays `generated`)

## Worked example (real block — copy `prompt:` + `negative:` and run)

```text
## AST-002 — Seven tiles rising

placed-on: WF-002 §G hero
screen: FS-002
role: illustration
aspect: 3:4
placement: aspect-lock 300×403, file 900×1209 (3:4)
blend: tone-match #F5EFE4

prompt:
Flat vector spot illustration, restrained duotone on warm paper #F5EFE4,
muted clay #C4744E and sage #8AA08A fills; seven rounded-square tiles stacked
in one vertical column, the top tile brightest, each a flat fill of a distinct
muted hue; static; vertical 3:4 framing, subject in the lower two-thirds with
a clean empty upper third, centred with an 8% safe inset; flat paper surface, single flat plane;
duotone wash at ≤12% over warm paper, soft even light

negative:
text, letters, numbers, logo, watermark, people, faces, photorealistic detail,
drop shadow, gradient mesh, 3D bevel

style source: Design_Direction.md §5 imagery
alt: Seven mood tiles rising to a bright top
variants: light, dark, @2x/@3x
delivery: SVG
status: prompt-ready
```

Self-check before finalizing a block: delete `style source:` — can a stranger holding only `prompt` + `negative` still generate the right background/figure/style? If not → literals missing, rewrite.

---

**File Version**: 1.2 (style lock + machine-checked fields + definition of ready)
**Maintainer**: Designer (asset briefs)
