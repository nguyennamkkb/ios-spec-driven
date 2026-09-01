# Concept Sprint Protocol (project-docs-wireframes Phase A)

Product-level creative direction sprint. Runs at Step 3B of the v2.3 Concept-First pipeline, **before** any per-EI composition or Low-Fi rendering. Purpose: force genuine divergent exploration so the AI never boxes features into default patterns, and so the product gets a distinctive, live-product-grade design identity.

Driver: `mobile-ui-master` (creative judgment). Evidence: `mobile-ui-pencil-renderer --concept` (concept boards). Gate: **Concept Gate §18.6**.

## Inputs

1. Approved `PRD.md` — especially: research insights, competitor landscape, differentiators, target users
2. Approved `Use_Cases.md` + `use-cases/` — GF-XXX Goal Flows, priorities
3. Approved Experience Model (from 3A) — EI classes, First Glance, mental models
4. `doc-templates/Prototype_Concept.md` — output template
5. `mobile-ui-master/SKILL.md` — creative composition principles + §18.6 rubric

## Output

`{{IDE_CONFIG_DIR}}specs/[project-name]/Prototype_Concept.md` — one project-level document (no folder). It binds every downstream artifact (per-EI composition, UI Blueprint, High-Fi).

## 1. Divergence Quota (hard requirement)

Generate **≥3 concept directions**. Directions must differ in **structure**, not styling:

- navigation model (tab vs drill vs spatial vs gesture-first vs hub-and-spoke)
- mental model (object-centric vs outcome-centric vs guided vs ambient)
- interaction metaphor (e.g., feed vs workspace vs coach-dialogue vs canvas)
- motion personality (snappy vs fluid vs theatrical vs utilitarian)
- information pacing (context-first vs outcome-first vs progressive)

**Forbidden as differentiation:** colors, gradients, glass, corner radius, card-vs-list styling. A reskin of a default pattern is not a direction — it is a hard fail.

## 2. Anti-Default-Pattern Checklist (anti "đóng hộp")

For EVERY direction, before persisting, verify:

- [ ] Did NOT start from a standard template (tab bar + list-detail, onboarding carousel, generic dashboard) unless the direction explicitly rejects 2 alternative navigation models with reasons
- [ ] Each pattern choice (navigation, composition archetype, primary metaphor) cites the alternative considered and why it lost
- [ ] No direction is a restyled copy of another direction
- [ ] No screen inventory was copied from a competitor app — the flow derives from GF-XXX Goal Flows, not from "what apps usually have"
- [ ] Every direction names its **structural bet**: what it assumes users want, and what it sacrifices

If any checkbox fails: regenerate the direction. Do not soften the checklist.

## 3. Traceability (no free-floating creativity)

Each direction must cite:

- **Research anchor**: ≥1 insight from PRD research (user behavior, market gap, competitor weakness)
- **UC coverage map**: which GF-XXX / high-priority UCs the direction serves best, and which it serves worst
- **EI alignment**: which direction best realizes the Core EI First Glance hypotheses from 3A

A direction with no research anchor is a guess — reject or ground it.

## 4. Identity Statement ("chất riêng")

One paragraph, per direction, answering: *"If a user saw one screen of this app with the logo hidden, what would they recognize as unlike any competitor?"*

Then 3 **signature elements** (choose across axes, not all visual):

1. One visual signature (a compositional or stylistic device)
2. One interaction signature (a gesture, transition, or feedback pattern)
3. One structural signature (a persistent information device: e.g., running context bar, ambient progress, living summary object)

Each signature must be feasible in SwiftUI and must NOT violate platform HIG basics (signature ≠ nonstandard navigation).

## 5. Concept Board Handoff (Pencil)

After `Prototype_Concept.md` §A–§C is persisted:

1. Seed one manifest row per direction (canonical naming: `PROJECT / Concept-A / board`, `Concept-B`, `Concept-C`)
2. Orchestrator sets `phase = "concept"`, `handoff_step = 3`, `review_target = "concept"`, `concept_status = "requested"`
3. Pause → `/pencil-ui <project> --concept`
4. Renderer produces rough concept boards (1–2 key screens per direction, structure-level fidelity; throwaway visual quality is acceptable — these boards communicate the bet, not the polish)
5. Renderer auto-runs `mobile-ui-master mode=review target=concept` → Concept Gate §18.6 → sets `concept_review_status`
6. Resume only when `concept_status = "reviewed"` AND `concept_review_status = "passed"` AND manifest evidence is complete

## 6. Direction Selection (user decision)

Present all scored directions with the §18.6 rubric results. The user selects the direction.

```markdown
USER DECISION
Selected: <Concept X>
Recommended: <Concept Y (highest score)> (if different)
Reason: <user's why>
Recorded: concept_direction = "Concept-X"
```

Cannot silently override. The orchestrator records `concept_direction` in state.

## Concept Gate §18.6 (rubric summary — canonical text lives in mobile-ui-master §18.6)

| Criterion | Weight |
|---|---:|
| Concept-Metaphor Fit | 20 |
| UC Coverage | 20 |
| Distinctiveness (chất riêng) | 20 |
| Live-Product Potential | 20 |
| Feasibility (SwiftUI) | 10 |
| Coherence with brand/research | 10 |

Pass: total ≥ 75/100, no criterion < 3/5, Distinctiveness ≥ 4/5, UC Coverage ≥ 4/5.

**Hard fails (reject regardless of score):**
- A direction is a reskin of a default template pattern
- Anti-default-pattern checklist incomplete for any direction
- Identity Statement missing or generic (could describe any app)
- No rejected-alternatives archive
- Research anchors fabricated or missing

## Integration With Downstream

- **3C per-EI composition**: constrained by the selected direction — compositions may vary per EI but must not contradict the direction's navigation model / mental model
- **3G UI Blueprint**: the Identity Statement is a binding input; signature elements must be realized, not diluted
- **FR (Step 4)**: design-discovered behaviors from the sprint follow the Design-Discovered Requirement Protocol (WF/Prototype → candidate → UC → FR), never direct
