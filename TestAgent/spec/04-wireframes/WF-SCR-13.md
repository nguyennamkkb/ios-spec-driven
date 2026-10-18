---
spec: 04-wireframes/WF-SCR-13
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-13-evening-window@0.1
updated: 2026-10-18
---

# WF-SCR-13 · Wireframe Evening window
Trace: SCR-13, DD-03
Status: active

## References

- Screen: SCR-13 — open the evening check-in at the reminder hour and finish it in one answer, without the app and without revealing the answer
- Surface: widget — one Live Activity with four presentations: the Lock Screen presentation, Dynamic Island compact, minimal and expanded
- Governing principles: DD-03 (the question is the interface), DD-05 (every state is named in words), DD-06 (one reading per presentation), DD-07 (a window that closes is never a missed evening)
- Option chosen in step 3: the question with its four labelled words (option B), with option A's state-and-one-control as the fallback where the interactive-intent budget is exhausted
- Target overrides (from `02-design-direction` §7): no white page ground, no long sentence, no tonal grouping, no accent of the app's own — the system draws the activity
- Privacy rule of §7: the day's mood is not readable on a locked device (NFR-03)

## Layout regions

#### Lock Screen presentation

### R1 · Lock Screen presentation

- Blocks: SCR-13.B01
- Priority: primary — the window's one question, read on the display the phone already shows when it lights
- Surface: L0 none — DD-01 is overridden: the system draws the activity and the wallpaper sits behind it, so the app contributes no ground and separates its lines by `TOK-14` and weight
- Relation: the whole presentation is one VoiceOver group; the state line is read second, after the question
- Principle: DD-03

#### Dynamic Island compact

### R2 · Dynamic Island compact

- Blocks: SCR-13.B02
- Priority: primary for this presentation — the smallest continuation while the user is in another app
- Surface: L0 none — the system owns the Island and its tint; the app contributes a word mark and a state shape, the two halves of the compact presentation, read in the Island's own leading-then-trailing order
- Relation: holds no control and no mood word; a tap leaves this presentation for SCR-04
- Principle: DD-06

#### Dynamic Island minimal

### R3 · Dynamic Island minimal

- Blocks: SCR-13.B03
- Priority: primary for this presentation — the continuation that survives when another activity holds the compact space
- Surface: L0 none — one shape with the app's mark, in the system's own rendering
- Relation: the only presentation without words, because there is room for one object; the shape alone must distinguish "no entry" from "logged"
- Principle: DD-05

#### Dynamic Island expanded

### R4 · Dynamic Island expanded

- Blocks: SCR-13.B04
- Priority: primary for this presentation — the full question for a user whose thumb is already on the Island
- Surface: L0 none — the question and its four words, separated by `TOK-14` and weight; no container is drawn
- Relation: after a write it reduces to one confirmation line and the activity closes
- Principle: DD-03

## Content slots

Each slot is listed once; the presentation it appears in is fixed by the regions above.

