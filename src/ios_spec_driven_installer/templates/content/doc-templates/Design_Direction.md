# [Project Name] — Design Direction

> **Single persist target for product-level creative direction + visual direction (stage 3 concept collection + UI direction).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (stage 3 concept collection)

≥3 structurally distinct product directions (interaction metaphor / navigation model / mental model — never reskins) + anti-default-pattern evidence (no tab-bar/list-detail/template start without 2 documented rejected alternatives).

### Concept-A: [name]
- **Interaction metaphor**: [..]
- **Navigation model**: [..]
- **Mental model**: [..]
- **PRD research anchors + UC coverage**: [..]

### Concept-B: [name]
[Same structure]

### Concept-C: [name]
[Same structure]

**Selected direction**: [Concept-X — recorded by orchestrator as `concept_direction` after explicit user choice]

---

## §2. Identity Statement

[One paragraph: the product's "chất riêng" vs top-3 competitors from PRD research. Binding input for WF composition, UI direction, design validation.]

**3 signature elements:**
1. [..]
2. [..]
3. [..]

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

**Candidate Visual Direction + 12-section contract**: [summary; full contract lives here as §4 annex rows or linked per-WF specs]

---

## §5. VD Annex

`VD-XXX` IDs are allocated ONLY by `project-docs-design-direction` after UI Gate (ID scheme unchanged: sequential, globally unique, never renumbered). The annex — not `UI_Design.md` — is their container of record.

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | [..] | [..] | `gate_passed` / `approved` (+ `confirmed_at`) |

### Token tables (scope per table: per-VD row above or product-shared — record which)

| Token | Light hex | Dark hex |
|-------|-----------|----------|
| `primary` | [#......] | [#......] |
| `background` | [#......] | [#......] |
| `accent` | [#......] | [#......] (luminosity re-measured per §6) |

Typography scale (pt + Dynamic Type behavior):

| Style | Size pt | Weight | Notes |
|-------|---------|--------|-------|
| `largeTitle` | [..] | [..] | [..] |
| `body` | [..] | [..] | [..] |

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

---

## §6. Shared Conventions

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

> Hỏi user khi thiếu info. Cấm bịa số liệu/URL/names. Ghi `DEFERRED: <câu hỏi>` vào item, không check bừa.

### ✅ Checklist (self-verify — unchecked = ask user, never invent)

- [ ] **[REQUIRED]** §§1–3 complete before any per-screen composition (≥3 directions, Identity Statement, archive with reasons) (§7)
- [ ] **[REQUIRED]** Selected direction recorded as `concept_direction` only after explicit user choice (collect directions, archive rejects, ask user to pick — no scoring gate) (§7)
- [ ] **[REQUIRED]** §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope (§7)
- [ ] **[REQUIRED]** Every `VD-XXX` in §5 allocated by `project-docs-design-direction` after UI Gate (no other writer) (§7)
- [ ] **[REQUIRED]** §6 conventions concrete (no "follow platform guidelines" hand-waving) (§7)
- [ ] **[REQUIRED]** No `[TBD]` / `[TODO]` placeholders anywhere (§7)

### Cross-Document (downstream consumers)

- [ ] **[REQUIRED]** Wireframes will not contradict the selected direction + Identity Statement (§7)
- [ ] **[REQUIRED]** User approval recorded for VD-XXX in §5 against the approved UI direction (§7)
- [ ] **[REQUIRED]** Roadmap (Step 8) will use §§4–6 for design-implementation risks (§7)
