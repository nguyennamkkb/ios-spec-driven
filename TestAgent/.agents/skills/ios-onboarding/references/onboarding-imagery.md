# Onboarding imagery

How images carry the onboarding without becoming a slideshow. Surfaces, sizes, composition and checks come from the `ios-app-imagery` skill (surface codes `onb-hero`, `onb-tile`, `onb-spot`); prompt writing from the `generating-oneshot-image-prompts` skill; this file decides **which** screens get **what** image and **where**; `visual-patterns.md` decides the layout pattern, the kind of picture and the series rhythm.

## 1. Image need per archetype

| Archetype | Image | Role | Placement | Aspect | Notes |
|---|---|---|---|---|---|
| A1 Welcome | yes | hero | full-bleed (or inset when the promise is long) | 9:19.5 full-bleed · 3:4 inset | The promise is real text over the image's empty zone, never inside it |
| A2–A4 Questions | rarely | spot / none | spot | 1:1 | Only when an image helps choose (e.g. illustrated goals); answers stay as text |
| A6 Insight | yes | illustration | inset | 4:3 or 1:1 | Illustrates the insight's subject; the sentence is text |
| A7 Social proof | optional | evidence | inset | 4:3 | Never a fake screenshot, never invented faces or reviews |
| A8 First value | no | — | — | — | The real UI is the hero |
| A9 Permission priming | yes | spot | spot | 1:1 | Shows the benefit, never the system alert itself (HIG) |
| A10 Commitment | optional | spot | spot | 1:1 | |
| A11 Plan building | optional | illustration | inset | 1:1 | Motion lives in the UI, not in the image |
| A12 Paywall | optional | hero | inset | 3:2 or 4:3 | Must not push price or terms below the fold |
| A13 Handover | no | — | — | — | Home's own first state takes over |

## 2. Composition zones (full-bleed and inset heroes)

- **Subject zone:** the middle band of the image, clear of the status bar / Dynamic Island area at the top and the home indicator at the bottom; the subject never sits where a control will be.
- **Text zone:** the area the title, body and CTA will occupy is kept quiet in the image (flat ground, low detail) so text keeps ≥ 4.5:1 contrast; describe it in the prompt geometrically ("lower third is an empty flat ground").
- **Safe crop:** full-bleed images are generated taller than the screen and cropped by `scaledToFill`; the subject must survive the narrowest (390 pt) and widest (440 pt) iPhone widths.
- **Coverage:** the art fills its slot — heroes span 85–95 % of the width or bleed past the edges, tiles crop an oversized object; a small subject floating in an empty margin is a defect (`generating-oneshot-image-prompts` `style-library.md` §5).

## 3. Series rules

- One style anchor, one style block and one confirmed palette for every onboarding image (and the in-app images); the recurring character, if any, is described identically each time.
- No text, letters, numbers, logos or UI inside any image.
- One image per asset: the ground is removed and the colours read on both light and dark screens.
- Decorative images are hidden from VoiceOver; an image that carries meaning gets alt text, and the meaning is also in the screen's text.

## 4. Where it is recorded

- The SCR file states the image need (role and why) per onboarding screen.
- The wireframe's image slot states the layout pattern, role, placement, aspect, coverage, text zone, alt and native layers, and cites its `AST-NN`.
- `04-wireframes/_assets.md` holds the spec line and the prompt (conventions 15).
