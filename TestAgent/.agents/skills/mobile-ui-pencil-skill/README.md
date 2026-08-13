# Mobile UI Pencil Skill

A structured skill for AI coding/design agents that create mobile UI in Pencil/pen.dev.

The goal is not merely to make screens look attractive. The skill forces an agent to:

1. Understand the screen purpose and information hierarchy.
2. Convert visual intent into a stable layout tree.
3. Use frames and auto-layout relationships instead of fragile coordinates.
4. Respect safe areas, adaptive sizing, touch targets, and localization.
5. Review geometry separately from visual quality.
6. Repair the design before declaring the task complete.

## Core idea

A good mobile screen is a system of relationships:

```text
Screen
└── RootLayout [vertical]
    ├── Navigation [fit]
    ├── Content [fill]
    └── PersistentBottomRegion [fit]
```

Do not design ordinary UI by manually placing every child with `x/y`.

## Package structure

```text
mobile-ui-pencil-skill/
├── SKILL.md
├── README.md
├── INSTALL.md
├── references/
│   ├── pencil-runtime.md
│   ├── screen-frame.md
│   ├── layout-grammar.md
│   ├── grouping.md
│   ├── alignment.md
│   ├── spacing.md
│   ├── layout-tokens.md
│   ├── typography.md
│   ├── components.md
│   ├── navigation.md
│   ├── states.md
│   ├── accessibility.md
│   ├── visual-hierarchy.md
│   ├── mobile-patterns.md
│   └── design-review.md
├── recipes/
│   ├── screen-with-bottom-cta.md
│   ├── screen-with-tabbar.md
│   ├── form-screen.md
│   ├── list-screen.md
│   ├── detail-screen.md
│   ├── onboarding-screen.md
│   └── bottom-sheet.md
├── evals/
│   ├── scoring-rubric.md
│   ├── layout-evals.md
│   ├── visual-evals.md
│   └── bad-design-cases.md
├── templates/
│   ├── design-task-template.md
│   └── review-report-template.md
└── scripts/
    └── check_skill_refs.py
```

## Recommended agent architecture

```text
mobile-ui-designer
        ↓
pencil-layout-engineer
        ↓
mobile-ui-reviewer
        ↓
      repair
        ↺
```

The roles may be separate subagents, or one agent may run the three phases sequentially.

## Language

The rules are written in English because they are intended for LLM execution. They can be used in Vietnamese projects without modification.
