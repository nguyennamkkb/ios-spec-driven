---
spec: 04-wireframes/WF-SCR-02-goal
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-02-goal@0.5
updated: 2026-10-27
---

# WF-SCR-02 · Wireframe Where the day gets heavy
Trace: SCR-02, DD-01, DD-02, DD-06
Status: active

## References

- Screen: SCR-02 — name where the day usually gets heavy, so later insights speak about the user's own context
- Surface: iphone
- Kind: onboarding, step 2 of 10; skippable, default Both
- Governing principles: DD-02 (one question on the step) · DD-06 (the answer is a word, and the word carries the state) · DD-01 (only the commit is a filled block)
- Option chosen in step 3: A — three answer rows, each with a plain meaning, instead of one continuous control
- Step frame: the Skip (R3) is required on every onboarding step. `onboarding-wireframes.md` section 6 asks for a step counter, and the build draws one: a progress track (`CMP-R25`) in the top bar — one continuous bar, cream fill on the raised surface, filled to n/15 at sub-step n, with no number on it (CR-13, CR-14). The numeric "Question N of 3 · tap a word" footer is SCR-04's own and appears only there

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · The question and its three answers
- Blocks: SCR-02.B01
- Priority: primary — the question is the screen and the three rows are the only objects competing for the tap; nothing on it means anything until the user has read it
- Surface: L0 none — the question is one line of type on the page ground and the three answers are independent rows, each with its own state; a container would hold a lone label or be a card around three buttons (DD-05)
- Relation: reads first; R2 and R3 end the step
- Principle: DD-02

Inside this region, in reading order:
- the question, one line of type
- three answer rows, each with its own word, the plain meaning of that word under it, and its own selection state
- the chosen row states itself with a check mark and the accent-soft ground, and the other two stay unselected

### R2 · Continue
- Blocks: SCR-02.B02
- Priority: primary — the one action that ends the step
- Surface: L2 primary — the only filled orange block on the step (DD-01)
- Relation: always reachable without scrolling, at every text size; it reads after R1, never before
- Principle: DD-01

### R3 · Skip
- Blocks: SCR-02.B03
- Priority: secondary — a real way past the question, quieter than the commit
- Surface: L0 none — a text action on the ground
- Relation: never competes with R2; states the default the user keeps ("We'll assume both")
- Principle: DD-07

## Content slots

- **question** · text · source: the question the user answers · "Where does the day get heavy?" — 6 words, one line at the default text size · type TOK-26 · color TOK-04 · overflow: wraps to two lines at the largest text size, never truncated
- **answer-word** · control label · source: one of three contexts · Study · Work · Both — one word each · type TOK-30 · color TOK-04 · overflow: never truncates
- **answer-meaning** · text · source: the plain meaning of the context · "Lectures, deadlines, exams" · "Meetings, commute, overtime" · "A bit of each" — at most 30 characters, one line each · type TOK-31 · color TOK-05 · overflow: wraps to two lines under its own word
- **answer-mark** · mark · source: the selection state of the row · one filled check mark beside the chosen word, none on the other two · color TOK-07 for the mark, TOK-09 for its glyph · overflow: not applicable
- **continue-label** · control label · source: the verb of the action plus the chosen answer · "Continue" while the question is open, "Continue with Work" once an answer is chosen — at most 18 characters · type TOK-30 · color TOK-64 · overflow: never truncates
- **skip-label** · control label · source: the exit · "Skip" · type TOK-30 · color TOK-05 · overflow: never truncates
- **skip-note** · text · source: the default the user keeps · "We'll assume both" — one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| answer-word | tap | selects the context; the row states it with a check mark and R2's label becomes "Continue with Work" | haptic.select TOK-51 | one tap is the whole task, and the app says back what it understood (DD-01, DD-06) |
| continue-label | tap | writes the context and advances to SCR-03 | haptic.select TOK-51 | the label names what happens, so no step needs a guess (onboarding rule) |
| skip-label | tap | stores the default Both and advances to SCR-03 | haptic.select TOK-51 | the user may keep the default without deciding, and nothing is held against it (DD-07) |
| back | tap on the system back control | returns to SCR-01 with the answer kept in memory | none | every step has a way back (onboarding rule) |

## States

