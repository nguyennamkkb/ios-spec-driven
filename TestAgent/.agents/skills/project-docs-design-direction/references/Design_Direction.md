# [Project Name] — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

≥3 structurally distinct product directions (interaction metaphor / navigation model / mental model — never reskins) + anti-default-pattern evidence (no tab-bar/list-detail/template start without 2 documented rejected alternatives). Each direction carries ≥1 quantified anti-goal (a measurable prohibition — prose like "modern, minimal, smooth" does not count).

### Concept-A: [name]
- **Interaction metaphor**: [..]
- **Navigation model**: [..]
- **Mental model**: [..]
- **Anti-goal (quantified, ≥1 per direction)**: [a measurable prohibition, e.g. "no more than 2 font families" — "modern, minimal, smooth" is not an anti-goal]
- **Entry & first-value moment**: [cold start → first value ≤N taps/seconds; splash yes/no + why; personalization yes/no + what data it collects]
- **PRD research anchors + UC coverage**: [..]

### Concept-B: [name]
[Same structure]

### Concept-C: [name]
[Same structure]

### Concept-D: [name] — optional; use only when the selected direction is synthesized
[Same structure. A synthesized direction (drawing the navigation model of one concept + the gesture of another) is a real direction, not a reskin — record it like any other and reject/archive it explicitly if it loses.]

