# [Project Name] — Experience Model

**Version**: 1.0  
**Date**: [Current Date]  
**Author**: AI Designer Agent  
**Step**: 3A of 6 (Project Docs Workflow v2.3)  
**Upstream**: PRD (incl. Product Overview section), Use Cases  
**Downstream**: Wireframes, Functional Requirements, UX Flows, UI Design

---

## 1. Project Meta

- **Project name**: <project-name>
- **Size**: <small | medium | large> (from `.project-docs-state.json`)
- **Total EIs**: <count>
- **EI distribution**: Core <X> | Supporting <Y> | Commodity <Z>

---

## 2. Experience Strategy Summary

<One paragraph: overall perceptual thesis. What does the product FEEL like? What attention patterns define it? What mental models dominate?>

---

## 3. Domain Map

| Domain | Source UC file | EI count | Gate Score |
|---|---|---:|---:|
| `01-<slug>` | `use-cases/01-<slug>.md` | <N> | <X>/100 |
| `02-<slug>` | `use-cases/02-<slug>.md` | <N> | <X>/100 |
| ... | ... | ... | ... |

---

## 4. EI Class Distribution

| Class | Count | EI IDs |
|---|---:|---|
| **Core** (differentiating, ≥3 concepts) | <N> | EI-XXX, EI-YYY, ... |
| **Supporting** (important, ≥2 concepts) | <N> | EI-XXX, EI-YYY, ... |
| **Commodity** (native/system, ≥1 concept) | <N> | EI-XXX, EI-YYY, ... |

---

## 5. UC ↔ EI Coverage Summary

See `_uc-ei-coverage.md` for full matrix.

- **UX-relevant UCs**: <N> / <Total UCs>
- **N/A-EXPERIENCE UCs**: <N> (with justification)
- **Orphan EIs**: 0 (fail if any)
- **Missing bidirectional mappings**: 0 (fail if any)
- **Core user goals without Core EI**: 0 (fail if any)

---

## 6. Experience Gate Results

Per `mobile-ui-master` §18.1 rubric (100 points):

| Dimension | Weight | Score |
|---|---:|---:|
| Product Truth Fidelity | 25 | <X>/5 |
| First Glance Clarity | 15 | <X>/5 |
| Scan Coherence | 15 | <X>/5 |
| Attention Architecture | 15 | <X>/5 |
| Interaction Gravity | 10 | <X>/5 |
| Creative Opportunity / Divergence | 20 | <X>/5 |

**Total**: <X>/100

**Pass criteria:**
- Total ≥ 80/100 ✓
- No dimension < 3/5 ✓
- Product Truth Fidelity ≥ 4/5 ✓
- Core EI First Glance ≥ 4/5 ✓

---

## 7. Quality Check

```markdown
## Quality Check

Run before declaring Experience Model complete.

### Structural
- [ ] `_uc-ei-coverage.md` matrix satisfies all 5 rules (A-E)
- [ ] Every EI has UC source(s) (no orphan EI)
- [ ] Every UX-relevant UC maps to ≥1 EI (no missing coverage)
- [ ] Every Core EI has ≥3 divergent concepts with archive
- [ ] Every Supporting EI has ≥2 divergent concepts
- [ ] Every Commodity EI has ≥1 concept (with justification if 1)
- [ ] Counter Hypothesis present for all Core EI

### Per-Domain (read `_experience-skeleton.md §Quality Check`)
- [ ] Section A: Domain Overview complete with scope IN/OUT
- [ ] Section B: Each EI has 5-field First Glance + Scan Trace + Attention Architecture + Interaction Gravity
- [ ] Section C: Selected Direction with rationale
- [ ] Section D: Rejected Concept Archive (lightweight, 5-8 lines/concept)
- [ ] Section E: Per-EI Coverage Notes
- [ ] Section F: Cross-Domain References (handoff TO/FROM/shared)

### Gate
- [ ] Experience Gate total ≥ 80/100
- [ ] Experience Gate no dim < 3/5
- [ ] No hard fail (lost required action / business rule / recovery path / invented product behavior / changed UC outcome)
- [ ] Counter Hypothesis quality valid for all Core EI

### Format
- [ ] No placeholders (TBD / TODO / blank sections)
- [ ] All IDs valid (EI-XXX sequential, no renumbering)
- [ ] Slug 1:1 alignment with use-cases/0N-*.md
- [ ] File safety (all under specs/<project>/experience-model/)
```

---

## 8. Next Step

When Experience Model is approved, proceed to `/ios-project-docs <name> --continue` to start the Product Concept Sprint (Step 3B).

`mobile-ui-master` will be invoked with `mode=experience` for EI candidates and `mode=ui` later for visual realization.
