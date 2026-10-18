# Style vocabulary

Shared names for reading references and writing principles and tokens. pinterest-scout style cards use the archetype names in section 1; principles and tokens use the rest. All terms are semantic — they name a role or a relationship, never a value.

## 1. Screen archetypes

Use these names when a style card or a principle needs to say what kind of screen a reference shows. They classify references; they do not create screens (screens come from `ios-screens`).

| Archetype | Typical job |
|---|---|
| landing / dashboard | Orient and show status at a glance |
| browse / discovery | Explore a catalogue |
| list / feed | Scan a stream of items |
| search / results | Find a specific item |
| detail | Understand one item fully |
| creation / editor | Make or change something |
| selection / picker | Choose from options |
| settings / preferences | Configure behavior |
| profile | Identity and personal data |
| empty state | First use or no data yet |
| onboarding | First-run value and setup |
| paywall / monetization | Explain and sell an upgrade |
| modal / sheet | A focused sub-task |
| success / completion | Confirm and reward |
| error / recovery | Explain and get back on track |

The archetype decides composition; the design direction decides visual language.

## 2. Design DNA axes

A direction's DNA is described on these axes. Write each as a behavior, not an adjective.

| Axis | Weak (rejected) | Strong (accepted) |
|---|---|---|
| Identity | "friendly" | "Talks like a coach: one suggestion at a time, never a list of tasks" |
| Density | "airy" | "One primary object per view; secondary data behind a disclosure" |
| Color roles | "blue and white" | "Accent is reserved for the single commit action and the selected state" |
| Typography | "nice fonts" | "Display size is intentionally oversized relative to body; numbers use a monospaced-digit variant" |
| Geometry | "rounded" | "Two radius families: controls and containers; nothing else gets its own radius" |
| Depth | "soft shadows" | "Groups separate by tonal surface; elevation only for content that floats above (sheets, popovers)" |
| Iconography | "simple icons" | "SF Symbols, one weight, filled only for the selected state" |
| Imagery | "photos" | "Illustration only in empty and success states; 1:1 crops" |
| Motion | "smooth" | "Feedback ≤ quick spring; no motion on data refresh" |

## 3. Signature motifs

3–8 recognisable recurring traits of the chosen direction, for example:

- oversized editorial title over a quiet body
- asymmetric image crops
- tinted secondary surfaces instead of borders
- compact controls with restrained rounding
- symbol inset inside a soft circular surface

Motifs are used deliberately, not on every element. Each motif becomes a `DD` (when it arbitrates) or a token role (when it is a value family).

## 4. Surfaces

Every surface needs a reason: grouping, interaction, emphasis, semantic state, hierarchy, focus, navigation, readability or brand expression. No reason → no surface.

### 4.1 Surface roles

A small semantic vocabulary: `page`, `section`, `primary`, `secondary`, `control`, `selected`, `elevated`, `inverse`. Two surfaces can differ by luminance, saturation, warmth, transparency, texture, elevation or border — they do not need a new color.

### 4.2 Surface decision levels

| Level | Use when | SwiftUI realisation (semantic) |
|---|---|---|
| L0 · No surface | Whitespace and type already group the content | Plain background; grouping by spacing and type |
| L1 · Tonal | Gentle grouping without looking like a card | Grouped/secondary system background, tinted fill |
| L2 · Primary | Content behaves as one meaningful unit | Solid or tonal container, container radius, minimal or no elevation |
| L3 · Elevated | The element must sit above surrounding content (sheet, popover, floating control) | System material, higher elevation; use sparingly |
| L4 · Expressive | Visual expression is the component's purpose (hero, empty, success) | Image, illustration, color field or gradient chosen by the DNA |

Do not use all background treatments on one screen. Treatment families: solid · tonal · gradient · ambient · image-led · texture · motif · glass/material.

### 4.3 Depth levels

`flat` · `subtle` · `raised` · `floating` · `overlay`. Depth can come from tonal contrast, material, border, overlap or scale — not every level is a shadow. Prefer system materials over custom shadows; at most one shadowed layer in a view.

### 4.4 Borders

Borders communicate containment, separation, focus, selection, input boundary or state — never decoration by default. Order: no border → subtle border → state border → strong structural border. Test tonal contrast or spacing first.

## 5. Anti-slop list

Reject these unless a `DD` justifies them with evidence:

- every content block is a card; cards nested in cards with no hierarchy
- every card has the same radius, shadow and border
- generic purple/blue gradients or glows with no product reason
- glass or blur used for decoration rather than layering
- every control rendered as a pill; badges and eyebrow labels with no meaning
- decorative icons or blobs with no semantic purpose; inconsistent icon metaphors
- centered everything; giant headings over weak hierarchy
- large empty space used instead of composition; the same skeleton on every screen
- a one-off color, radius, font size or illustration style for a single component
- token explosion: more colors, radii, spacing values, type sizes or shadows than the system needs

False positives: do not reject a pattern only because it is fashionable. Ask: is it supported by the product's DNA, does it improve the task, and is it introduced at system level?
