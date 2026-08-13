# Pencil Design System Builder Skill

A dedicated skill for building a new reusable mobile design system in Pencil/pen.dev.

This is intentionally separate from a screen-design skill.

Its job is to turn visual references into a coherent system:

```text
Reference image
→ Visual DNA
→ Primitive tokens
→ Semantic tokens
→ Typography
→ Layout tokens
→ Component architecture
→ 60+ reusable components
→ Variants & states
→ Documentation boards
→ Consistency audit
```

The bundled reference image is the MoodTracker screenshot supplied with the original request.

## Goals

The skill must be capable of producing:

- color primitives and semantic colors
- typography scale
- font weights and line heights
- spacing system
- sizing system
- corner radii
- borders
- elevation/shadow strategy
- icon sizing
- grid/layout tokens
- state tokens
- light theme
- optional dark theme
- minimum 60 reusable components
- component variants and states
- documentation/spec boards
- component coverage audit
- reference-fidelity review

## Package

```text
pencil-design-system-builder-skill/
├── SKILL.md
├── README.md
├── INSTALL.md
├── assets/
│   └── reference-moodtracker.png
├── references/
│   ├── reference-analysis.md
│   ├── visual-dna.md
│   ├── color-system.md
│   ├── typography.md
│   ├── spacing-sizing.md
│   ├── radius-border-shadow.md
│   ├── iconography.md
│   ├── tokens.md
│   ├── component-architecture.md
│   ├── component-authoring.md
│   ├── state-model.md
│   ├── accessibility.md
│   ├── theming.md
│   ├── naming.md
│   └── design-system-review.md
├── catalog/
│   ├── component-catalog.md
│   ├── component-priority.md
│   └── patterns.md
├── templates/
│   ├── design-system-plan.md
│   ├── component-spec.md
│   ├── token-spec.md
│   └── audit-report.md
├── evals/
│   ├── completeness-eval.md
│   ├── consistency-eval.md
│   └── reference-fidelity-eval.md
├── examples/
│   └── moodtracker-seed.md
└── scripts/
    └── validate_skill.py
```