### WF-SCR-02.S-default · The question is open
- R1 asks and offers three unselected rows; R2 reads "Continue"; R3 states the default
- Nothing is stored yet, and the flow can be left at any moment: a next launch returns to this step, because onboarding is only marked complete when the flow ends at SCR-08
- Choosing an answer changes no layout — the chosen row gains a check mark and the accent-soft ground, and R2's label repeats the chosen word

### WF-SCR-02.S-error · The answer could not be stored
- R1 keeps its state, and the chosen answer is still shown
- R2's action is replaced by a message saying the answer is kept for this session and that the insight will fall back to neutral words until it is stored
- R3 stays available, so the flow is never blocked and never a dead end

- There is no empty state: the question always offers its three answers, and skipping stores the stated default rather than nothing

## Adaptivity

- Largest Dynamic Type: R1's question wraps to two lines and its rows stack, each meaning wrapping under its own word; R2 and R3 stay reachable; nothing is truncated
- Smallest supported screen: R1 and R2 are kept first; R1's meanings wrap rather than disappear, and R3 stays
- Dark mode: type TOK-04 on TOK-01; the chosen row uses the accent-soft ground TOK-10, which keeps its word at full contrast in both appearances
- VoiceOver: reading order R1 → R3 → R2; each answer reads "Study, lectures deadlines exams, 1 of 3", the chosen one adds "selected"; the commit reads "Continue with Work", not "button"
- Reduce Motion: nothing moves on this step; the selection appears instantly, with no scale (TOK-48 fallback)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The chosen answer carries the only accent mark on the step; R2 is the only filled orange block |
| DD-02 | One question on the step — where the day gets heavy — and no progress chrome competing with it |
| DD-03 | No number appears as a result; the only values on the step are three words |
| DD-05 | No card on the step: the question with its three rows, the commit and the skip are three separate things, not one group |
| DD-06 | Every answer is a word with its plain meaning; the selected state is a check mark plus a ground, never hue alone |
| DD-07 | Skip is visible, states its default, and carries no penalty |

- Anti-goals respected: one accent family (orange plus the neutrals); one filled block (R2); no gradient and no glow; no card, so no nested card and no card holding a lone label; no orange text below large size; one type family; no chart, so no chart without numbers.
- Signature motifs used: the deep-orange pill as the one verb button (R2); the accent-soft ground as the selected row ground (R1).
- Vocabulary: PRD §8 words only — Study and Work are the PRD's tag starting set and Both combines them; no mood, energy or stress level appears on this step.
- Anti-slop scan (style vocabulary section 5): none found — the step is one question, three rows, one button and one text exit; no card soup, no decorative icon, no gradient, no centred-everything.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (one question, one answer, one commit), the selected state carries a non-colour cue, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-02 and DD-01, DD-02, DD-06
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea on the step, a primary action whose label names what happens, Skip always visible with its stated default, and a way back; the step counter the rule asks for is the continuous progress track in the top bar (filled to n/15), which carries no number (CR-14)
- ✅ Every SCR-02.Bxx block sits in exactly one region — B01 in R1, where the question and its three answers are one reading, B02 in R2, B03 in R3; nothing sits outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · Goal (Retro Dark) | WF-SCR-02.S-default | baseline: R1 question and three answers, R2 Continue, R3 skip |
| 2 | Onboarding · Goal · Nothing chosen (Retro Dark) | — (not drawn) | R2 label drops the answer and reads plain Continue |
| 3 | Onboarding · Goal (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 4 | Onboarding · Goal · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | answers stack in one column, page scrolls |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-02, SCR-02.B01…B03 |
| 0.2 | 2026-10-20 | SCR-02.B01 merged into one region (R1, the question and its three answers); the regions after it are renumbered and every cross-reference updated | WF-SCR-02, SCR-02.B01 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-02, WF-SCR-02.S-default |
| 0.3 | 2026-10-23 | CR-13 review pass 2: drawn question and meanings, step counter dropped from the slots and the regions | WF-SCR-02 |
| 0.5 | 2026-10-24 | CR-17: the track is named without measurements | WF-SCR-02 |
| 0.6 | 2026-10-27 | CR-63: step 2 of 10, track filled to n/15 | WF-SCR-02 |