- **state-line** · text · source: the shared store · "today has no entry yet" (the longest) or "logged"; while locked it is the most the display reveals · type `TOK-32` · color `TOK-31` · overflow: never truncated; it is the first line and the presentation is sized to it
- **question** · text · source: the daily question words of SCR-04 · "How did today feel?" (20 characters, 5 words) · type `TOK-32` · color `TOK-31` · overflow: never truncated; the question is the reason the activity exists
- **answer-word** · control, four labelled words · source: the mood vocabulary · "rough", "low", "steady", "good"; longest 6 letters · type `TOK-32` · color `TOK-31`, the chosen one taking weight rather than a hue · overflow: the words are never truncated; where the intent budget is exhausted the fallback is option A's single labelled control
- **no-decision-answer** · control · source: F-05's rough-day answer · "rough day" · type `TOK-32` · color `TOK-31` · overflow: never truncates
- **state-shape** · mark · source: `TOK-24` · the empty outline while today has no entry, the filled shape once it does · color `TOK-31` · overflow: in R3 the shape is the only carrier and must stay unambiguous without a word
- **word-mark** · text · source: fixed copy · "check-in" (8 letters) · type `TOK-32` · color `TOK-31` · overflow: never truncates; it is the only text R2 holds
- **closing-line** · text · source: the write's result · "today has an entry" (19 letters) · type `TOK-32` · color `TOK-31` · overflow: never truncated
- **retry-line** · text · source: a failed write · "not saved · try again" · type `TOK-32` · color `TOK-07` via `TOK-31` · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| an answer word (R1, R4) | tap | writes today's entry through the App Intent inside the activity and ends the activity; the app never launches (F-06) | `TOK-29` | the reminder exists to be answered once (DD-03) |
| "rough day" (R1, R4) | tap | writes F-05's no-decision entry in place and ends the activity | `TOK-29` | a rough evening costs what any other evening costs (DD-07) |
| the state line (R1) | tap | deep-link intent to SCR-04 in `S-default`, for energy and tags | none | the remaining context belongs to the check-in, not to a second question here (DD-03) |
| the compact word mark (R2) | tap | deep-link intent to SCR-04 in `S-default` | none | this presentation carries no control, so the tap opens the question (DD-06) |
| the minimal shape (R3) | tap | deep-link intent to SCR-04 in `S-default` | none | as R2: the smallest presentation only continues the event |
| the expanded presentation (R4) | touch and hold | deep-link intent to SCR-04 in `S-default`, the full question | none | precision is offered without being required (DD-03) |
| a failed write | — | the activity stays with the labelled retry line and the window does not close | the system warning haptic | a failure keeps the window open rather than losing the evening (DD-05) |
| the premium case | — | the activity is never started; the free notification path of F-05 runs unchanged | none | a lapse removes nothing the user already had (NFR-10) |

## States

### WF-SCR-13.S-default · The window's question
- Regions that change: all four presentations, each holding the state it can hold
- Replacement content: R1 carries the state line, the question, the four words and "rough day"; R2 carries the word mark and the empty state shape; R3 carries the state shape alone with the app's mark; R4 carries the question, the four words and "rough day"
- What the user does next: answer in place, tap the state line for SCR-04, or dismiss the activity
- Stale data: the activity reads the shared store on every update, so a write from SCR-12, SCR-14 or SCR-16 ends it at the next update; the day change ends it even if nothing else ran

### WF-SCR-13.S-placeholder · Before the first entry and in the activity gallery
- Regions that change: R1 and R4; R2 and R3 hold their shapes
- Replacement content: the question keeps its words while the state line, the four words and the state shape are redacted to bars of the same length; no sample mood and no sample state are ever shown
- What the user does next: nothing; the activity starts only when today has no entry and the reminder hour arrives

### WF-SCR-13.S-error · A write did not go through
- Regions that change: the presentation that took the answer (R1 or R4)
- Replacement content: the previous state stays and the labelled retry line replaces the confirmation; the four words remain available
- What the user does next: tap a word again, or open SCR-04 through the state line

### WF-SCR-13.S-success · Today has an entry
- Regions that change: the presentation that took the answer
- Replacement content: one confirmation line ("today has an entry") and no mood value; the activity ends at its next update
- What the user does next: nothing; the Lock Screen returns to today's state and the window is over

## Adaptivity

