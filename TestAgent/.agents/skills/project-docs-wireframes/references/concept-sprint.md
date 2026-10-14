# Concept Sprint Protocol (project-docs-wireframes Phase A)

Product-level creative direction sprint. Runs in stage 3 (concept collection) of the Concept-First pipeline, **before** any per-screen composition. Purpose: force genuine divergent exploration so the AI never boxes features into default patterns, and so the product gets a distinctive, live-product-grade design identity.

Driver: `mobile-ui-master` (creative judgment). Evidence: doc-artifacts in `Design_Direction.md` §§1–3 (no renders, no boards). No scoring gate: completeness checklist below; the user selects.

## Inputs

1. Approved `PRD.md` — especially: research insights, competitor landscape, differentiators, target users
2. Approved `PRD.md` §5 Product Truth — GF-XXX Goal Flows, priorities, ACs
3. Approved perceptual context — First Glance, Counter Hypothesis, mental models (folded per-direction)
4. `skills/project-docs-design-direction/references/Design_Direction.md` — output template (§§1–3)
5. `mobile-ui-master/SKILL.md` — creative composition principles (no rubric)

## Output

`specs/[project-name]/Design_Direction.md` §§1–3 — concept directions, Identity Statement, rejected archive. It binds every downstream artifact (per-screen composition, UI direction, design validation).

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
- [ ] Every direction describes its entry path: cold start → first value, splash yes/no + why, onboarding yes/no + why (terse no-entry with reason allowed)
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
- **Value-rival Counter**: the Counter Hypothesis must carry a genuinely different value proposition, not a different position or color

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

### Post-selection prune (mandatory, same turn as recording `concept_direction`)

1. Move every non-selected direction into `Design_Direction.md` §3 — one row each: name + reason rejected + why the winner wins (no scores — selection is by user choice, not scoring).
2. Delete the non-selected directions' full bodies from §1 — after pruning, §1 contains ONLY the selected direction (full detail) + the `Selected:` line. (Exception: a synthesized Concept-D stays only if it IS the selected direction.)
3. Keep the winner's Identity Statement + perceptual contracts (§2 + §1 winner body); drop the losers' perceptual contracts (their one-line summary lives in §3).
4. Entry-idea port: a losing direction's entry/splash idea may survive as one §3 archive line; the winner may adopt it only with a citation to that row — never silently.

Rationale: downstream stages read §§1–3 as binding input — stale losing concepts are contradiction fuel. The §3 archive preserves the decision trail without polluting the binding sections. §1 holding >1 full direction after selection = incomplete step.

## 6B. Direction Deepening (concept → buildable direction, same session as prune)

After pruning, deepen the winner from a pitch into a buildable direction. Write directly into `Design_Direction.md` — no new files. Two sub-sections, both at **direction level** (binding principles, not detailed specs — detail belongs to FR/FS/WF downstream):

### §2A. Functional orientation

Table over the PRD §5 feature groups — one row per group:

| # | Group (PRD §5) | Role in [concept] | Binding principle |

- **Role**: one phrase placing the group in the concept's story (backbone / reward / safety net / spice / emergency brake...).
- **Binding principle**: 1–2 hard constraints the group must obey (limits, prohibitions, performance floors). Must be checkable at FR review.
- End with a **build priority order** (which groups first, which parallel, which P1).
- Rule: NO input/output/rule detail here — that is Stage 6 FR's job. If a row needs >2 sentences of mechanism, it belongs downstream.

### §2B. Arrangement orientation

- **Screen frame**: which screens/regions exist, derived from the concept's navigation model. Name each region's job in one line. (Style-reference layout grammar is NOT a source here — see §6C.)
- **Attention law (binding)**: strict ordering of what wins attention on a screen (e.g. mascot + headline/CTA > status chip > chart/list). Exceptions named explicitly (paywall/error/crisis may win when present).
- **Touch rules**: max taps from Home for core actions (log ≤1 tap, repair ≤2 taps...) — checkable at WF review.
- Rule: NO per-screen sections/fields/actions here — that is Stage 4 FS + Stage 5 WF's job.

## 6C. Style Reference (optional — only when user supplies reference images)

If the user supplies style reference images (screenshots, moodboards, competitor screens):

1. **Persist first**: save each image under `specs/[project-name]/references/` with its original filename; record filename + screen count + what each screen shows in §2 under a **Design reference (user-supplied, binding for §§4–5 UI direction only — never §§1–3 rules)** block.
2. **Extract principles, not pixels**: per reference screen, list the visual grammar learned (stage/card structure, radii, CTA patterns, chart idioms, mascot behavior...) as reusable principles applied to the winner concept.
3. **Scope fence**: explicitly list what the reference teaches that is OUT of PRD scope and must NOT be copied (foreign IA, foreign tabs, foreign behaviors — cite PRD §12 or the scope section). Copying out-of-scope behavior = contradiction fail.
Layout/composition patterns from the reference (stage/card structure, CTA patterns, chart idioms) are OUT by default — admissible only with a written reason they fit the winner's navigation model.
4. Fold extracted principles into §4/§5 candidates only — never into §2/§2A/§2B rules. The reference never overrides the concept — it only dresses it.
5. If NO reference supplied, skip this section entirely — never invent a reference.

## Concept Collection Checklist (canonical — completeness only, no scoring)

A direction is complete when ALL of these hold; otherwise regenerate it:

- [ ] **[REQUIRED]** Divergence Quota: part of ≥3 structurally distinct directions (navigation model, mental model, metaphor differ — not styling)
- [ ] **[REQUIRED]** Anti-Default-Pattern Checklist done (§2 above, every box checked)
- [ ] **[REQUIRED]** Identity Statement: one paragraph + 3 signature elements (visual, interaction, structural) (§4 above)
- [ ] **[REQUIRED]** Rejected archive: rejected alternatives recorded with reasons
- [ ] **[REQUIRED]** Research anchors: ≥1 sourced PRD research insight per direction (no fabricated anchors)
- [ ] **[REQUIRED]** Entry-moment coverage: entry path + splash/onboarding reason described (no-entry with reason allowed)
## Integration With Downstream

- **5A per-screen composition**: constrained by the selected direction — compositions may vary per screen but must not contradict the direction's navigation model / mental model
- **Stage 3 UI direction**: the Identity Statement is a binding input; signature elements must be realized, not diluted
- **FR (Stage 6)**: design-discovered behaviors from the sprint follow the Design-Discovered Requirement Protocol (FS/DD → candidate → PRD §5 → FR), never direct
