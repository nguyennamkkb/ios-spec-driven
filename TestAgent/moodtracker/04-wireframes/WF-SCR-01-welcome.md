---
spec: 04-wireframes/WF-SCR-01-welcome
version: 0.2
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-01-welcome@0.5
updated: 2026-10-23
---

# WF-SCR-01 · Wireframe Welcome
Trace: SCR-01, DD-01, DD-02
Status: active

## References

- Screen: SCR-01 — start the first run with one decision: begin the check-in or leave
- Surface: iphone
- Governing principles: DD-01 (only the hero is filled orange, every other orange is a data mark) · DD-02 (one question on the step, the second moves one level down)
- Option chosen in step 3: A — promise plus three tap labels, hero image as support, not as the argument

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R0 · Launch screen
- Keeps: the page ground TOK-01; no navigation bar, because this screen has none
- Drops: all text, the hero image, the continue action — everything that changes
- Matches: light and dark following the system, current orientation, no flash moment when it is replaced by R1

### R1 · The promise and its hero
- Blocks: SCR-01.B01
- Priority: primary — the user decides in seconds whether this app is for them, so the promise must land before the action
- Surface: L0 none — the promise is type on the page ground and the illustration floats on it without a frame, per the V1 pattern; a container here would add a card that carries no group (DD-05)
- Relation: reads before R2; the art inside this region ends before the text zone so the title never lands on busy art
- Principle: DD-01

### R2 · Begin
- Blocks: SCR-01.B02
- Priority: primary — the one action of the step
- Surface: L2 primary — the only filled orange block on the screen (DD-01)
- Relation: always reachable without scrolling, even at the largest text size
- Principle: DD-01

### R3 · Leave
- Blocks: SCR-01.B03
- Priority: secondary — a real exit, quieter than the commit
- Surface: L0 none — a text action on the ground
- Relation: never competes with R2; states that nothing is lost
- Principle: DD-02

## Content slots

- **promise** · text · source: the product promise, fixed copy · one sentence, at most 12 words · type TOK-28 · color TOK-04 · overflow: wraps to two lines, never truncates
- **promise-support** · text · source: the three inputs and their cost · one line, at most 14 words · type TOK-29 · color TOK-05 · overflow: wraps to two lines
- **hero** · image · AST-221 · hero · inset · 3:4 · surface: `onb-hero` · concept: a hand setting the marked day into a calendar month, so a check-in fills one day · pattern: V1 · the slot follows imagery.onboarding-hero (TOK-46) · coverage: the art spans 90 % of the width and 82 % of the height, its lower quarter stays plain ground for the text zone · text zone free: the lower quarter of the frame, where the title and body sit · native layers: none · alt: a hand placing one disc into a grid of day cells
- **begin-label** · control label · source: the verb of the action · "Start my first check-in" · type TOK-28 · color TOK-09 · overflow: never truncates
- **leave-label** · control label · source: the exit · "Not now" · type TOK-29 · color TOK-05 · overflow: never truncates
- **leave-note** · text · source: the copy that says nothing is lost · one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| begin-label | tap | advances to SCR-02 | haptic.select TOK-51 | one tap starts the app's real job, so the first screen costs nothing (DD-01) |
| leave-label | tap | closes the flow, nothing stored | none | the user may refuse without a penalty (DD-07) |
| hero | tap | none — the art is not a control | none | the picture carries meaning, not action (DD-02) |

## States

### WF-SCR-01.S-default · First run
- R1 states the promise and carries the art, R2 and R3 are the two exits
- Nothing is stored yet, and nothing is asked yet
- The next launch returns to this state, because no step has been answered

### WF-SCR-01.S-loading · Preparing the local store
- R1, R2 and R3 keep their shape while the shared store opens
- R2 is not tappable until the store is ready, and says so in R3's place with "One moment"
- The art stays visible: this state is brief and never a blank screen

### WF-SCR-01.S-error · The store could not be opened
- R1 keeps the promise; R2 keeps the art
- R2 is replaced by a message saying the entries could not be prepared and one action to try again
- R3 stays available, so the user is never stuck

- There is no empty state: the step holds a fixed promise and a fixed image, and no user data is stored on it yet

## Adaptivity

- Largest Dynamic Type: R1's two slots wrap and push R2 down; R2 and R3 stay reachable and the art may be dropped entirely rather than squeezed
- Smallest supported screen: R1 and R2 are kept first, the art shrinks to the plain ground, R3 stays
- Dark mode: the art keeps its own ground, so the promise and the picture separate in dark mode — R1's type uses TOK-04 on TOK-01
- VoiceOver: reading order R1 → R2 → R3; the hero is announced as "a hand placing one disc into a grid of day cells" and the continue action reads its full label, not "button"
- Reduce Motion: nothing moves on this step; the art is still

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | R2 is the only filled orange block; the hero art uses ink and the single accent, and nothing else on the step is orange |
| DD-02 | One idea — the promise; the exit R3 is a text action, not a second question |
| DD-03 | The promise is type; there is no chart |
| DD-05 | No container at all on this step: the promise, the art and the action are three separate things, not one group |
| DD-06 | Not applicable — no level appears on this step |
| DD-07 | The exit is visible and states that nothing is lost |

- Anti-goals respected: one accent family; one filled block (R3); no gradient or glow; no card, so no nested cards; no orange text below large size; two type families; no chart without numbers.
- Signature motifs used: the deep-orange pill as the one verb button (R2); the calendar day cell in the art (R1).
- Vocabulary: PRD §8 words only — no scale appears on this step.
- Anti-slop scan (style vocabulary section 5): no card soup, no decorative icon, no gradient, no centred-everything, no token explosion — the step is type, art and one action.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the promise reads first and the commit is unambiguous.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-01 and DD-01, DD-02
- ✅ (First screen) R0 · Launch screen present and holds no block; it keeps only the ground
- ✅ Every SCR-01.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (loading, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Welcome (Retro Dark) | WF-SCR-01.S-default | baseline: R1 promise and art, R2 pill, R3 text exit |
| 2 | Onboarding · Welcome · Largest text (AX adapted) | — (not drawn) | art dropped, R2 label wraps to two lines, actions stay below |
| 3 | Onboarding · Welcome (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-01, SCR-01.B01…B03, AST-01 |
| 0.2 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-01, WF-SCR-01.S-default, TOK-05 |
