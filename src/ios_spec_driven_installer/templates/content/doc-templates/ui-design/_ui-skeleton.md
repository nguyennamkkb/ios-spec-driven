# UI Design — Per-Domain File Skeleton (v2 NEW)

Canonical 6-section skeleton for `ui-design/0N-[slug].md` files. Each per-domain file MUST follow this structure.

---

## A. Domain Overview

### A.1 What

<One paragraph: visual expression concerns for this domain. What components, motion, surfaces.>

### A.2 Source references

- **Source WF**: `wireframes/0N-[slug].md §C (WF Allocation), §D (Per-Screen)`
- **Source EI**: `experience-model/0N-[slug].md §B (EI + First Glance), §C (Selected Direction)`
- **Source UC**: `use-cases/0N-[slug].md §B, §C (Goal Flows)`
- **Source FR**: `functional-requirements/0N-[slug].md §B (FRs), §D (Error Scenarios)`
- **Source UX Flow**: `ux-flows/0N-[slug].md §B, §C`

### A.3 Visual Direction reference

- **VD-XXX**: <visual direction ID>
- **Strategy**: <adopt | blend | derive>
- **Primary preset**: <name>
- **Secondary preset (if blend)**: <name>
- **Secondary scope**: [<axis>, <axis>]

### A.4 Entry + Exit summary

- **Entry**: <perceptual + structural shift on entry>
- **Exit**: <perceptual + structural shift on exit>

---

## B. Component Specification

**v2.1 rename**: "Component Realization" → "Component Specification" (this is executable specification, not final implementation).

### B.0 Component index

| WF-XXX | Custom components (Pencil name) | Preset components | Token paths used |
|---|---|---|---|
| WF-XXX | <COMP / Name list> | <list> | <list> |

**Pencil naming convention** (canonical, from contract §Pencil Naming Convention):
- Frame: `WF-XXX / Screen Name`
- State: `WF-XXX / state-name` (default, selected, loading, error, etc.)
- Variant: `WF-XXX / variant-name` (compact, tablet, landscape, etc.)
- Component: `COMP / Name` (e.g., `COMP / PrimaryButton`, `COMP / StyleOption`)

Pencil renderer uses these names verbatim to preserve traceability from spec → rendered artifact → SwiftUI.
| WF-YYY | <list> | <list> | <list> |
| ... | ... | ... | ... |

### B.1 WF-XXX — <screen name>

**Visual Direction tokens used**: <list of `${token.path}` references>

**Component spec** (cite Visual Direction Contract §9 for state definitions):

```markdown
[Component: btnPrimary §X.Y]
  States:
    default: bg=${token.color.primary} text=${token.color.onPrimary}
    pressed: bg=${token.color.primaryPressed}
    disabled: bg=${token.color.surfaceDisabled}
    loading: spinner + text "${token.color.primary}"
  Variants:
    size: sm (32pt) | md (44pt) | lg (56pt)
    emphasis: primary | secondary | tertiary
  A11y:
    label: "Action"
    hint: "Sub-action description"
    traits: button
  Motion:
    press: scale(0.96, 100ms, easeOut)
    release: scale(1.0, 200ms, spring)
    reduced-motion: opacity 0.6 → 1.0 only
```

**Source UC**: UC-XXX  
**Source EI**: EI-XXX  
**Source FR** (when exists): FR-XXX (cite FR-XXX §B for behavior)  
**Source UX Flow** (when exists): <state transition path>

**Screen Value Contract** (preserve WF decision):
- Screen value: <useful understanding, progress, or outcome>
- Primary meaning/action: <what wins and what user does now>
- Minimum evidence visible now: <required before decision>
- Supporting/deferred information: <what stays quiet or appears later>
- Dominant information carrier: <object / preview / comparison / sequence / timeline / visualization / canvas / editorial flow>

**Creative Information Composition**:
- Grouping map: <relationship per group: sequence/comparison/object-control/cause-effect/spatial/editorial>
- Container inventory: <each visible surface + semantic/interaction justification>
- Non-container hierarchy: <type / scale / alignment / proximity / imagery / color / motion / whitespace>
- Open-space role: <focal isolation / pacing / interaction area / completion signal>
- Overload strategy: <long copy, large data set, returning/power-user density>
- Empty-state value: <what is absent + useful context/value preview + safe next action>

**Layout** (reference WF §D for composition, this section adds visual):

<ASCII layout with token references>

**Variants** (cite Visual Direction Contract §11 for adaptive):

