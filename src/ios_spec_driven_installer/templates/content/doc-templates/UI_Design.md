# [Project Name] — UI Design

**Version**: 1.0  
**Date**: [Current Date]  
**Author**: AI Design Critic Agent  
**Step**: 3G of 6 (Project Docs Workflow v2.3)  
**Upstream**: PRD, UC, EI, WF (approved; FR/UX Flow optional inputs — v2.3 runs UI before FR)  
**Downstream**: Project Implementation Roadmap (Step 6); also Pencil MCP renderer (`/pencil-ui`) for visual execution

---

## Artifact Metadata

- **Artifact Type**: Executable UI Design Blueprint (input for Pencil MCP)
- **Visual Status**: `Not Render-Validated` (becomes `Render-Validated` after High-Fi Pencil rendering + Review Gate pass + explicit user approval)
- **NOT**: This is NOT the final rendered UI. Final UI requires `/pencil-ui <project>` + `mode=review` pass.

---

## 1. Project Meta

- **Project name**: <project-name>
- **Visual Direction ID**: `VD-XXX`
- **Strategy**: <adopt | blend | derive>
- **Primary preset**: <token-name or null>
- **Secondary preset**: <token-name or null>
- **Secondary scope**: <[AXIS, AXIS] or []>

---

## 2. Visual Direction Summary

See `_visual-direction-contract.md` for the 12-section Visual Direction Contract.

<One paragraph: how the visual language supports the product. What the user feels. What visual choices preserve EI First Glance.>

---

## 3. Domain Map

| Domain | Source WF file | Source EI file | UI file | Status |
|---|---|---|---|---|
| `01-<slug>` | `wireframes/01-<slug>.md` | `experience-model/01-<slug>.md` | `ui-design/01-<slug>.md` | <drafted | approved> |
| `02-<slug>` | `wireframes/02-<slug>.md` | `experience-model/02-<slug>.md` | `ui-design/02-<slug>.md` | <drafted | approved> |
| ... | ... | ... | ... | ... |

---

## 4. Component Realization Summary

| Domain | Custom components | Preset components | Total |
|---|---|---|---:|
| `01-<slug>` | <N> | <M> | <N+M> |
| `02-<slug>` | <N> | <M> | <N+M> |
| ... | ... | ... | ... |

For full component spec, see per-domain file §B and `_visual-direction-contract.md §9`.

---

## 5. Motion + Accessibility Highlights

### Motion

- **Dominant motion language**: <continuous | declarative | contextual | none>
- **Reduced-motion variants**: ✓ all motion spec'd with reduced-motion variant
- **State transitions**: <count> state transitions across all flows

### Accessibility

- **Contrast ratio**: All text ≥ 4.5:1 (AA standard)
- **Min target size**: ≥ 44pt × 44pt (iOS HIG) / ≥ 48dp (Material)
- **VoiceOver semantics**: Custom semantics defined for <N> components
- **Dynamic Type**: All text scales from xSmall to AX5

---

## 6. UI Gate Result

Per `mobile-ui-master` §18.2 rubric (100 points):

| Dimension | Weight | Score |
|---|---:|---:|
| Product / Behavior Fidelity | 20 | <X>/5 |
| Perceptual Fidelity | 20 | <X>/5 |
| Visual Hierarchy & Readability | 15 | <X>/5 |
| Accessibility | 15 | <X>/5 |
| Platform Fit | 10 | <X>/5 |
| Design-System Coherence | 10 | <X>/5 |
| Adaptive + State Completeness | 5 | <X>/5 |
| Motion Appropriateness | 5 | <X>/5 |

**Total**: <X>/100

**Pass criteria:**
- Total ≥ 80/100 ✓
- No dimension < 3/5 ✓
- Product/Behavior ≥ 4/5 ✓
- Perceptual ≥ 4/5 ✓
- Accessibility ≥ 4/5 ✓

**Hard Fail checks:**
- [ ] No attention inversion (EI's focal element wins First Glance)
- [ ] No required decision undiscoverable
- [ ] No suppressed element promoted to focal
- [ ] No state attention contradicts EI

---

## 7. First Glance Preservation Audit

For each Core EI in Experience Model, verify UI preserves First Glance:

| EI ID | First Glance anchor | UI realization | Preserved? |
|---|---|---|---|
| EI-XXX | <anchor> | <how UI realizes> | ✓ |
| EI-YYY | <anchor> | <how UI realizes> | ✓ |
| ... | ... | ... | ... |

---

## 8. Quality Check

```markdown
## Quality Check

Run before declaring UI Design complete.

### Structural
- [ ] `_visual-direction-contract.md` has all 12 sections
- [ ] All WF-XXX from wireframes/ are realized in ui-design/
- [ ] All EI-XXX (especially Core) have First Glance Preservation verified
- [ ] All selected UX Flow states have UI treatment
- [ ] All FR (user-facing errors) have UI reaction cited

### Gate
- [ ] UI Gate total ≥ 80/100
- [ ] UI Gate no dim < 3/5
- [ ] UI Gate Product/Behavior ≥ 4/5
- [ ] UI Gate Perceptual ≥ 4/5
- [ ] UI Gate Accessibility ≥ 4/5
- [ ] No hard fail (attention inversion / decision undiscoverable / suppressed→focal / state attention contradiction)

### State File
- [ ] `visual_direction.id` = VD-XXX allocated
- [ ] `visual_direction.strategy` = adopt | blend | derive
- [ ] `visual_direction.primary_preset` set (or null if derive)
- [ ] `visual_direction.secondary_preset` set (or null)
- [ ] `visual_direction.secondary_scope` array (max 2 items from 9 allowed axes)
- [ ] `visual_direction.confirmed_at` = ISO timestamp
- [ ] `gate_results.ui` = "passed"
- [ ] `completed_steps` includes 8

### Format
- [ ] No placeholders
- [ ] VD-XXX IDs sequential, no renumbering
- [ ] Slug 1:1 alignment with wireframes/, experience-model/, use-cases/, functional-requirements/, ux-flows/
- [ ] File safety (all under specs/<project>/ui-design/)
- [ ] Visual Status metadata is consistent with Pencil state: `Not Render-Validated` before final High-Fi approval, or `Render-Validated` only when `pencil.highfi_review_status = "passed"`, `pencil.review_status = "passed"`, and `pencil.approved_at` is non-null
```

---

## 9. Next Step

**After UI Design Blueprint is approved**, run Pencil rendering pipeline:

```text
/pencil-ui <project>
```

This is a **separate pipeline** (`mobile-ui-pencil-renderer` skill + `/pencil-ui` command). Pencil renders the visual implementation, then `mobile-ui-master` with `mode=review` validates visual fidelity against EI/WF/UI Blueprint.

When the High-Fi Pencil Review Gate passes (mode=review ≥80/100, no hard fail) **and the user explicitly approves**, `/pencil-ui` may update only the `Visual Status` metadata in this document to `Render-Validated`. The UI Blueprint body remains owned by `project-docs-ui`; any body change requires a loop-back.

After `Visual Status = Render-Validated`, resume `/ios-project-docs <name> --continue`. Step 6 (Roadmap) starts only if the High-Fi state and manifest evidence also pass the Roadmap preflight.
