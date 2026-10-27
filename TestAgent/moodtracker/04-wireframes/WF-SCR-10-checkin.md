---
spec: 04-wireframes/WF-SCR-10-checkin
version: 0.6
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-10-checkin@0.8
updated: 2026-10-23
---

# WF-SCR-10 · Wireframe Check-in
Trace: SCR-10, DD-01, DD-02, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-10` wins (Figma is the source of truth).

## References

- Screen: SCR-10 — record mood, energy and stress in three taps, with tags and a note available but never required
- Surface: iphone · Kind: main · presented as a sheet over whichever screen launched it
- Governing principles: DD-01 (one filled block, the save) · DD-02 (one question in front of the user at a time) · DD-06 (every level is a word, a face and a mark) · DD-07 (skipping a scale is allowed and never a failure) — the screen also has to live by DD-03 and DD-05, checked below
- Option chosen in step 3: A — reveal the next question after each answer, not three scales at once
- Control reuse: the four-level selector is the same control as SCR-04's first check-in — one word, the level's TOK-66 face, the word's plain meaning on hold, and a mark sized by the level — so the user meets one control twice, not two different controls
- Screen chrome: the sheet's grabber (the one floating layer, TOK-45) and its close control are iOS conventions, named here and not drawn as regions

## Layout regions

### R1 · The mood question
- Blocks: SCR-10.B01
- Priority: primary — the first tap decides whether the entry happens, so the mood question is what the sheet opens with
- Surface: L0 none — the four words, each with its own face beside it, sit directly on the sheet ground (TOK-03, material.overlay TOK-43); the sheet is already the container, and a card inside it would nest containers (DD-05)
- Relation: the only question on the sheet when it opens; each word shows its plain meaning while it is held, and answering it replaces it in place with R2, so the question being answered is always the one at the top of the sheet
- Principle: DD-06

### R2 · The energy and the stress questions
- Blocks: SCR-10.B02
- Priority: primary — a real part of the entry, answered in one tap or skipped in one tap
- Surface: L0 none — the same four words and the same marks as R1 but without a face, because an energy level is carried by its word and the size of its mark (DD-06)
- Relation: takes the place of R1 once the mood is answered, and the stress question takes the place of the energy one in turn; "Not now" is inside this region, so skipping is a tap on the same row and never a hunt for a separate control
- Principle: DD-02

Inside this region, one question at a time:
- the energy question — the four energy words, each with its own mark, and "Not now"
- the stress question — the four stress words, each with its own mark, and "Not now"; it takes the place of the energy one as soon as energy is answered or skipped, and it is the last question before the optional parts

### R3 · Tags
- Blocks: SCR-10.B03
- Priority: tertiary — tags sharpen an entry but the entry is complete without them
- Surface: L0 none — one row of chips on the sheet ground; a card around a chip row would give a list the weight of a subject (DD-05)
- Relation: revealed after R2, below the questions; the user's own tags come first and the most recently used lead, and the row scrolls sideways rather than wrapping into a block
- Principle: DD-02

### R4 · The note
- Blocks: SCR-10.B04
- Priority: tertiary — a note is a bonus on an entry that is already complete
- Surface: L0 none — the field sits on the sheet ground with its dictation control; a note is an insert, not a step
- Relation: under R3; the field grows to three visible lines and then scrolls inside itself, and it never pushes R5 out of reach
- Principle: DD-02

### R5 · Save
- Blocks: SCR-10.B05
- Priority: primary — the one commit that ends the sheet
- Surface: L2 primary — the deep-orange pill (TOK-62 fill, TOK-64 label, shape.pill TOK-41), the only filled block on the sheet (DD-01); its pressed state is TOK-62
- Relation: the last thing in the sheet and always reachable; the sentence above it states what will be saved, so the commit is never a leap of faith
- Principle: DD-01

## Content slots

- **mood-word** · text · source: the four PRD §8 mood words, each with its own colour and its own face · Heavy (TOK-14) · Unsettled (TOK-15) · Steady (TOK-16) · Light (TOK-17) · type TOK-30 · color TOK-04 · overflow: never truncates
- **energy-word** · text · source: the four PRD §8 energy words, each with its own mark in the one orange hue · Drained (TOK-18) · Low (TOK-19) · Steady (TOK-20) · Charged (TOK-21) · type TOK-30 · color TOK-04 · overflow: never truncates
- **stress-word** · text · source: the four PRD §8 stress words, each with its own mark in the one orange hue · Calm (TOK-22) · Mild (TOK-23) · Tense (TOK-24) · Overloaded (TOK-25) · type TOK-30 · color TOK-04 · overflow: never truncates
- **level-meaning** · text · source: the PRD §8 plain line for the held word · one line, at most 8 words, shown while the word is held · type TOK-31 · color TOK-05 · overflow: one line, wraps to two
- **level-face** · icon · source: the TOK-66 face of the level, tinted at runtime with that level's colour · one of four, on the mood scale only · color TOK-14…TOK-17 · overflow: not applicable; decorative for VoiceOver
- **level-mark** · data mark · source: the chosen level, drawn as a mark whose size carries the level · one mark per option, set below its word at space.xxs (TOK-32) on the accent-soft track (TOK-10) · color TOK-07 · overflow: not applicable; the pressed mark is TOK-07
- **not-now** · control label · source: the action that leaves a scale empty · "Not now" · type TOK-30 · color TOK-05 · overflow: never truncates
- **not-recorded** · text · source: a scale stored empty · one line, "Not recorded" · type TOK-31 · color TOK-05 · overflow: never truncates
- **tag-chip** · control label · source: the user's own tags, the most recently used first · 1–3 words each, the user's whole set in one scrolling row · type TOK-30 · color TOK-04 · overflow: the row scrolls sideways; a chip never truncates
- **tag-count** · text · source: the number of tags on this entry · one line, 0–8 · type TOK-31 · color TOK-05 · overflow: never truncates
- **note-text** · text · source: the user's note, typed or dictated · up to three lines visible, typically 0–80 characters, up to 500 · type TOK-29 · color TOK-04 · overflow: the field scrolls inside itself; the sheet never pushes the save action out of reach
- **note-field** · input · source: the note field itself · one field, its boundary in TOK-11 (1 pt `border/subtle` at rest, 2 pt `text/primary` while writing, CR-67) and its corner in shape.control TOK-39, its padding in space.m (TOK-35); empty, it shows the placeholder "Write a few words…" in TOK-05 · overflow: the field grows to three visible lines and then scrolls inside itself
- **dictation-control** · control · source: on-device dictation · one control that starts and stops the dictation · type TOK-30 · color TOK-04 · overflow: not applicable
- **transcript** · text · source: the transcript of the dictation, which replaces the speech · the spoken words as text, in the same field as the typed text · type TOK-29 · color TOK-04 · overflow: scrolls with the typed text
- **save-label** · control label · source: the verb of the commit · "Save" · type TOK-28 · color TOK-64 · overflow: never truncates
- **save-summary** · text · source: the values that will be stored, in words · one line, at most 10 words, "Steady · Low · Not recorded · Work" · type TOK-31 · color TOK-05 · overflow: wraps to two lines, never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| mood-word, energy-word or stress-word | tap | selects the level and reveals the next question in place of this one | haptic.select TOK-51, motion.feedback TOK-48, motion.transition TOK-49 | one question at a time, so three taps stay three taps and the sheet stays short (DD-02) |
| mood-word, energy-word or stress-word | long press | shows the word's plain meaning for as long as it is held | haptic.select TOK-51 | the meaning is available without leaving the question or opening anything (DD-06) |
| not-now | tap | stores that scale empty, excludes it from averages and moves to the next question | haptic.select TOK-51 | skipping is a normal answer, never a failure (DD-07) |
| tag-chip | tap | toggles the tag on this entry | haptic.select TOK-51 | tags come from the user's own set, so no typing is needed to add meaning (F-01) |
| note-field | tap anywhere inside the boundary | starts writing: the keyboard opens and the boundary turns `text/primary` 2 pt | motion.feedback TOK-48 | the whole box is the target, not only the first line (CR-67) |
| note-text | type | writes into the note field | none | writing is optional and never blocks the save (DD-02) |
| sheet outside the note field | tap, or scroll | puts the keyboard away and returns the boundary to rest | none | the keyboard never traps the user (CR-67) |
| dictation-control | tap | starts or stops the dictation; the transcript lands in the field as text | haptic.select TOK-51 | speech becomes the user's own text, and the audio is discarded unless it is kept (F-23) |
| save-label | tap | writes the entry to the shared store, closes the sheet and hands back to the launching screen | haptic.success TOK-52, motion.transition TOK-49 | one commit ends the sheet; the day's value updates immediately behind it (DD-01) |
| close control (sheet convention) | tap | closes the sheet and keeps the draft for this session | none | leaving halfway keeps the answers; the draft is discarded on the next open (SCR-10 edge case) |

## States

### WF-SCR-10.S-default · An entry in progress
- The sheet opens on R1 with nothing selected; the first tap on a mood word is enough to make a valid entry
- Each answer replaces the question in place, so the sheet never holds more than one question at a time
- R5 (Save) is reachable on every step: mood alone is a complete entry (CR-07 · H); R3 and R4 follow once the three scales are answered or skipped
- R5 states the values in words above the commit, so the user reads back what will be stored

### WF-SCR-10.S-empty · Nothing selected yet
- The sheet opens on R1 with no word chosen, no mark filled and no tag on the entry
- R2 is not shown yet; it appears as the previous question is answered, and "Not now" is available on each of its two scales
- The only thing the user can do first is choose a mood level — no empty chart and no empty card is shown (DD-03)

### WF-SCR-10.S-loading · The store opens
- The sheet keeps its shape while the shared store opens
- R5 is not tappable until the store is ready and says so in place of the save summary
- The four words are readable while it loads; the sheet is never blank

### WF-SCR-10.S-error · The entry could not be saved
- The sheet stays open and states "Couldn't save — try again" in the failure colour (TOK-12); every answer the user gave is still on screen
- A dictation failure states that the speech could not be transcribed and leaves typing available
- The user does one thing: tries again, or closes the sheet with the draft kept

## Adaptivity

- Largest Dynamic Type: the four words of the current question stack one per row and the meaning line is announced rather than shown inline; one question per stage keeps the sheet within the screen and R5 stays reachable
- Smallest supported screen: the current question and R5 are kept first; the tag row scrolls in one line, the note field shows one line, and the sheet scrolls between them
- Dark mode: the sheet ground uses the dark raised surface (TOK-03); the level faces are tinted with the dark mood colours and the marks with the dark accent; the save pill uses the dark action fill with the dark action label
- VoiceOver: reading order R1 → R2 → R3 → R4 → R5; only the question R2 is showing is announced, so the energy and the stress scale are never read together; each four-level selector is one adjustable control announcing "Mood, Steady, 3 of 4"; the faces are decorative and the word carries the level; R5 reads "Save, Steady, Low, Not recorded, Work"
- Reduce Motion: the change of question is a cross-fade (TOK-49 fallback) and the level mark changes instantly with no scale; nothing animates on save beyond the sheet dismissal

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | R5 is the only filled block; the chosen word and its mark are the only accent inside the sheet, and no type is set in orange |
| DD-02 | One question at a time; the tags and the note come after the three scales and are never required |
| DD-03 | The entry is stated in words above the commit; nothing on the sheet is charted and no value hides behind a control |
| DD-05 | The sheet is the one container; the questions, the chip row and the field sit on its ground, so no card nests inside a card |
| DD-06 | Every level is a word with its plain meaning, its own face (TOK-66) and a mark sized by the level; the selected state is never colour alone |
| DD-07 | "Not now" is offered on every optional scale, a skipped scale is stored empty and excluded from averages, and no language marks it as a loss |

- Anti-goals respected: one accent family plus the four mood colours, and the mood colours sit only on mood marks; one filled block (R5); no gradient and no glow; no nested card; no chart; no orange text below large size; two type families.
- Signature motifs used: the deep-orange pill as the one verb button (R5); orange marks sized by level on the accent-soft track (R1–R2); the level's face beside its word (R1–R2).
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light · Drained · Low · Steady · Charged · Calm · Mild · Tense · Overloaded · "Not recorded" for an empty scale · the PRD's starting tag set.
- Anti-slop scan (style vocabulary section 5): none found — the sheet is type, chips and one pill; no decorative icons, no badges, no gradients, no centred-everything, and no second shadow layer.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER and no HIGH finding; the staged questions keep the focus order short and the commit is unambiguous.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-10 and DD-01, DD-02, DD-06, DD-07
- ✅ Every SCR-10.Bxx block sits in exactly one region — B01 in R1, B02 in R2, where the two staged questions are one block, B03 in R3, B04 in R4, B05 in R5; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, loading, error)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Check-in · Mood (Retro Dark) | WF-SCR-10.S-default | baseline: R1 mood question, R5 save bar |
| 2 | Check-in · Mood · Empty (Retro Dark) | WF-SCR-10.S-empty | R5 reads pick a mood to save; no other region moves |
| 3 | Check-in · Loading (Retro Dark) | WF-SCR-10.S-loading | R1 keeps the four words, a loading line sits under them |
| 4 | Check-in · Energy (Retro Light) | — (not drawn) | R2 in place of R1, light theme — the save bar stays |
| 5 | Check-in · Mood · Largest text (AX adapted) (Retro Dark) | — (not drawn) | the words stack in one column under the question |
| 6 | Check-in · Energy (Retro Dark) | — (not drawn) | R2 replaces the mood scale; R3 and R4 stay below |
| 7 | Check-in · Mood (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |
| 8 | Check-in · Stress (Retro Light) | — (not drawn) | the stress scale in place of the mood scale, light theme |
| 9 | Check-in · Stress (Retro Dark) | — (not drawn) | R2 carries the stress step with its four words |
| 10 | Check-in · Tags & note (Retro Light) | — (not drawn) | R3 and R4 open under the summary chips, light theme |
| 11 | Check-in · Tags & note (Retro Dark) | — (not drawn) | R3 tags and R4 note stack under the summary chips |
| 12 | Check-in · Save error (Retro Dark) | WF-SCR-10.S-error | R5 swaps to an error line with Try again; answers kept |
| 13 | Check-in · Tags & note · Writing (Retro Dark) | — (not drawn) | R4 focused: placeholder, 2 pt boundary, counter "0 / 500" (CR-67) |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-10, SCR-10.B01…B05 |
| 0.2 | 2026-10-20 | SCR-10.B02 merged into one region (R2, the energy and the stress questions); the regions after it are renumbered and every cross-reference updated | WF-SCR-10, SCR-10.B02 |
| 0.3 | 2026-10-23 | CR-07 · H: Save is available from the mood step on | WF-SCR-10.S-default |
| 0.4 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-10 supersede conflicting slots | WF-SCR-10 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-10, WF-SCR-10.S-default, WF-SCR-10.S-empty, WF-SCR-10.S-loading, WF-SCR-10.S-error, TOK-62, TOK-07 |
| 0.6 | 2026-10-27 | CR-67: note field boundary, placeholder and writing state; tap outside or scroll puts the keyboard away | WF-SCR-10 |
