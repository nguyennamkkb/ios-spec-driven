# Concept Sprint Protocol (project-docs-wireframes Phase A)

Product-level creative direction sprint. Runs in Step 3 (concept collection) of the Concept-First pipeline, **before** any per-screen composition. Purpose: force genuine divergent exploration so the AI never boxes features into default patterns, and so the product gets a distinctive, live-product-grade design identity.

Driver: `mobile-ui-master` (creative judgment). Evidence: doc-artifacts in `Design_Direction.md` §§1–3 (no renders, no boards). No scoring gate: completeness checklist below; the user selects.

## Inputs

1. Approved `PRD.md` — especially: research insights, competitor landscape, differentiators, target users
2. Approved `PRD.md` §5 Product Truth — GF-XXX Goal Flows, priorities, ACs
3. Approved perceptual context — First Glance, Counter Hypothesis, mental models (folded per-direction; EI allocation retired)
4. `doc-templates/Design_Direction.md` — output template (§§1–3)
5. `mobile-ui-master/SKILL.md` — creative composition principles (no rubric)

## Output

`{{IDE_CONFIG_DIR}}specs/[project-name]/Design_Direction.md` §§1–3 — concept directions, Identity Statement, rejected archive. It binds every downstream artifact (per-screen composition, UI Blueprint, design validation).

## 1. Divergence Quota (hard requirement)

Generate **≥3 concept directions**. Directions must differ in **structure**, not styling:

- navigation model (tab vs drill vs spatial vs gesture-first vs hub-and-spoke)
- mental model (object-centric vs outcome-centric vs guided vs ambient)
- interaction metaphor (e.g., feed vs workspace vs coach-dialogue vs canvas)
- motion personality (snappy vs fluid vs theatrical vs utilitarian)
- information pacing (context-first vs outcome-first vs progressive)

**Forbidden as differentiation:** colors, gradients, glass, corner radius, card-vs-list styling. A reskin of a default pattern is not a direction — reject it and regenerate.

## 2. Anti-Default-Pattern Checklist (anti "đóng hộp")

For EVERY direction, before persisting, verify:

- [ ] Did NOT start from a standard template (tab bar + list-detail, onboarding carousel, generic dashboard) unless the direction explicitly rejects 2 alternative navigation models with reasons
- [ ] Each pattern choice (navigation, composition archetype, primary metaphor) cites the alternative considered and why it lost
- [ ] No direction is a restyled copy of another direction
- [ ] No screen inventory was copied from a competitor app — the flow derives from PRD §5 GF-XXX Goal Flows, not from "what apps usually have"
- [ ] Every direction names its **structural bet**: what it assumes users want, and what it sacrifices

If any checkbox fails: regenerate the direction. Do not soften the checklist.

## 3. Traceability (no free-floating creativity)

Each direction must cite:

- **Research anchor**: ≥1 insight from PRD research (user behavior, market gap, competitor weakness)
- **Coverage map**: which GF-XXX flows / high-priority UC-XXX (PRD §5) the direction serves best, and which it serves worst
- **Perceptual alignment**: which direction best realizes the folded First Glance hypotheses

A direction with no research anchor is a guess — reject or ground it.

## 4. Identity Statement ("chất riêng")

One paragraph, per direction, answering: *"If a user saw one screen of this app with the logo hidden, what would they recognize as unlike any competitor?"*

Then 3 **signature elements** (choose across axes, not all visual):

1. One visual signature (a compositional or stylistic device)
2. One interaction signature (a gesture, transition, or feedback pattern)
3. One structural signature (a persistent information device: e.g., running context bar, ambient progress, living summary object)

Each signature must be feasible in SwiftUI and must NOT violate platform HIG basics (signature ≠ nonstandard navigation).

## 5. Collection Review (doc-artifacts, no boards)

After `Design_Direction.md` §§1–3 is persisted, completeness-check each direction against the Collection Checklist below (no scoring, no weights). Incomplete directions loop back to revision; only complete directions reach user selection.

## 6. Direction Selection (user decision)

Present all complete directions (no scores). The user selects the direction.

```markdown
USER DECISION
Selected: <Concept X>
Reason: <user's why>
Recorded: concept_direction = "Concept-X"
```

Cannot silently override. The orchestrator records `concept_direction` in state.

## Concept Collection Checklist (canonical — completeness only, no scoring)

A direction is complete when ALL of these hold; otherwise regenerate it:

- [ ] **[REQUIRED]** Divergence Quota: part of ≥3 structurally distinct directions (navigation model, mental model, metaphor differ — not styling)
- [ ] **[REQUIRED]** Anti-Default-Pattern Checklist done (§2 above, every box checked)
- [ ] **[REQUIRED]** Identity Statement: one paragraph + 3 signature elements (visual, interaction, structural) (§4 above)
- [ ] **[REQUIRED]** Rejected archive: rejected alternatives recorded with reasons
- [ ] **[REQUIRED]** Research anchors: ≥1 sourced PRD research insight per direction (no fabricated anchors)
## Integration With Downstream

- **6A per-screen composition**: constrained by the selected direction — compositions may vary per screen but must not contradict the direction's navigation model / mental model
- **3G UI Blueprint**: the Identity Statement is a binding input; signature elements must be realized, not diluted
- **FR (Step 5)**: design-discovered behaviors from the sprint follow the Design-Discovered Requirement Protocol (FS/DD → candidate → PRD §5 → FR), never direct