- Luminance-reduced Lock Screen: R1 keeps the question and the state line and never a mood value; the four words keep their labels and lose the chosen weight until the display is raised
- Tinted rendering: the system owns the activity's colour, so the app adds none; the chosen word is marked by weight and the state by the shape, never by hue
- Smallest presentation: R3 holds one shape with the app's mark; where even that cannot render, the activity falls back to R2's word mark
- Devices without a Dynamic Island: only the Lock Screen presentation and F-05's notification carry the controls, so R2, R3 and R4 do not exist there and no answer path is lost
- Target separation: the four words keep a separation that prevents a mis-tap selecting a neighbouring mood on a Lock Screen; where the interactive-intent budget or the room cannot hold four separated targets, the fallback is option A's single labelled control
- Largest Dynamic Type: the question and the four words reflow; the state line never truncates, a word shortens to its shortest form before the state line does, and no line is cut by the host
- VoiceOver: each presentation is one group; R1 reads the state line, then the question, then each word as a target with its own hint; R3 reads the state in words even though the shape is all that is drawn
- Reduce Motion: the activity's arrival and closing are the system's own transitions; the app adds no motion to this surface

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-03 | R1 and R4 are the question itself, answered in one interaction; the state line hands the remaining context to SCR-04 rather than asking a second question here |
| DD-05 | Every presentation names its state in words where it holds any — R1's state line, R2's word mark, R4's closing line — and R3's shape is unambiguous because it has no word to lean on |
| DD-06 | One reading per presentation: the question on the Lock Screen and the expanded Island, the state in compact, the state shape in minimal |
| DD-07 | The window closes without a message, a dismissed activity is never restarted that evening, and "logged" replaces any language of a missed evening |
| DD-02 (overridden) | Restated below: the system owns the activity's tint, so the app adds no accent and the four words share one weight until one is chosen |
| DD-01 (overridden) | Restated below: the app contributes no ground; its lines are separated by `TOK-14` and weight |
| DD-04 (overridden) | Restated below: the activity carries no sentence, only the question and its answers |
| DD-08 (overridden) | Restated below: no tonal grouping is available, so the activity draws no container and relies on `TOK-14` and weight |
| Privacy rule of §7 | The day's mood is not readable on a locked device: every presentation shows the question and the existence of an entry, never its value (NFR-03) |

- Anti-goals measured here: no chart without a sentence — no chart exists · at most one question per presentation — one question, and none once the entry exists · at most two type families — system type at the widget scale (`TOK-32`) only · at most one accent per view — none added by the app; the chosen word takes weight only · no numeral without a label — no numeral appears at all · no gradient — none · mood never carried by colour alone — the state is a shape plus a word, and no mood value is rendered anywhere
- Target overrides restated: DD-01 — no white page ground; the system draws the activity against the wallpaper; DD-02 — no accent of the app's own; DD-04 — no long sentence; DD-08 — no tonal grouping, and the system surface is the field
- Signature motifs used: the today tint is absent because the system owns colour; the serif question is carried in the widget's own scale rather than the serif, because a Lock Screen is not a page; the dot row is not used — a window is not a week
- Anti-slop scan (style vocabulary section 5): no card stack, no badge, no decorative illustration, no centred hero, no nested container, no gradient — nothing found
- Privacy: the question and the existence of an entry are shown; an existing entry's mood word or shape is never rendered, and the activity ends at the write
- Review: `mobile-ui-master` mode=review target=lowfi — HIGH fixed: the four Lock Screen answer targets had no separation rule and devices without a Dynamic Island had no stated fallback (both added to Adaptivity); MEDIUM fixed: the compact presentation's leading and trailing halves are now named and slots are presentation-scoped. No BLOCKER.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-13 and to DD-03, DD-05, DD-06, DD-07
- ✅ One region per Live Activity presentation (Lock Screen, compact, minimal, expanded), presentation named in every region title
- ✅ Every SCR-13.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3, B04 in R4)
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the target overrides, the privacy rule, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has default, placeholder, error and success; stale data is stated; the lifecycle end is covered
- ✅ Widget adaptivity complete: tinted rendering, luminance-reduced Lock Screen, smallest presentation, largest Dynamic Type, VoiceOver, Reduce Motion
- ✅ Slots sized to real data; `S-placeholder` present; every tap target names its deep-link intent
- ✅ No ASCII, coordinates, pixel or point sizes, colour codes or "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
