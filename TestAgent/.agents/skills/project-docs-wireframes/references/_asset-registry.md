# Asset Registry — `wireframes/_asset-registry.md`

> **App-wide image briefs.** One row per image asset the project must produce. Stage 5 (Wireframes) is the **only** stage that mints `AST-XXX`; the assets are produced outside the pipeline (by a person or an image tool) and placed back into the screens at UI Design.
>
> The registry is a **text doc-artifact**, never a binary render. It carries no design tokens: the style contract lives in `Design_Direction.md` §5 imagery and every row cites it.

## Rules

1. **`AST-XXX` is minted here only** (`AST-001`, sequential). Stable — never renumbered, never recycled. An asset keeps its ID even when the screen that places it is renumbered.
2. **Screen-independent identity.** An asset is identified by its own label, not by a screen. App-wide assets (app icon, logo, splash, a shared empty-state illustration) use `placed-on: app-wide`.
3. **Aspect ∈ the DD set.** `aspect` MUST be one of the five values declared in `Design_Direction.md` §5 imagery: `3:4 · 4:3 · 16:9 · 9:16 · 1:1`.
4. **The prompt mirrors the style contract.** `prompt` is produce-ready (paste straight into an image tool) and its style must mirror `Design_Direction.md` §5 imagery; the `style source` column cites that section so drift is checkable. Compose it per the prompt-authoring anatomy in the `project-docs-wireframes` skill (`_prompt-authoring.md`). **Negatives live in the `negative` column, never inline in `prompt`** — an inline "no text, no logo" makes the model render those nouns.
5. **Accessibility is mandatory.** Every row carries either concrete `alt` text or the literal `decorative` (hidden from assistive tech — see the accessibility rules in `_app-wide-patterns.md`).
6. **Role comes from Stage 4.** `role` (`evidence` / `illustration` / `empty-state`) must match the owning screen's `imagery` sub-line in its `FS-XXX` §3.
7. **Every image carrier has a row.** Every FS `§3 imagery:` sub-line with `source: produced` (a missing `source` reads as `produced`) MUST have exactly one registry row, and every image slot drawn in a per-screen file (`NN-[slug].md §C` / `§D`) MUST cite its `AST-XXX`. Machine-checked by the wireframe gate (`asset-carrier-unbriefed`, `asset-missing-row`, `asset-orphan`, `asset-aspect-invalid`, `asset-no-alt`, `asset-no-prompt`, `asset-no-negative`, `asset-no-style-source`).
8. **Onboarding heroes carry the value argument.** An onboarding hero uses `role: evidence` when the image carries the screen's value proof (preferred — the hero-as-evidence carve-out), else `illustration`; `placed-on` names the onboarding `WF-XXX §G hero` scope. Contract: `skills/project-docs-feature-screens/references/_onboarding.md` §4.

## Registry

| Asset | placed-on | screen | role | aspect | prompt | negative | style source | alt | variants | delivery | status |
|-------|-----------|--------|------|--------|--------|----------|--------------|-----|----------|----------|--------|

**Status values**: `planned` → `prompt-ready` → `generated` → `placed`.

### Example row (format reference — a fenced sample, never data)

```text
| AST-001 | WF-013 §C hero | FS-005 | evidence | 16:9 | Flat on-brand illustration, calm editorial desk, muted warm palette, subject left-of-center for text overlay | text, letters, logo, watermark, people, photorealistic detail | Design_Direction.md §5 imagery | Illustration of a calm desk with a notebook | light, dark, @2x/@3x | SVG | planned |
```

---

**File Version**: 1.0
**Maintainer**: Designer (cross-stage assets)
