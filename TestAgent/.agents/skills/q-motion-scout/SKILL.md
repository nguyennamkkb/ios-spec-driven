---
name: q-motion-scout
description: Analyze a SwiftUI screen to decide where animation belongs, its purpose and transition pattern, before handing off to the `swiftui-animation` skill. Use when /q-motion-scout is called.
---

# Q Motion Scout — Analyze before animating

READ-ONLY. Do not modify code. Output a short analysis that the `swiftui-animation` skill uses as input.
Write the report in the language the user is using in the conversation.

## Input
- A specific screen or flow (View/ViewModel files, screenshot, or description).
- If no screen is specified, ask one question: "Which screen or flow should I analyze?"

## Process (6 steps)

### 1. Journey & hierarchy
- What does this screen help the user accomplish? (one sentence)
- Information hierarchy: primary → secondary → background.

### 2. List state changes
Read the ViewModel / @State / @Observable and list EVERY UI change:
- Data lifecycle: idle → loading → loaded / empty / error
- Toggles: expand/collapse, show/hide, selected
- Navigation: push, sheet, tab, fullScreenCover
- Interactions: button tap, toggle, text input, list insert/delete, drag/swipe

### 3. Assign a purpose to each change
Pick exactly one label per change:
- **Feedback** — confirms the action was received
- **Orientation** — shows where an element comes from and goes to
- **Emphasis** — draws attention (errors, important results)
- **None** — high-frequency interaction, or a system component that already animates

If no label fits → mark "None". Never add motion for its own sake.

### 4. Choose a transition pattern
| Relationship | Pattern | SwiftUI hint |
|---|---|---|
| Element persists across the change (card → detail) | Container transform | `matchedGeometryEffect`, `.navigationTransition(.zoom)` |
| Parent–child, sequential steps | Shared axis | `.transition(.push(from:))`, `.move(edge:)` |
| Unrelated content (tab switch, filter change) | Fade through | `.opacity` + subtle `.scale` |
| Number / icon / text value changes | Content transition | `.contentTransition(.numericText())`, `.symbolEffect` |
| Touch feedback | Micro-interaction | `.scaleEffect` + `.sensoryFeedback` |
| Error | Emphasis | `KeyframeAnimator` (shake) |

### 5. Choreography
- One focal point at a time; never move several primary elements simultaneously.
- One direction of movement at a time.
- Entry order follows the hierarchy from step 1 (stagger for lists).
- Exits are faster than entries.
- Animations must be interruptible mid-flight (prefer springs).

### 6. Risks & accessibility
- Reduce Motion fallback (dissolve/highlight, not an instant jump).
- Performance risks: long lists, large images, animating layout instead of transform/opacity.
- Candidates for a shared `ViewModifier`.

## Output format

```markdown
# Motion Scout: <Screen name>

**Screen goal:** ...
**Hierarchy:** primary → secondary → background

## Analysis table
| # | State change | Purpose | Pattern | SwiftUI API | Priority |
|---|---|---|---|---|---|
| 1 | loading → loaded | Orientation | Stagger fade | `.transition` + delay | High |

## Choreography
- Order: ...
- Notes: ...

## Skipped (no animation needed)
- ... (reason)

## Reduce Motion & risks
- ...

## Handoff to swiftui-animation
- Motion tokens: reuse the `motion.*` TOKs from `spec/02-design-direction.md` when it exists (`motion.feedback`, `motion.transition`, `motion.celebrate`); otherwise name the role needed
- ViewModifiers to create: ...
- Implementation order: High priority first
```

## Rules
- Priority: High = feedback & orientation on the main flow; Low = decorative.
- Aim for ~5–7 animations per screen max; more → flag what to cut.
- Do not specify numeric values (duration, damping); leave them to the `swiftui-animation` skill and the project's motion tokens.
- End with one line: "Ready to hand off to the swiftui-animation skill?"
