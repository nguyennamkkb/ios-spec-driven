# Concept Board Rendering Protocol (`--concept`)

Renderer protocol for Step 3B (Product Concept Sprint). Consumes persisted product directions from `Prototype_Concept.md`; produces rough concept boards; hands them to `mobile-ui-master mode=review target=concept` (Concept Gate §18.6).

## Scope boundary

- Renderer renders directions; it does NOT generate, rank, or select them.
- Concept direction generation/selection lives in `project-docs-wireframes/references/concept-sprint.md` (Phase A) and the user decision (`concept_direction`).

## Prerequisites

- `Prototype_Concept.md` exists with ≥3 persisted directions (§A–§C complete: bet, research anchors, UC coverage map, Identity Statement, rejected-alternatives archive)
- State requests Step 3B Concept: `phase = "concept"`, `concept_status = "requested"`

## Rendering rules

1. **One board per direction** (canonical naming):
   - `PROJECT / Concept-A / board`
   - `PROJECT / Concept-B / board`
   - `PROJECT / Concept-C / board`
2. **1–2 key screens per board**: choose the screens that best express the direction's navigation model + primary Goal Flow (from UC GF-XXX). Do not render the full flow.
3. **Rough, structure-level fidelity**:
   - Communicate: navigation model, mental model, interaction metaphor, information pacing, motion personality (annotate if static frames cannot show motion)
   - Do NOT apply: design tokens, brand palette, glass/gradient, final imagery, polish
   - Throwaway visual quality is acceptable and even preferable — the board sells the structural bet, not the styling
4. **Label the bet on the board**: a small caption naming the direction's structural assumption (e.g., "Bet: users think in outcomes, not documents").
5. **No product-behavior invention**: boards may arrange UC functions, never invent features, permissions, or business rules.
6. **Manifest evidence**: one row per direction board (frame name, evidence path, direction id).

## After render

1. Set `concept_status = "rendered"`, `review_target = "concept"`
2. Invoke `mobile-ui-master` with `mode=review`, target `concept` → Concept Gate §18.6 scores each direction
3. On BLOCKER findings: revise boards (visual communication fixes only — structural changes to a direction require a loop-back to the Concept Sprint)
4. On pass: set `concept_status = "reviewed"`, `concept_review_status = "passed"`; return control to `/ios-project-docs --continue` for user direction selection

## Hard prohibitions

- MUST NOT pick the winning direction or hint a choice beyond §18.6 scores
- MUST NOT set `concept_direction` (orchestrator-owned, after explicit user decision)
- MUST NOT restyle one direction to rescue its score — reskins are §18.6 hard fails
- MUST NOT skip the manifest row for any rendered board
