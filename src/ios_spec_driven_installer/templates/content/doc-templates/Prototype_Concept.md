# Prototype Concept — [Project Name]

**Version**: 1.0 (split-by-domain from the start)
**Last Updated**: 2026
**Status**: Draft / In Review / Approved
**Step**: 3B of 6 (Project Docs Workflow v2.3 — Product Concept Sprint)
**Upstream**: `PRD.md` (research insights, competitor landscape, §7.2.1), `Use_Cases.md` + `use-cases/` (GF-XXX), `Experience_Model.md` (EI classes, First Glance)
**Downstream**: `Wireframes.md` + `wireframes/` (composition constrained by selected direction), `UI_Design.md` (Identity Statement is binding input), FR (design-discovered behaviors via protocol)
**Protocol**: `{{IDE_CONFIG_DIR}}skills/project-docs-wireframes/references/concept-sprint.md`
**Gate**: Concept Gate §18.6 (`mobile-ui-master`) via `/pencil-ui <project> --concept` auto-review

---

**Design rule**: this is a **single project-level document** (no per-domain folder). It binds every downstream artifact. Direction selection is a **user decision** recorded in state as `pencil.concept_direction` — the orchestrator never picks silently, the renderer never picks at all.

---

## A. Selected Direction (post-gate)

```yaml
concept_direction: "Concept-X"        # must match state pencil.concept_direction
selected_at: "<ISO timestamp>"
user_reason: "<user's why, verbatim or summarized>"
concept_gate_score: "<XX/100 per direction, from §18.6 review>"
```

### Identity Statement (binding)

> **One paragraph**: "If a user saw one screen of this app with the logo hidden, what would they recognize as unlike any competitor?"

### Signature Elements (3, across axes)

| # | Axis | Element | Feasibility (SwiftUI) | HIG-safe? |
|---|------|---------|----------------------|-----------|
| 1 | Visual | [compositional/stylistic device] | [how] | [yes/notes] |
| 2 | Interaction | [gesture/transition/feedback pattern] | [how] | [yes/notes] |
| 3 | Structural | [persistent information device] | [how] | [yes/notes] |

Signature ≠ nonstandard navigation. Each element must survive the "would a senior iOS designer ship this?" test.

---

## B. Concept Directions (pre-selection)

For each direction (minimum 3, structurally distinct — never reskins):

### Concept-A: [Name]

```yaml
navigation_model: "[tab | drill-down | spatial | gesture-first | hub-and-spoke | ...]"
mental_model: "[object-centric | outcome-centric | guided | ambient]"
interaction_metaphor: "[e.g., feed | workspace | coach-dialogue | canvas]"
motion_personality: "[snappy | fluid | theatrical | utilitarian]"
information_pacing: "[context-first | outcome-first | progressive]"
```

**Structural bet**: [What this direction assumes users want, and what it sacrifices]

**Research anchor** (≥1, cited from PRD):
- [PRD §X.Y insight → why this direction exploits it]

**UC coverage map**:
| Goal Flow | Fit | Note |
|-----------|-----|------|
| GF-001 | Best | [why] |
| GF-003 | Worst | [what struggles] |

**EI alignment**: [which Core EI First Glance hypotheses this direction realizes best]

**Anti-default-pattern checklist** (all must be checked before persisting):
- [ ] Did NOT start from a standard template (tab bar + list-detail, onboarding carousel, generic dashboard) — or explicitly rejects 2 alternative navigation models with reasons:
  - Rejected: [model 1] — because [reason]
  - Rejected: [model 2] — because [reason]
- [ ] Every pattern choice cites the alternative considered and why it lost
- [ ] Not a restyled copy of another direction
- [ ] Screen inventory derives from GF-XXX Goal Flows, not from competitor screen lists
- [ ] Names its structural bet explicitly

**Identity Statement (per direction, pre-selection)**:
> [One paragraph — what makes this direction recognizable vs top-3 competitors]

### Concept-B: [Name]

*(same structure)*

### Concept-C: [Name]

*(same structure)*

---

## C. Rejected-Directions Archive (mandatory)

| Direction | Rejected at | Reason | Salvageable elements |
|-----------|-------------|--------|---------------------|
| [name/idea] | [sprint phase / gate] | [specific reason — "too generic" is not specific] | [element worth keeping] |
| | | | |

> A missing or empty archive is a §18.6 hard fail. The archive is the evidence that divergence actually happened.

---

## D. Concept Board Evidence (Pencil)

| Direction | Pencil frame | Evidence path | §18.6 score |
|-----------|--------------|---------------|-------------|
| Concept-A | `PROJECT / Concept-A / board` | [path] | [XX/100] |
| Concept-B | `PROJECT / Concept-B / board` | [path] | [XX/100] |
| Concept-C | `PROJECT / Concept-C / board` | [path] | [XX/100] |

Boards communicate the structural bet (navigation model, mental model, metaphor) at rough fidelity — never styling polish.

---

## E. Downstream Bindings

| Downstream artifact | Binding from this document |
|---------------------|---------------------------|
| `wireframes/0N-*.md §B` compositions | Must not contradict selected direction's navigation model / mental model |
| `UI_Design.md` Visual Direction Contract | Identity Statement + 3 signature elements must be realized, not diluted |
| FR (Step 4) | Design-discovered behaviors follow WF/Prototype → candidate → UC → FR, never direct |
| Roadmap (Step 6) | Signature-element implementation complexity feeds risk sections |

---

## Quality Check

- [ ] ≥3 concept directions persisted, each structurally distinct (no reskins)
- [ ] Every direction has: structural bet + research anchor (≥1 PRD citation) + UC coverage map + EI alignment
- [ ] Anti-default-pattern checklist complete for every direction (with 2 rejected alternatives per default-pattern usage)
- [ ] Identity Statement per direction — none generic (could describe any app in category = fail)
- [ ] 3 signature elements for the selected direction (≥2 axes covered, SwiftUI-feasible, HIG-safe)
- [ ] Rejected-directions archive non-empty with specific reasons
- [ ] Concept board evidence rows complete (one per direction, with §18.6 score)
- [ ] §18.6 pass: total ≥75/100, no criterion <3/5, Distinctiveness ≥4/5, UC Coverage ≥4/5 for the selected direction
- [ ] `concept_direction` in this file matches `pencil.concept_direction` in state
- [ ] No product behavior invented beyond UC Product Truth
- [ ] No WF/VD/FR IDs allocated here (ownership rule)
