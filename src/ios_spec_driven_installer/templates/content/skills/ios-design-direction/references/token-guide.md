# Design token guide

A token is a **meaningful name** for a design decision. Later steps call a token by ID (`TOK-07`) and name, never by value, so changing a value means editing one place.

## Token groups and naming

| Group | Name pattern | Example names | SwiftUI notes |
|---|---|---|---|
| Semantic color | `color.<role>.<variant>` | `color.surface.primary`, `color.text.secondary`, `color.accent.positive`, `color.mood.low` | Every color needs a light and a dark variant; build on system colors where they fit |
| Typography | `type.<role>` | `type.display`, `type.title`, `type.body`, `type.caption` | Map to Dynamic Type text styles (`.largeTitle`, `.body`…), never fixed sizes |
| Spacing | `space.<step>` | `space.xs`, `space.s`, `space.m`, `space.l`, `space.xl` | An even scale, used for padding and gaps |
| Corner radius | `radius.<step>` | `radius.card`, `radius.control`, `radius.pill` | |
| Material | `material.<role>` | `material.overlay`, `material.bar` | Follow the system materials |
| Elevation | `elevation.<step>` | `elevation.flat`, `elevation.raised` | |
| Motion | `motion.<kind>` | `motion.feedback`, `motion.transition`, `motion.celebrate` | Record the kind (spring/ease) and the feel; values later |
| Haptic | `haptic.<event>` | `haptic.select`, `haptic.success`, `haptic.warning` | Map to the standard system feedback |
| Icon | `icon.<concept>` | `icon.add`, `icon.history` | Prefer SF Symbols; record the symbol name once confirmed |

Tokens specific to an optional target carry the target as a prefix segment: `watch.type.glance`, `widget.color.accented`, `extension.color.accent`. They live in section 7 of the design direction and still trace a `DD`.

## Token example

```markdown
### TOK-04 · color.mood.low
Trace: DD-02
Status: active

- Role: marks a low mood level on every chart and label.
- Not for: error states (use `color.status.error`), because a low mood is not "wrong".
- Value: drawing agent proposes per DD-02 (not confirmed).
```

## Rules

- The name states the **role**, not the **value**: `color.accent.positive` rather than `green`.
- Add a "Not for" line whenever a token could be misused — this is where drawing agents go wrong most often.
- No per-screen tokens. Tokens belong to the whole system.
- A reasonable count for a small app: 20–40 tokens. More than 60 is a sign you are describing screens instead of a system.
