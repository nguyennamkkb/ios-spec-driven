# High-Fi Rendering Protocol

**When**: `--highfi` mode, AFTER UI Design Blueprint (Step 8) is approved

## Goal

Visual implementation of approved UI Design Blueprint. Apply Visual Direction Contract tokens. Honor Component Specification. Realize all states + variants per WF.

## Setup

- **Apply Visual Direction Contract tokens** — typography, color, spacing, shape, surface, motion.
- **Use component library per Component Specification** — custom components + preset tokens.
- **Honor all states + variants** — for each WF frame, create state frames and variant frames.

## Per-WF rendering rules

For each approved WF (from Step 5 Wireframe Exploration):

1. **Main frame** (`WF-XXX / Screen Name`):
   - Apply Visual Direction tokens
   - Use Component Specification
   - Honor adaptive behavior (compact / reference / large / tablet / landscape)

2. **State frames** (`WF-XXX / state-name`):
   - default, selected, loading, error, disabled, success, etc.
   - Each state uses Component State definition from `Visual Direction Contract §9`

3. **Variant frames** (`WF-XXX / variant-name`):
   - compact phone, large phone, tablet, landscape
   - Each variant uses Adaptive Behavior definition from `Visual Direction Contract §11`

## Per-frame content

Each High-Fi frame:

```text
[WF Frame — WF-013 / Style Selection]

Source:
  UC: UC-012
  EI: EI-007
  VD: VD-001 / Calm Editorial

Visual Direction:
  Typography: <roles used>
  Color: <semantic roles used>
  Spacing: <scale used>
  Surface: <elevation strategy>
  Motion: <motion language>

Components:
  - COMP / PrimaryButton (default, pressed, disabled, loading states)
  - COMP / StyleOption (default, selected, hover states)
  - COMP / ResultPreview (loading, error, success states)

Adaptive: <compact / reference / large / tablet / landscape>
Accessibility: <target size, contrast, VoiceOver labels>
Motion: <trigger + duration + reduced-motion>
```

## Quality bar

After rendering, self-check each frame:

- [ ] All Component Specification items rendered
- [ ] All states present (per spec)
- [ ] All variants present (per spec)
- [ ] Visual Direction Contract tokens applied (no hardcoded values)
- [ ] First Glance matches EI hypothesis
- [ ] Accessibility reality (target size, contrast, VoiceOver labels)
- [ ] Motion intent specified (trigger, duration, reduced-motion)
- [ ] Naming follows contract (`WF-XXX / state-name`, etc.)

## Output

- Pencil document with all approved WF, states, variants, components
- Screenshots saved per frame for review
- State updated: `pencil.highfi_status = "rendered"`

## Review handoff

After High-Fi rendering complete, invoke `mobile-ui-master-skill` with `mode=review` for visual fidelity validation.

Review evaluates:
- Product / Behavior Fidelity (no behavior drift)
- Perceptual Fidelity (First Glance, Scan, CTA timing)
- Structural Fidelity to WF (composition match)
- Visual Hierarchy & Readability
- Accessibility Reality Check
- Platform Fit
- State Clarity
- Design-System Fidelity
- Adaptive / Responsive Fidelity

If BLOCKER found → revision loop. If no BLOCKER → `review_status = "passed"`, `approved_at = <ISO>`.
