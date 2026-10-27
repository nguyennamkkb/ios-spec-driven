---
spec: 04-wireframes/WF-SCR-04-first-checkin
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-04-first-checkin@0.9
updated: 2026-10-27
---

# WF-SCR-04 · Wireframe First check-in
Trace: SCR-04, DD-01, DD-02, DD-03, DD-06
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-04` wins (Figma is the source of truth).

## References

- Screen: SCR-04 — get one real check-in saved with the user's own mood, energy and stress
- Surface: iphone
- Kind: onboarding, step 4 of 10; the one step that cannot be skipped, because this is the value
- Governing principles: DD-02 (one scale at a time) · DD-06 (every level is a word, a face and a colour) · DD-03 (the saved entry is stated as words, never as a chart)
- Option chosen in step 3: A — three stages of one scale each, instead of three scales on one screen
- Same controls as the main screen: the scale control and the save are the ones on SCR-10 — SCR-10.B01 and SCR-10.B02 — so the user learns the control once and meets it again later
- Step frame: there is no Skip on this step, because the screen file marks it unskippable, and the deferral for the two optional scales is "Not now". R3 is the drawn footer that names which of the three questions is open and what to do with it — "Question 1 of 3 · tap a word to continue", "Question 2 of 3 · tap a word, or Not now", "Question 3 of 3 · tap a word, or Not now" — and it owns no block of its own

## Layout regions

- Screen margins: `space.ml` (TOK-71) on both sides and `space.l` (TOK-36) between blocks — the onboarding frames sit on the wider margin, with more air around the question than a main screen uses.
### R1 · The current question
- Blocks: SCR-04.B01, SCR-04.B02, SCR-04.B03
- Priority: primary — the four words of the current scale are the whole screen; the three stages take turns in this one place
- Surface: L0 none — the words sit on the page ground; a card would hold one group of four buttons (DD-05)
- Relation: replaces itself stage by stage — mood, then energy, then stress — while R2 and R3 keep their place, so the three stages read as one step and not as three screens
- Principle: DD-02

### R2 · The entry as it will be stored, and the save that writes it
- Blocks: SCR-04.B04
- Priority: primary — the commit and the entry it writes are the only way out of the step
- Surface: L2 primary — the commit is the only filled orange block on the step; the entry line above it is type on the ground inside the same block, so the reading and the action that writes it are never separated (DD-01)
- Relation: the entry line appears once the first word is chosen, under R1 and directly above the commit; the commit is always reachable without scrolling, at every text size, and it never leaves the user without a way forward
- Principle: DD-01

Inside this region, in reading order:
- the entry as it will be stored — one line of words that grows a word per stage and names an empty scale as "Not recorded", never a chart
- the commit, the one filled orange block on the step, which writes that entry and ends the step

### R3 · Which question, and what to do with it
- Blocks: none — the drawn footer; no screen file defines a block for it
- Priority: tertiary — it says where the user is in the three questions and never competes with the words
- Surface: L0 none — a caption on the ground
- Relation: reads after R1 and R2, under the commit; it names the current question and the gesture the stage expects, and it moves from 1 to 3 as the stages run without changing the onboarding step
- Principle: DD-02

## Content slots

- **question** · text · source: the question of the current stage · "How are you right now?" on the mood stage, then "How's your energy?", then "How tense do you feel?" — one line, at most 8 words · type TOK-26 · color TOK-04 · overflow: wraps to two lines at the largest text size, never truncated
- **level-word** · control label · source: the four levels of the current scale · listed best-first from the top (CR-07 · G): Light · Steady · Unsettled · Heavy on the mood stage; Charged · Steady · Low · Drained on the energy stage; Calm · Mild · Tense · Overloaded on the stress stage — one word each · type TOK-30 · color TOK-04 · overflow: never truncates
- **level-meaning** · text · source: the plain meaning of the level, read on hold · one line, at most 9 words ("Level, able to meet the day") · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **level-face** · icon mark · source: the level's own face, drawn in ink and tinted at runtime with the level's colour (TOK-66) · one thin line face inside a round frame, beside the word and never replacing it · color TOK-14 to TOK-17 by level · overflow: not applicable
- **level-mark** · mark · source: the selection state of the level · a filled mark sized by the level beside the chosen word, so the level is carried by size and word as well as by colour · color TOK-07 · overflow: not applicable
- **not-now** · control label · source: the deferral on the energy and stress stages · "Not now" · type TOK-30 · color TOK-05 · overflow: never truncates
- **stored-entry** · text · source: the entry as it will be stored · the date plus three values, with "Not recorded" for a scale left empty — e.g. "Steady · Low · Not recorded" — one line · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **save-label** · control label · source: the verb of the commit · "Save check-in" · type TOK-30 · color TOK-64 · overflow: never truncates
- **question-footer** · text · source: which of the three questions is open, and the gesture it takes · "Question 1 of 3 · tap a word to continue" · "Question 2 of 3 · tap a word, or Not now" · "Question 3 of 3 · tap a word, or Not now" — one line each · type TOK-31 · color TOK-05 · overflow: wraps to two lines

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| level-word | tap | sets the level of the current stage and moves to the next stage; the chosen word keeps its mark | haptic.select TOK-51 | the same control the user meets later on SCR-10, so nothing is learned twice (DD-06) |
| level-word | press and hold | shows the level's plain meaning beside the word | haptic.select TOK-51 | the meaning is read on demand instead of being printed under every word (DD-06) |
| not-now | tap | leaves the energy or the stress scale empty; the stored entry names it "Not recorded" | haptic.select TOK-51 | an empty scale is a valid entry and is simply left out of the averages (DD-07) |
| save-label | tap | writes the entry to the shared store and advances to SCR-05 | haptic.success TOK-52 | the commit names what happens, and the save is confirmed by a haptic rather than a celebration (DD-03) |
| back | tap on the system back control | returns to the previous stage with the answers already given kept | none | the draft is never lost, and there is always a way back (onboarding rule) |

## States

### WF-SCR-04.S-default · The check-in is open
- R1 shows the mood stage first: four words, each with its own face, nothing selected yet; a tap on a word moves to the energy stage, which carries "Not now", and then to the stress stage
- R2 fills in one word per stage and stays on the ground while the stages run, and its commit is the only way out of the step; R3 moves with the stages — "Question 1 of 3 · tap a word to continue", then "Question 2 of 3 · tap a word, or Not now", then "Question 3 of 3 · tap a word, or Not now" — because the three questions are one onboarding step
- Leaving the app keeps the draft: a next launch resumes at the last answered stage
- The step cannot be skipped; the two optional scales are the only part the user may leave out, and leaving them out is stated, never hidden

### WF-SCR-04.S-success · The entry is saved
- R2 keeps the stored entry and its commit becomes a short confirmation; the flow advances to SCR-05
- Nothing celebrates: the user's own words and a haptic are the confirmation (DD-04)

### WF-SCR-04.S-error · The store could not be written
- R1 and R3 keep their state, and no answer is lost
- The flow moves to SCR-05 in its "Not saved yet" state, which holds the three answers and offers "Try again" and "Back to check-in"; nothing claims the entry was saved (CR-07 · I)
- The step is never a dead end and never silently loses a check-in (DD-07)

## Adaptivity

- Largest Dynamic Type: R1's question wraps to two lines; the four words stack and their meanings wrap under them; R2's entry line wraps to two lines; R2 and R3 stay reachable and nothing is truncated
- Smallest supported screen: R1 and R2 are kept first; the four words stack rather than shrink below the touch target, and the level faces stay beside their words
- Dark mode: type TOK-04 on TOK-01; the level faces are tinted at runtime with the level's own colour (TOK-14 to TOK-17), and the chosen level keeps its word readable in both appearances
- VoiceOver: reading order R3 → R1 → R2; each scale is one adjustable control announcing "Mood, Steady, 3 of 4"; the level face is decorative and hidden from VoiceOver, the word carries the level; R2 announces the entry as words and then its commit as "Save check-in", not "button"
- Reduce Motion: the stage change is a cross-fade (TOK-49 fallback), never a slide; the chosen word and its mark appear instantly, with no scale

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The chosen level is the only accent on the step; R2 is the only filled orange block |
| DD-02 | One scale at a time — mood, then energy, then stress — and the footer counts the three questions inside the step, not three onboarding steps |
| DD-03 | The stored entry is spoken back as words, never as a chart |
| DD-04 | The stage change is a cross-fade and the save never animates the result away |
| DD-05 | No card: the words on the step are one thing on the ground, and the stored entry with the commit that writes it is another, not one group |
| DD-06 | Every level is a word, a plain meaning and its own face; the level is never carried by hue alone |
| DD-07 | The record belongs to the user: an empty scale is stated as "Not recorded", never as a failure |

- Anti-goals respected: one accent family (orange plus the neutrals and the four mood colours, used only on mood marks); one filled block (R2); no gradient and no glow; no card, so no nested card and no card holding a lone label; no orange text below large size; one type family; no chart, so no chart without numbers; no emoji faces, only the ink line faces of TOK-66.
- Signature motifs used: the deep-orange pill as the one verb button (R2); the mark sized by level beside the chosen word (R1).
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light, Drained · Low · Steady · Charged, Calm · Mild · Tense · Overloaded, and "Not recorded" for an empty scale.
- Anti-slop scan (style vocabulary section 5): none found — the step is four words, a line of stored values and one button; no card soup, no decorative icon, no gradient, no centred-everything, no token explosion.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the value contract holds (three taps, one commit, no keyboard), the level is carried by word, face and size, and the commit stays reachable at the largest text size.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-04 and DD-01, DD-02, DD-03, DD-06
- ✅ (Onboarding) Meets section 6 of onboarding-wireframes.md: one idea per stage, a primary action whose label names what happens, a footer that counts the three questions of the one step, and a way back — Skip is absent here by the screen file's own decision (SCR-04 marks the step unskippable), and the deferral for the optional scales is "Not now"
- ✅ Every SCR-04.Bxx block sits in exactly one region — B01, B02 and B03 in R1, B04 in R2, where the stored entry and the commit that writes it are one block; the only element outside a block is the drawn footer in R3, which no screen file defines as a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (success, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Onboarding · First check-in (Retro Dark) | WF-SCR-04.S-default | baseline: R1 one question with four words, R3 the drawn question footer |
| 2 | Onboarding · First check-in · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | words stack in one column, the save bar stays last |
| 3 | Onboarding · First check-in (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 4 | Onboarding · First check-in · Energy (Retro Dark) | — (not drawn) | R1 keeps one question; the energy scale replaces the mood scale |
| 5 | Onboarding · First check-in · Energy (Retro Light) | — (not drawn) | energy scale, light theme — no region change |
| 6 | Onboarding · First check-in · Stress (Retro Dark) | — (not drawn) | same region, the stress scale in place of the mood scale |
| 7 | Onboarding · First check-in · Stress (Retro Light) | — (not drawn) | stress scale, light theme — no region change |
| 8 | Onboarding · First check-in · Save (Retro Dark) | WF-SCR-04.S-success | R2 opens early: the recap replaces the question column |
| 9 | Onboarding · First check-in · Save · Stress skipped (Retro Dark) | WF-SCR-04.S-success | the stress row reads Not recorded, never Calm |
| 10 | Onboarding · First check-in · Save (Retro Light) | — (not drawn) | recap, light theme — no region change |
| 11 | Onboarding · First check-in · Save · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | recap rows stack one under the other, the save bar sits below |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-04, SCR-04.B01…B04, TOK-66 |
| 0.2 | 2026-10-20 | SCR-04.B04 merged into one region (R2, the entry as it will be stored and the save that writes it); the progress region is renumbered and every cross-reference updated | WF-SCR-04, SCR-04.B04 |
| 0.3 | 2026-10-23 | CR-07 · G level order; CR-07 · I failed save hands to SCR-05 "Not saved yet" | WF-SCR-04 |
| 0.4 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-04 supersede conflicting slots | WF-SCR-04 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-04, WF-SCR-04.S-default, WF-SCR-04.S-success |
| 0.5 | 2026-10-23 | CR-13 review pass 2: drawn questions and examples, progress becomes the drawn "Question N of 3" footer | WF-SCR-04 |
| 0.6 | 2026-10-27 | CR-63: step 4 of 10 | WF-SCR-04 |