**Selected direction**: [Concept-X — recorded by orchestrator as `concept_direction` after explicit user choice. If the selection is synthesized, say which concepts it draws from. **Count the directions once and state the same number everywhere in this file** — "three directions" in §1 and four sections below is a self-contradiction. Post-selection: §1 keeps ONLY the winner's full body; non-selected directions are reduced to one-line rows in §3 — no second full direction body may remain here.]

---

## §2. Identity Statement

[One paragraph: the product's own character vs the top-3 competitors from PRD research. Binding input for WF composition, UI direction, design validation.]

**Design reference (user-supplied, binding for §§4–5 UI direction only — MUST NOT alter §§1–3 rules; omit this block when no reference supplied):** [ref name] — files under `specs/[project-name]/references/` ([filenames], [N] screens: [what each shows]). Visual principles extracted per screen (applied to the selected concept): [..]. OUT of PRD scope — must NOT copy: [foreign IA/tabs/behaviors + PRD scope citation]. Layout/composition patterns from the reference are OUT by default — admissible only with a written reason they fit the winner's navigation model.

**3 signature elements:**
1. [..]
2. [..]
3. [..]

---

## §2A. Functional orientation (direction level)

> Binding principles only: each PRD §5 group gets a role in the concept + hard constraints. Input/output/rule detail belongs to Stage 6 FR — a row needing mechanism detail is a downstream leak.

| # | Group (PRD §5) | Role in [concept] | Binding principle |
|---|---------------|---------------------------|--------------------|
| F1 | [group] | [backbone / reward / safety net / ...] | [limits, prohibitions, performance floors] |

**Build priority:** [F.. → F.. → ...].

## §2B. Arrangement orientation (direction level)

> Frame only: which regions exist, what wins attention, max taps. Per-screen sections/fields/actions belong to Stage 4 FS + Stage 5 WF.

**Screen frame (from [navigation model] + [ref layout grammar if any]):**
1. **[Region]** — [job in one line].

**Attention law (binding):** [strict ordering, e.g. mascot + headline/CTA > chip > chart/list]. Exceptions: [paywall/error/crisis may win when present].
**First-run order:** [splash/onboarding attention order when it differs from normal state; omit only with a no-entry reason].

**Touch rules:** [core action ≤N taps from Home; ...].

---

### EI Annex — Experience Intents allocated at this stage

`EI-XXX` is the bridge from Product Truth to visual realization (`UC- → EI- → WF- → VD-`). **This annex is the only place `EI-XXX` is allocated** (`project-docs-contract` — ID Schemes). An EI is a *perceptual rationale label*, not a screen: one EI may become one screen, several screens, a sheet, or an inline interaction. IDs are sequential, frozen after allocation, never renumbered.

| EI | Perceptual thesis (First Glance anchor — what must dominate) | Source UC | Realized under VD |
|----|--------------------------------------------------------------|-----------|-------------------|
| `EI-001` | [one line] | [UC-0XX, UC-0YY] | `VD-001` |

> **The thesis is a perceptual rule, not a screen description.** `The primary daily action dominates its surface` recurs and may be realised by several screens; `…dominates Home` names one screen, so it is that screen's EI and must not be cited elsewhere. A run wrote a Home-specific thesis and cited it on 11 of 26 screens, which made the whole column decorative.

> Stage 4 (Feature Screen) cites the `EI-XXX` it serves in its §1 trace; Stage 5 cites `Source EI`. An EI with no downstream screen is legal (it may resolve to a sheet or an inline interaction) — but it must still be listed here so the chain `UC → EI → WF → VD` stays walkable.
> **Entry-moment coverage:** allocate ≥1 EI whose thesis covers the first-run value moment (activation / personalization / paywall-as-entry), or record `no-entry` with reason when the app needs no onboarding. Example thesis: `first-run value is understood before any account is asked`.

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Why winner wins |
|-----------|----------------|-----------------|
| [..] | [..] | [..] |

---

## §4. UI Direction (stage 3 UI direction)

**Strategy**: Adopt / Blend / Derive (recorded after UI-direction approval + explicit user approval).

- **Adopt**: [preset + scope]
- **Blend**: max 2 visual axes out of COLOR, TYPOGRAPHY, SPACING, SHAPE, SURFACE_DEPTH, IMAGERY, ICONOGRAPHY, MOTION, COMPONENT_STYLING. Must NOT alter COMPOSITION / NAVIGATION / IA / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR.
- **Derive**: [new thesis + why Adopt/Blend insufficient]

**Candidate Visual Direction**: [summary; the full contract — **all 12 sections** — lives in **§5 of this file**. §5 is the single container of record: never per-WF, never a second file, never duplicated elsewhere. The 12 sections are: typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation.]

---

## §5. VD Annex

`VD-XXX` IDs are allocated ONLY by `project-docs-design-direction` after UI Gate (ID scheme unchanged: sequential, globally unique, never renumbered). The annex — not `UI_Design.md` — is their container of record.

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | [..] | [..] | `gate_passed` / `approved` (+ `confirmed_at`) |

> **Status is written once — in this cell.** §7 verifies against it and never restates it; a §7 line that contradicts this cell fails the checklist (`approved` in §5 and `gate_passed, awaiting approval` in §7 are two different facts about one VD).

### Token tables (scope per table: per-VD row above or product-shared — record which)

| Token | Light hex | Dark hex | Measured ratio (state the surface it was measured against) |
|-------|-----------|----------|------------------------------------------------------------|
| `primary` | [#......] | [#......] | [e.g. `6,14:1` on `#FFFFFF`] |
| `background` | [#......] | [#......] | — |
| `accent` | [#......] | [#......] (luminosity re-measured per §6) | [one ratio per cell] |

> **One ratio per cell.** Never pack two unlabelled ratios into one cell — an unlabelled ratio cannot be verified against §6, and `16,74:1 / 17,46:1` gives no way to tell which surface each belongs to.
> **One token per row.** Never pack multiple tokens (e.g. `chart-muted-*`) into one row — each token gets its own light/dark hex pair and its own ratio, re-measured on dark surfaces per §6.

Typography scale (pt + Dynamic Type behavior):

| Style | Size pt | Weight | Measured ratio (against the surface it sits on) | Notes |
|-------|---------|--------|-------------------------------------------------|-------|
| `largeTitle` | [..] | [..] | [..] | [..] |
| `body` | [..] | [..] | [..] | [..] |

Spacing grid: base **4pt** — screen margins [N]pt, section gaps [N]pt, top-up padding wherever needed to reach 44pt touch minima.

Motion spring params (per transition class, duration capped):

| Transition | Stiffness | Damping | Duration cap |
|------------|-----------|---------|--------------|
| [push/present] | [..] | [..] | [..]ms |
| [sheet/modal] | [..] | [..] | [..]ms |

haptics per action class:

| Action class (`IMMEDIATE` / `CONTEXTUAL` / `PROGRESSIVE` / `SECONDARY` / `RARE`) | Haptic |
|--------------------------------------------------------------------------------|--------|
| [..] | [light/medium/heavy/selection/notification + trigger] |

Shape (radius language, border language, geometry character):

| Radius token | Value | Used for |
|--------------|-------|----------|
| `radius-sm` / `radius-md` / `radius-lg` / `radius-pill` | [N]pt | [..] |

Border language: [none / hairline / standard / thick] — border token [..], radius token [..]. Geometry character: [sharp / soft / rounded / organic].

Surface (surface type, elevation strategy, depth hierarchy):

| Elevation level | Treatment |
|-----------------|-----------|
| 0 base | [..] |
| 1 raised | [..] |
| 2 overlay | [..] |

Surface type: [flat / layered / material / translucent]. Depth tokens: shadow [..], blur [..], overlay [..].

Imagery (type, crop behaviour, content treatment, hierarchy):

Imagery type: [photography / illustration / generated / mixed]. Crop: aspect ∈ {3:4, 4:3, 16:9, 9:16, 1:1} (the allowed set — every `AST-XXX` asset in the wireframe asset registry must use one of these), focal point [..], safe area [..]. Treatment: filters [..], overlays [..], text-over-image policy [..]. Hierarchy: primary [size + position], secondary [..], tertiary [..].

**Style lock block** — 3–5 literal lines, and every `AST-XXX` `prompt:` opens with them *verbatim* (the Stage-5 gate fails `asset-style-drift` when it does not). Affirmative wording only: a prompt never contains `no` / `not` / `without` / `never`, so state prohibitions as what IS there and keep exclusions in the registry `negative` field. Concrete values only — never `on-brand`, `app palette`, or a reference to this section.

```text
[medium + treatment — e.g. Flat vector spot illustration, restrained duotone]
[palette, name + #hex per colour — e.g. warm paper #F5EFE4; muted clay #C4744E; sage #8AA08A]
[surface rule — e.g. uniform flat solid fills, crisp vector edges, single flat plane]
[canvas rule — e.g. flat paper surface, uniform tonal field]
```

**Background policy (fixed).** The app background is immutable: `blend: tone-match <hex>` in an asset block MUST name a hex already declared here — an image never drags the screen tone with it. An image whose background differs from the app tone takes `blend: edge-to-edge` instead. Cut-out/alpha delivery is out of contract; every asset ships its own full background.

Iconography (style, weight, filled/outlined rules, sizes):

Icon style: [filled / outlined / duotone / mixed]; weight [light / regular / medium / semibold / bold]. Filled vs outlined by role — navigation [..], actions [..], status [..]. Sizes: small [N]pt, medium [N]pt, large [N]pt.

Component registry + state matrix — component names are canonical local labels (`COMP / Name`, `project-docs-contract` §Local Labels Convention). **This registry is the single source of truth for component names at Stage 3**: Stage 4 cites these names and Stage 5 binds them. Never invent a second component vocabulary.

| `COMP / Name` | Purpose | States covered | Sizing (fixed / fluid + rule) |
|---------------|---------|----------------|-------------------------------|
| `COMP / [Name]` | [..] | Rest · Hover · Active · Focus-Visible · Disabled · Loading (omit one only with a written reason) | `fluid` (min/max bounds — never a hard-coded height or line count) |

State matrix, applied per registered component (omit a state only with a written reason it cannot occur — every other state maps Light/Dark before approve):

| State | Light | Dark | Tokens | Motion |
|-------|-------|------|--------|--------|
| Rest | [..] | [..] | [..] | [..] |
| Hover | [..] | [..] | [..] | [..] |
| Active | [..] | [..] | [..] | [..] |
| Focus-Visible | [..] | [..] | [..] | [..] |
| Disabled | [..] | [..] | [..] | [..] |
| Loading | [..] | [..] | [..] | [..] |

First Glance Preservation — for **every** `EI-XXX` in §2, verify the visual realization does not invert the direction's attention order:

| EI | First Glance anchor (§2) | UI realization (typography / colour / imagery / surface / motion) | Verification |
|----|--------------------------|------------------------------------------------------------------|--------------|
| `EI-001` | [..] | [..] | secondary object is NOT more prominent than the primary task ✓ |

> A failed row is fixed here or raised as a loop-back (`project-docs-contract` §Loop-back Rules). It is never left unverified — an EI with no row fails the checklist below.

---

## §6. Shared Conventions
> Product-wide conventions only — the 12-section contract lives in §5; do not move contract sections here, restate them, or let §6 contradict §5.

- **Accessibility**: [VoiceOver/Dynamic Type/contrast baseline for this product]
- **Accessibility contrast (numeric, binding — WCAG 2.1 AA):**
  - body/primary text vs background ≥ **4.5:1** (record measured ratio per text style)
  - large text (≥18pt regular / ≥14pt bold) ≥ **3:1**
  - non-text contrast (icons, controls, focus indicators, input borders) ≥ **3:1** per SC 1.4.11
  - dark-mode accent luminosity rule: re-measure every ratio on dark surfaces — a light-mode pass never carries over; specify separate dark tokens wherever the light accent drops below threshold (record light/dark pairs)
- **Adaptive behavior**: [compact/regular, iPad, Dark Mode rules]
- **Empty / error**: [product-wide empty-state and error copy + recovery conventions]

---

## §7. Checklist

> Self-verify AFTER writing. Unchecked item = ask user, never invent.

> Ask the user when information is missing. Never invent numbers, URLs, or names. Record `DEFERRED: <question>` in the item — never tick it blind.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [ ] **[REQUIRED]** §§1–3 complete before any per-screen composition (≥3 directions, Identity Statement, archive with reasons) (§7)
- [ ] **[REQUIRED]** Selected direction recorded as `concept_direction` only after explicit user choice (collect directions, archive rejects, ask user to pick — no scoring gate) (§7)
- [ ] **[REQUIRED]** Post-selection prune done: §1 holds ONLY the winner's full body; losers exist ONLY as one-line §3 rows (reason rejected + why winner wins) (§7)
- [ ] **[REQUIRED]** §2A functional orientation covers every PRD §5 group (role + binding principle, no mechanism detail); §2B has screen frame + attention law + touch rules (no per-screen layout) (§7)
- [ ] **[REQUIRED]** Style reference (if user supplied): files persisted under `specs/[project-name]/references/`, principles extracted per screen, out-of-scope behaviors fenced with PRD citation; skipped silently otherwise (§7)
- [ ] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope (§7)
- [ ] **[REQUIRED]** Every `VD-XXX` in §5 allocated by `project-docs-design-direction` after UI Gate (no other writer) (§7)
- [ ] **[REQUIRED]** §5 carries **all 12 sections** — typography · colour · spacing · shape · surface · imagery · iconography · motion · component states · accessibility · adaptive behaviour · First Glance preservation. A missing section is an incomplete contract, not a later task (§7)
- [ ] **[REQUIRED]** §5 imagery declares the allowed aspect set (`3:4 · 4:3 · 16:9 · 9:16 · 1:1`) — it is the single source of truth every `AST-XXX` asset must be validated against (§7)
- [ ] **[REQUIRED]** §5 imagery carries a `Style lock block` (3–5 literal lines: medium + treatment, palette with #hex, surface rule, canvas rule; affirmative wording) — every `AST-XXX` prompt opens with it verbatim, and the wireframe gate fails `asset-style-drift` without it (§7)
- [ ] **[REQUIRED]** §5 imagery declares the immutable app background tone (`blend: tone-match <hex>` in the asset registry may only name a hex from here) and the cut-out/alpha policy (out of contract: every asset ships its own full background) (§7)
- [ ] **[REQUIRED]** §5 component registry uses canonical `COMP / Name` labels and each entry has a state matrix — Stage 4 and Stage 5 bind to these names (§7)
- [ ] **[REQUIRED]** §5 First Glance Preservation has one verified row per `EI-XXX` in §2 — every row checked, none left as `[..]` (§7)
- [ ] **[REQUIRED]** §6 conventions concrete (no "follow platform guidelines" hand-waving) (§7)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere, and no bracket placeholder left or paraphrased — a `[..]` replaced by prose that would fit any direction is still a placeholder (§7)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (§7)
- [ ] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction — **verify** the §5 Status cell, do not restate it (§7)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)
