# Asset Registry — `wireframes/_asset-registry.md`

> **App-wide image briefs.** One block per image asset the project must produce. Stage 5 (Wireframes) is the **only** stage that mints `AST-XXX`; the assets are produced outside the pipeline (by a person or an image tool) and placed back into the screens at UI Design.
>
> The registry is a **text doc-artifact**, never a binary render. It carries no design tokens: the style contract lives in `Design_Direction.md` §5 imagery and every block cites it.

## Rules

1. **`AST-XXX` is minted here only** (`AST-001`, sequential). Stable — never renumbered, never recycled. An asset keeps its ID even when the screen that places it is renumbered.
2. **Screen-independent identity.** An asset is identified by its own label, not by a screen. App-wide assets (app icon, logo, splash, a shared empty-state illustration) use `placed-on: app-wide`.
3. **Aspect ∈ the DD set.** `aspect` MUST be one of the five values declared in `Design_Direction.md` §5 imagery: `3:4 · 4:3 · 16:9 · 9:16 · 1:1`.
4. **The prompt mirrors the style contract.** `prompt` is produce-ready (paste straight into an image tool) and its style must mirror `Design_Direction.md` §5 imagery; the `style source` field cites that section so drift is checkable. Compose it per the prompt-authoring anatomy in the `project-docs-wireframes` skill (`_prompt-authoring.md`). **Negatives live in the `negative` field, never inline in `prompt`** — an inline "no text, no logo" makes the model render those nouns.
5. **Accessibility is mandatory.** Every block carries either concrete `alt` text or the literal `decorative` (hidden from assistive tech — see the accessibility rules in `_app-wide-patterns.md`).
6. **Role comes from Stage 4.** `role` (`evidence` / `illustration` / `empty-state`) must match the owning screen's `imagery` sub-line in its `FS-XXX` §3.
7. **Every image carrier has a block.** Every FS `§3 imagery:` sub-line with `source: produced` (a missing `source` reads as `produced`) MUST have exactly one registry block, and every image slot drawn in a per-screen file (`NN-[slug].md §C` / `§D`) MUST cite its `AST-XXX`. Machine-checked by the wireframe gate (`asset-carrier-unbriefed`, `asset-missing-row`, `asset-orphan`, `asset-aspect-invalid`, `asset-no-alt`, `asset-no-prompt`, `asset-no-negative`, `asset-no-style-source`, `asset-no-placement`).
8. **Onboarding heroes carry the value argument.** An onboarding hero uses `role: evidence` when the image carries the screen's value proof (preferred — the hero-as-evidence carve-out), else `illustration`; `placed-on` names the onboarding `WF-XXX §G hero` scope. Contract: `skills/project-docs-feature-screens/references/_onboarding.md` §4.
9. **Placement is decided here, not at render time (the most important field when the image meets the screen).** Every block carries `placement:` with one of two values — writing `full-bleed` / `full-width` without the math is a fail:
   - `placement: cover-crop <file W>×<file H> → <slot W>×844 budget` — for texture/background images. Scale to COVER the slot, crop the sides, bleed through the safe area. Record the real file dimensions (measured BEFORE advising, never after) and the crop math. Example: `cover-crop 1024×1024 → 390×844, scale 844/1024 = 0.82, crop 227pt per side`. FIT on a texture is forbidden — it leaves bands and seams.
   - `placement: aspect-lock <slot W>×<slot H>, file <W>×<H>` — for content images. `slot_h = slot_w × aspect`; shrink width to fit the 844 budget, never fix the slot then crop the image. Example: `aspect-lock 300×403, file 896×1200 (3:4)`.
10. **Background blend is a pre-decision, not a post-fix.** An image whose background differs from the screen background MUST declare one of: `blend: edge-to-edge` (image bleeds to the screen edges — no visible seam) or `blend: tone-match <hex>` (screen background set to the image tone — no sticker edge). A placed image with its own background on a different screen tone and neither declaration fails review. Measure the file, read its background hex, write it down BEFORE placing.

## Registry

One `##` block per asset, fields top-down in this order (prompt and image-adjacent, copy-friendly):

```text
## AST-001 — <short label>

placed-on: WF-013 §C hero
screen: FS-005
role: evidence
aspect: 16:9
placement: aspect-lock 300×403, file 896×1200 (3:4)
blend: tone-match #F5EFE4

prompt:
Flat vector spot illustration, restrained duotone on warm paper #F5EFE4,
seven rounded-square tiles stacked in one vertical column, clearly separate
raised objects with visible edge shadows; static; vertical 3:4 framing

negative:
text, letters, logo, watermark, people, photorealistic detail

style source: Design_Direction.md §5 imagery
alt: Illustration of a calm desk with a notebook
variants: light, dark, @2x/@3x
delivery: SVG
status: planned
```

**Status values**: `planned` → `prompt-ready` → `generated` → `placed`.

Field notes: `prompt:` and `negative:` take multi-line values (all indented lines until the next field belong to them). `placement:` is REQUIRED (gate `asset-no-placement`); `blend:` is REQUIRED whenever the image background differs from the screen background. Legacy single-row pipe tables (`| AST-001 | ...`) still validate content checks — but carry no placement/blend, so any pipe-table asset with a background or slot constraint fails `asset-no-placement` until migrated to blocks.

**File Version**: 2.1 (block format + placement/blend)
**Maintainer**: Designer (cross-stage assets)

