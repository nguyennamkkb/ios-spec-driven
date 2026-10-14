# Prompt Authoring — image briefs (`AST-XXX`)

> **How to write the `prompt` and `negative` columns of `_asset-registry.md`.** Read this when composing asset briefs at Stage 5. The prompt is produce-ready: paste it straight into an image tool and it should land on the first run. It is a *brief*, not a design token — its medium and style come from `Design_Direction.md` §5 imagery, and the `style source` column cites that section so drift is checkable.

## Knowledge library (invoke)
- **`generating-oneshot-image-prompts`** — the one-shot prompt craft. Adopt its **6-layer formula** (Layer 1 Medium & Style first → … → Layer 6 lighting / colour) and its **per-aspect framing directives** (its Step 1 table). Its Step-4 validation checklist is the acceptance test for every prompt here.
  - **Medium override (mandatory).** That skill defaults to *editorial photography / concept art*. `Design_Direction.md` §5 decides the medium — when DD §5 says *flat vector spot illustration*, that wins and the photography framing (focal length, aperture, depth of field, bokeh) does **not** apply. Take the skill's *structure and spatial discipline*, never its default medium.
  - **Negatives are isolated.** The skill keeps exclusions in a Negative block; here that is the `negative` column — **never inline in `prompt`** (an inline "no text, no logo, no people" makes the model render those nouns).

## Inputs
- `Design_Direction.md` §5 imagery — the style contract (imagery type, crop/aspect, treatment, palette, hierarchy). **Read this sub-section only** — the rest of §§4–5 stays unread at Stage 5.
- The owning `FS-XXX` §3 `imagery` sub-line — the role (`evidence` / `illustration` / `empty-state`) + the alt-intent.
- The wireframe slot (`NN-[slug].md §C` / `§D`) — placement, focal point, and the region reserved for overlay content.
- The row's `aspect` (∈ the DD §5 set) and `variants`.

## Anatomy — six layers, highest priority first (mirrors the library's formula)
1. **Medium & style** — lead with the medium (flat vector spot illustration / tonal duotone / photography), then the DD §5 palette and treatment.
2. **Subject — pictorial nouns.** What the image *shows*, in visual terms. Banned: product jargon without a picture ("reel-tick marks", "mood-frame cells"); required: concrete shapes ("seven rounded-square tiles in one vertical column, each a flat fill of a distinct muted hue").
3. **Action / pose** — only when the subject moves; a flat illustration is static (say so; never invent an action).
4. **Composition & framing** — the per-aspect directives from the library's Step 1, plus the slot's focal point and the **empty region stated geometrically** ("subject in the lower two-thirds, clean empty upper third") — never by UI reference.
5. **Environment & depth** — for flat illustration: "flat paper, no depth"; for photographic DD §5 types: foreground / mid-ground / background separation.
6. **Lighting & colour** — light direction and quality, plus the concrete DD §5 palette (name the values, not "the accent").

**`negative` column** — the isolated exclusions: baked-in text, letters, logo, watermark, people, faces, photorealistic detail, drop shadow, extra limbs, etc. `prompt` itself stays **all-affirmative**.

## Rules
- **Deterministic.** Same inputs → same prompt; no improvisation.
- **No invented subject.** The subject traces to the screen's evidence role; never add an element the screen does not carry.
- **Medium and style are not free.** Both mirror `Design_Direction.md` §5 imagery; never invent a medium, palette, or treatment.
- **Pictorial, not conceptual.** If a term names a product concept, translate it into shapes / arrangement / colour before it enters the prompt.
- **All-affirmative `prompt`; negatives isolated** in the `negative` column — no "no …" clause inside `prompt`.
- **No layout coupling.** Never write UI references ("for the neighbouring promise line"); describe the empty region geometrically.
- **No keyword soup.** No "8k / masterpiece / ultra HD / hyper-realistic / trending on ArtStation".
- **One prompt per `AST-XXX`.** Variants are columns, not new rows.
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

## Worked example
Row (flat illustration, 3:4):
`AST-002 · WF-002 §G hero · FS-002 · illustration · 3:4 · prompt · negative · Design_Direction.md §5 imagery · alt "seven mood tiles rising to a bright top" · light, dark, @2x/@3x · SVG · planned`

Prompt: *"Flat vector spot illustration, restrained duotone; seven rounded-square tiles stacked in one vertical column, the top tile brightest, each a flat fill of a distinct muted hue; static; vertical 3:4 framing, subject in the lower two-thirds with a clean empty upper third, centred with an 8% safe inset; flat paper, no depth; duotone wash at ≤12% over warm paper, soft even light; palette values per DD §5."*

Negative: *"text, letters, numbers, logo, watermark, people, faces, photorealistic detail, drop shadow, gradient mesh, 3D bevel."*

---

**File Version**: 1.0
**Maintainer**: Designer (asset briefs)
