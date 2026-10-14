# Asset Registry — `wireframes/_asset-registry.md`

> **App-wide image briefs.** Stage 5 (Wireframes) is the **only** stage that mints `AST-XXX`. This project mints **five** assets at Stage 5: `AST-001` (app-wide empty-state spot illustration) + `AST-002..005` (3:4 onboarding heroes). Two FS §3 carriers (FS-013, FS-028) resolve to live-data UI via the gate-sanctioned `source: in-app` marker — recorded with reasons in Coverage below, never silently skipped.
>
> The registry is a **text doc-artifact**, never a binary render. It carries no design tokens: the style contract lives in `Design_Direction.md` §5 imagery and every future row cites it.

## Rules

1. **`AST-XXX` is minted here only** (`AST-001`, sequential). Stable — never renumbered, never recycled.
2. **Screen-independent identity.** App-wide assets use `placed-on: app-wide`.
3. **Aspect ∈ the DD set** (`3:4 · 4:3 · 16:9 · 9:16 · 1:1` per `Design_Direction.md` §5 imagery).
4. **The prompt mirrors the style contract** and the `style source` column cites `Design_Direction.md` §5 imagery.
5. **Accessibility is mandatory.** Every row carries concrete `alt` text or the literal `decorative`.
6. **Role comes from Stage 4** and must match the owning screen's `FS-XXX` §3 `imagery` sub-line.
7. **Every image slot has a row.** Machine-checked by the wireframe gate.

## Registry

| Asset | placed-on | screen | role | aspect | prompt | style source | alt | variants | delivery | status |
|-------|-----------|--------|------|--------|--------|--------------|-----|----------|----------|--------|
| AST-001 | app-wide | — | empty-state | 1:1 | An unfilled week-grid of seven rounded empty cells with one dashed blank frame at the today position and small reel-tick marks along one edge, generous empty paper surrounding the grid; restrained tonal spot illustration, warm paper with duotone accent wash at low opacity, soft daylight, center-safe focal point; square 1:1 format; provide light and dark renditions at @2x and @3x; no baked-in text, no logo, no watermark, no people, no photorealistic detail | Design_Direction.md §5 imagery | Empty week grid with one dashed blank frame marking today | light, dark, @2x/@3x | SVG | planned |
| AST-002 | WF-002 §G hero | FS-002 | illustration | 3:4 | A filled week of seven rounded mood-frame cells ascending toward a soft morning light at the top, small reel-tick marks trailing below the last cell, generous empty paper above the light for the neighboring promise line; restrained tonal spot illustration, warm paper with duotone accent wash at low opacity, soft daylight, center-safe focal point; vertical 3:4 format; provide light and dark renditions at @2x and @3x; no baked-in text, no logo, no watermark, no people, no photorealistic detail | Design_Direction.md §5 imagery | Filled week ascending toward morning light | light, dark, @2x/@3x | SVG | planned |
| AST-003 | WF-029 §G hero | FS-029 | illustration | 3:4 | Scattered single day-cells on the left resolving into an ordered monthly color field on the right, one dashed blank frame at the boundary between scatter and order, generous empty paper around the transformation; restrained tonal spot illustration, warm paper with duotone accent wash at low opacity, soft daylight, center-safe focal point; vertical 3:4 format; provide light and dark renditions at @2x and @3x; no baked-in text, no logo, no watermark, no people, no photorealistic detail | Design_Direction.md §5 imagery | Scattered days resolving into an ordered monthly field | light, dark, @2x/@3x | SVG | planned |
| AST-004 | WF-032 §G hero | FS-032 | illustration | 3:4 | One single day-reel shown three times side by side, each wearing a different tonal mood (dawn, daylight, dusk), aligned on a common baseline with generous empty paper above for the neighboring headline; restrained tonal spot illustration, warm paper with duotone accent wash at low opacity, soft daylight, center-safe focal point; vertical 3:4 format; provide light and dark renditions at @2x and @3x; no baked-in text, no logo, no watermark, no people, no photorealistic detail | Design_Direction.md §5 imagery | One reel wearing three tonal moods side by side | light, dark, @2x/@3x | SVG | planned |
| AST-005 | WF-034 §G hero | FS-034 | illustration | 3:4 | A wooden letter shelf filling with dated envelopes above an open blank today card, one envelope glowing softly at the shelf edge, generous empty paper below for the neighboring handoff control; restrained tonal spot illustration, warm paper with duotone accent wash at low opacity, soft daylight, center-safe focal point; vertical 3:4 format; provide light and dark renditions at @2x and @3x; no baked-in text, no logo, no watermark, no people, no photorealistic detail | Design_Direction.md §5 imagery | Letter shelf filling above an open today card | light, dark, @2x/@3x | SVG | planned |

**Status values**: `planned` → `prompt-ready` → `generated` → `placed`.

## Coverage — every FS §3 imagery role resolved (no silent skips)

| FS §3 imagery role | Disposition | Reason |
|---|---|---|
| FS-002 reel preview strip (`evidence`) | superseded — hero style replaced the strip (USER REVISION 2026-10-14); see Welcome hero row below | Strip removed from FS-002 §3; live-data proof moved to FS-029 |
| FS-013 locked-letter preview (`evidence`) | `source: in-app`, no AST | Live letter row under a sealed treatment — composed from user data (marker on the FS line) |
| FS-028 sample week (`empty-state`) | `source: in-app`, no AST | Live components on a sample dataset mirroring the real reel (WF-028 §F Gestalt rationale; marker on the FS line) |
| Empty scaffolds on WF-008 / WF-010 / WF-013 | AST-001 (app-wide) | DD §5 hierarchy secondary = spot illustrations in empty states; one shared illustration, cited in each scaffold's §G empty-state line |
| FS-002 Welcome hero (`illustration`) | AST-002 (WF-002 §G hero) | 3:4 hero carries the promise proof; style per DD §5 tertiary (USER REVISION 2026-10-14) |
| FS-029 Value hero (`illustration`) | AST-003 (WF-029 §G hero) | 3:4 hero carries the proof; live counts beside it keep the claim verifiable |
| FS-032 teaser hero (`illustration`) | AST-004 (WF-032 §G hero) | 3:4 hero carries Premium breadth; sampler beneath keeps taste decidable |
| FS-034 arrival hero (`illustration`) | AST-005 (WF-034 §G hero) | 3:4 hero carries the arrival feeling; shelf preview beneath keeps arrival truthful |

---

**File Version**: 1.0
**Maintainer**: Designer (cross-stage assets)
