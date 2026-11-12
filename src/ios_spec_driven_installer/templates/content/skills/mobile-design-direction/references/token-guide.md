# Design token guide

A token is a **meaningful name** for a design decision. Later steps call a token by ID (`TOK-07`) and name, never by value, so changing a value means editing one place.

## Strategy first

Before writing tokens, record one line in `## 4. Design tokens`:

- **Adopt** — build on the platform's system styles (system colors, text roles, materials) and add only the brand layer. Default for most apps.
- **Derive** — a new visual system read from the Figma screens. Its quality bar may not be lower than Adopt: every group below is covered, light and dark, all states.

## Foundations (concrete values)

`## 4. Design tokens` opens with four tables that hold every concrete value of the system (the template shows the columns). Every value is read from the Figma file — its variables and styles, or the raw values of the drawn screens clustered and then written back as variables (conventions 13.2). Later layers cite tokens; the values live only here and in Figma.

| Table | Holds | Rules |
|---|---|---|
| `### Color palette` | Token · Role · Light · Dark · Against · Min · Figma | Light and dark hex for every `color.*` role; `Against` is the row it sits on; Min 4.5 for text, 3 for large text and non-text (WCAG 1.4.3 / 1.4.11); Figma = the variable name and id. `mobile-trace` computes the ratios. |
| `### Type scale` | Token · Text style · Weight · Design · Use | text roles of `glossary.md` only (`display` … `caption-s`), so sizes follow `text-scaling`; one design per app unless a DD justifies a second. |
| `### Spacing scale` | Token · pt · Use | Ascending values, 5–8 steps, on a 4-pt grid where the screens allow (an odd value is kept only when the user confirms it; mobile-trace warns). |
| `### Layout metrics` | Metric · Value · Token · Note | At least: screen margin, section gap, card padding, control height, touch target (≥ 44 px); plus list row height, corner radii per shape family, icon sizes. |

How to read them:
- **Cluster, then confirm.** Count every raw value on the drawn screens, merge near-duplicates (#F4F2EF and #F5F2EE are one colour; 15 and 16 px are one gap) and show the user the merge list before anything is written to Figma.
- **Fill the gaps the screens do not show** — the second appearance, error and status colours, a colour per PRD §8 scale value, pressed and disabled — by proposal: the user approves the value, it goes into Figma first, then into this file.
- **From the direction, not a theme.** Airy directions use a larger step between groups (24–32 px) and fewer containers; dense ones a tighter 8–12 px rhythm. Warm directions shift neutrals warm (#F4F2EF rather than #F2F2F7); the accent comes from the signature motif.
- **Dark mode is designed, not inverted.** Raise the dark ground slightly off black, lighten the accent until it holds 3:1, keep text at 4.5:1.
- **Platform defaults as the floor.** The selected profiles' `screen-margin` and `min-touch-target`, text roles, the platform's corner style; deviate only with a DD.
- **The Imagery palette is a subset.** Every hex of `### Imagery palette` comes from the Color palette, so pictures and UI share one colour world.

## Token groups and naming

| Group | Name pattern | Example names | Native notes |
|---|---|---|---|
| Semantic color | `color.<role>.<variant>` | `color.surface.primary`, `color.text.secondary`, `color.accent.positive`, `color.mood.low` | Every color needs a light and a dark variant; build on system colors where they fit |
| Typography | `type.<role>` | `type.display`, `type.title-l`, `type.body`, `type.caption` | Each names a text role of `glossary.md`, which the profile maps to the platform style; never a fixed size |
| Spacing | `space.<step>` | `space.xs`, `space.s`, `space.m`, `space.l`, `space.xl` | An even scale, used for padding and gaps |
| Shape | `shape.<family>` | `shape.control`, `shape.container`, `shape.pill` | Keep 2–3 families; continuous corner style |
| Border | `border.<level>` | `border.subtle`, `border.state`, `border.structural` | Only for containment, focus, selection, input boundary, state (style vocabulary 4.4) |
| Material | `material.<role>` | `material.tonal`, `material.overlay`, `material.bar` | Follow system materials; maps surface levels L1–L3 |
| Elevation | `elevation.<level>` | `elevation.flat`, `elevation.raised`, `elevation.floating`, `elevation.overlay` | Depth levels from the style vocabulary; not every level is a shadow |
| Imagery | `imagery.<role>` | `imagery.hero`, `imagery.empty`, `imagery.avatar` | Role, treatment (photo / illustration / symbol) and allowed crop: `1:1`, `3:4`, `4:3`, `16:9`, `9:16` |
| Motion | `motion.<kind>` | `motion.feedback`, `motion.transition`, `motion.celebrate` | The kind with values (spring response and damping, or duration and curve) and a `reduced-motion` variant for each |
| Haptic | `haptic.<event>` | `haptic.select`, `haptic.success`, `haptic.warning` | Map to the standard system feedback |
| Icon | `icon.<concept>` | `icon.add`, `icon.history` | Prefer `system-icons`; one weight per context; record the symbol name once confirmed |

Tokens specific to an optional target carry the target as a prefix segment: `wearable.type.glance`, `widget.color.accented`, `extension.color.accent`. They live in section 7 of the design direction and still trace a `DD`.

Surface levels from the style vocabulary map to tokens like this: L0 → no token (spacing and type only) · L1 → `material.tonal` · L2 → `color.surface.primary` + `shape.container` · L3 → `material.overlay` + `elevation.floating` · L4 → an `imagery.*` role.

## State token matrix

Every interactive color or material role states its value role in each state, light and dark. Write it as a table under `## 4. Design tokens`:

| Role | Rest | Pressed | Focus | Disabled | Loading |
|---|---|---|---|---|---|
| `color.accent.primary` light | TOK-.. | TOK-.. | TOK-.. | TOK-.. | TOK-.. |
| `color.accent.primary` dark | | | | | |

Omit a state only with a written reason it cannot occur. Disabled is never shown by color alone.

## Token example

```markdown
### TOK-04 · color.mood.low
Trace: DD-02
Status: active
Figma: color/mood/low · VariableID:12:31

- Role: marks a low mood level on every chart and label.
- Not for: error states (use `color.status.error`), because a low mood is not "wrong".
- Contrast: ≥ 3:1 against `color.surface.primary` in light and dark (non-text).
- Value: see ### Color palette (light #B4533A · dark #E58A73).
```

## Rules

- Colour tokens carry `Figma: <variable name> · VariableID:<id>`; the Figma variable path mirrors the token name (`color.mood.low` ↔ `color/mood/low`).
- The name states the **role**, not the **value**: `color.accent.positive` rather than `green`.
- Add a "Not for" line whenever a token could be misused — this is where drawing agents go wrong most often.
- Color tokens state their contrast target: text roles ≥ 4.5:1 (≥ 3:1 for large text), non-text roles (icons, borders, focus rings, chart marks) ≥ 3:1 — WCAG 1.4.3 / 1.4.11, checked in light and dark.
- No per-screen tokens. Tokens belong to the whole system.
- A reasonable count for a small app: 20–40 tokens. More than 60 is a sign you are describing screens instead of a system (token explosion, style vocabulary section 5).
