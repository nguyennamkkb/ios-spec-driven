# [Project Name] — Design Direction

> **Single persist target for product-level creative direction + visual direction (Step 3B + 3G).** Concept directions, Identity Statement, rejected archive (§§1–3) and UI direction choice + VD annex (§§4–5) live here. There is no render pipeline — all evidence is doc-artifacts.
> Downstream: Wireframes (direction constraint), FR (contradiction detection), Roadmap (design risks).

---

## §1. Concept Directions (Step 3B)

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

**Selected direction**: [Concept-X — recorded by orchestrator as `concept_direction` after user choice + Concept Gate §18.6 pass]

---

## §2. Identity Statement

[One paragraph: the product's "chất riêng" vs top-3 competitors from PRD research. Binding input for WF composition, UI Blueprint, design validation.]

**3 signature elements:**
1. [..]
2. [..]
3. [..]

---

## §3. Rejected-Directions Archive

| Direction | Reason rejected | Score vs winner |
|-----------|----------------|-----------------|
| [..] | [..] | [..] |

---

## §4. UI Direction (Step 3G)

**Strategy**: Adopt / Blend / Derive (recorded after UI Gate §18.2 + explicit user approval).

- **Adopt**: [preset + scope]
- **Blend**: max 2 visual axes out of COLOR, TYPOGRAPHY, SPACING, SHAPE, SURFACE_DEPTH, IMAGERY, ICONOGRAPHY, MOTION, COMPONENT_STYLING. Must NOT alter COMPOSITION / NAVIGATION / IA / USER_FLOW / INTERACTION_MODEL / PRODUCT_BEHAVIOR.
- **Derive**: [new thesis + why Adopt/Blend insufficient]

**Candidate Visual Direction + 12-section contract**: [summary; full contract lives here as §4 annex rows or linked per-WF specs]

---

## §5. VD Annex

`VD-XXX` IDs are allocated ONLY by `project-docs-ui` after UI Gate (ID scheme unchanged: sequential, globally unique, never renumbered). The annex — not `UI_Design.md` — is their container of record.

| VD | Thesis (1 line) | Scope | Status |
|----|-----------------|-------|--------|
| VD-001 | [..] | [..] | `gate_passed` / `approved` (+ `confirmed_at`) |

---

## §6. Shared Conventions

- **Accessibility**: [VoiceOver/Dynamic Type/contrast baseline for this product]
- **Adaptive behavior**: [compact/regular, iPad, Dark Mode rules]
- **Empty / error**: [product-wide empty-state and error copy + recovery conventions]

---

## §7. Quality Check

> Self-verify AFTER writing. Unchecked item = incomplete.

- [ ] §§1–3 complete before any per-screen composition (≥3 directions, Identity Statement, archive with reasons)
- [ ] Selected direction recorded as `concept_direction` only after Concept Gate pass + explicit user choice
- [ ] §4 strategy ∈ {Adopt, Blend, Derive}; Blend ≤ 2 axes and alters no forbidden scope
- [ ] Every `VD-XXX` in §5 allocated by `project-docs-ui` after UI Gate (no other writer)
- [ ] §6 conventions concrete (no "follow platform guidelines" hand-waving)
- [ ] No `[TBD]` / `[TODO]` placeholders anywhere

### Cross-Document (downstream consumers)

- [ ] Wireframes (3C–3F) will not contradict the selected direction + Identity Statement
- [ ] 3H design validation sign-off checks VD-XXX from §5 against the approved UI Blueprint
- [ ] Roadmap (Step 6) will use §§4–6 for design-implementation risks