- compact phone (< 360pt width): <variant>
- reference phone (390pt): <default>
- large phone (430pt+): <variant>
- tablet (768pt+): <variant>
- landscape: <variant>

**7 States** (3 user-context + 4 data):

- First Visit: <state>
- Returning: <state>
- Error: <state> (cite Visual Direction Contract §9 + FR error scenario)
- Loading: <state>
- Empty: <state>
- Success: <state>
- Disabled: <state>

### B.2 WF-YYY — <screen name>

[Same structure]

---

## C. Motion Spec

### C.0 Motion overview

| Motion type | Easing | Duration | Use case |
|---|---|---|---|
| Press feedback | scale(0.96) | 100ms | Buttons |
| Release | spring | 200ms | Buttons |
| Transition between screens | push / pop | 350ms | Navigation |
| Loading | opacity loop | 1500ms | Spinners |
| Reduced-motion fallback | opacity only | — | Always |

### C.1 Per-motion spec

```markdown
[Trigger]: <user action or state change>
[From state]: <visual state before>
[To state]: <visual state after>
[Motion role]: <clarify | continuity | attention>
[Duration]: <ms>
[Easing/spring]: <name>
[Visual result]: <description>
[Interruption/retargeting]: <what happens if user re-triggers>
[Reduced-motion behavior]: <fallback>
```

---

## D. Accessibility Mapping

### D.0 A11y baseline

- Min target size: ≥ 44pt × 44pt (iOS HIG)
- Min contrast: 4.5:1 (AA), 3:1 for large text
- VoiceOver: every interactive element has label + hint + traits
- Dynamic Type: text scales from xSmall to AX5
- Reduced motion: all motion has reduced-motion variant

### D.1 Per-screen A11y spec

For each WF-XXX in this domain:

```markdown
[WF-XXX]
  Touch targets: all ≥ 44pt ✓
  Contrast:
    text on bg: <ratio> (≥ 4.5:1 ✓)
    icon on bg: <ratio> (≥ 3:1 ✓)
  VoiceOver order: <list of focusable elements in reading order>
  Custom semantics: <list of components with custom VoiceOver>
  Keyboard/Switch Control: <keyboard alternatives for non-touch interactions>
  Dynamic Type: <text styles used, max scale verified>
  Reduced motion: <list of motion with fallback>
```

---

## E. Adaptive Behavior

| WF-XXX | Compact phone | Reference phone | Large phone | Tablet | Landscape |
|---|---|---|---|---|---|
| WF-XXX | <variant> | <default> | <variant> | <variant> | <variant> |
| WF-YYY | <variant> | <default> | <variant> | <variant> | <variant> |
| ... | ... | ... | ... | ... | ... |

---

## F. Cross-Domain References

### F.1 Hands off TO (this domain → other)

- After WF-XXX completes → user enters `ui-design/02-[slug].md` (WF-YYY)

### F.2 Hands off FROM (other → this domain)

- After `ui-design/01-[slug].md` WF-XXX → user enters this domain's WF-XXX

### F.3 Shared components (cite Visual Direction Contract §9)

- [Component: btnPrimary §X.Y] shared with `ui-design/03-[slug].md`
- [Component: card §X.Y] shared with `ui-design/05-[slug].md`

---

## Quality Check

Before declaring this domain file complete:

- [ ] Section A: Visual Direction reference complete (VD-XXX + strategy + presets + scope)
- [ ] Section B: every WF has full Component spec + Layout + 7 States + A11y + Motion + Adaptive
- [ ] Every WF preserves its Screen Value Contract and documents information budget, grouping map, container inventory/justification, open-space role, overload strategy, and empty-state value
- [ ] No decorative card-in-card or identical boxed treatment for every information group; hierarchy works through at least two non-container mechanisms
- [ ] Normal state is not under-designed or padded with filler; dense/long-content state does not hide required evidence, recovery, or primary decision
- [ ] Section C: every motion has 7-field spec (trigger, from, to, role, duration, easing, reduced-motion)
- [ ] Section D: every WF has A11y mapping (target size, contrast, VoiceOver, Dynamic Type, reduced motion)
- [ ] Section E: every WF has adaptive variants for compact / reference / large / tablet / landscape
- [ ] Section F: cross-domain references populated (no empty handoff blocks)
- [ ] All WF-XXX IDs valid (sequential, no renumbering, no recycling)
- [ ] First Glance Preservation verified for every Core EI in this domain
- [ ] No silent override of UC / EI / WF / FR behavior
- [ ] No placeholders
- [ ] Slug 1:1 alignment with wireframes/, experience-model/, use-cases/, functional-requirements/, ux-flows/
