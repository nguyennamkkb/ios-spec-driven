---
spec: 04-wireframes/WF-SCR-26-checkin-intent
version: 0.2
status: approved
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-26-checkin-intent@0.4
updated: 2026-10-23
---

# WF-SCR-26 · Wireframe Check-in intent
Trace: SCR-26, DD-01, DD-02, DD-06
Status: active

## References

- Screen: SCR-26 — let Siri, Shortcuts or the Action button log today's mood without the user opening the app, and hand a fuller check-in to the app when it is needed
- Surface: extension:intents (from the screen file)
- Host chrome (drawn by the system, never redrawn here): the intent sheet's title row, the Shortcuts action list, the host's run control and its Cancel action, and the host's result card
- Governing principles: DD-01 (one accent on the result, nothing else in the host's surface) · DD-02 (the system finishes the short case; the app is opened only for what needs it) · DD-06 (every level is a word, spoken and displayed the same way)
- Target overrides in §7 of the direction: DD-05 is overridden — the intent runs in the system's own surface and adds no container of ours
- Option chosen in step 3: A — a one-line confirmation of the value, then save, instead of opening the app for every check-in

## Layout regions

### R1 · The value to be saved
- Blocks: SCR-26.B01
- Priority: primary — the host asked for a value; this is the one thing the user must read before anything is written, and the whole job of the extension
- Surface: L0 none — the intent has no container of its own; our contribution sits on the host's ground
- Relation: R1 is written before the run control is used; a value the host did not pass is asked for by the host, and it never appears here as a guess
- Principle: DD-06

### R2 · The confirmation
- Blocks: SCR-26.B02
- Priority: secondary — the value above it is what the user checks; the control is one step below in the reading order and is the only filled element (DD-01)
- Surface: L2 primary — the single accent in the host's surface (TOK-60)
- Relation: R2 states what was saved, the time, what was not recorded ("21:10 · energy and stress not recorded") and the one line that leads on, "Open for a full check-in"; after it runs, the host shows its own result and our regions are gone
- Principle: DD-01

### R3 · The hand-off
- Blocks: SCR-26.B03
- Priority: tertiary — it is used only when the user asks for a full check-in, a note or a photo
- Surface: L0 none — it is a row in the host's sheet, styled by the host's list conventions
- Relation: R3 sits below R2 and is never the default path; choosing it opens the app and takes the values already given with it
- Principle: DD-02

## Content slots

- **mood-level** · word · source: the PRD §8 mood value the host passed · one of Heavy, Unsettled, Steady, Light · type TOK-30 · color TOK-04 · overflow: never truncated
- **energy-level** · word · source: the PRD §8 energy value the host passed · one of Drained, Low, Steady, Charged · type TOK-30 · color TOK-04 · overflow: never truncated
- **stress-level** · word · source: the PRD §8 stress value the host passed · one of Calm, Mild, Tense, Overloaded · type TOK-30 · color TOK-04 · overflow: never truncated
- **value-preview** · text · source: the parameters the host passed · one line naming every value that was given, for example "Steady · Calm"; a value that was skipped is not named and no placeholder is shown for it · type TOK-30 · color TOK-04 · overflow: never truncated; the line grows with the number of values instead of shortening a word
- **confirmation-line** · text · source: the result of the write · one line, "Steady, saved for today" · type TOK-30 · color TOK-04 · overflow: never truncated
- **entry-time** · time · source: the timestamp of the entry · one time value, in the host's own format · type TOK-31 · color TOK-05 · overflow: never truncated
- **hand-off-line** · text · source: the request that needs the app · one line, "Open for a full check-in" · type TOK-30 · color TOK-04 · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| value-preview (R1) | — | nothing; the value is read, not touched | none | the value is shown before it is saved, so the user can hear what the system understood (DD-06) |
| host run control (R2) | tap | the intent writes today's entry into the shared store and the host shows the result; no screen of ours opens | haptic.success TOK-52 | the system finishes the short case entirely, so one word never costs an app launch (DD-02) |
| hand-off (R3) | tap | opens SCR-10 in S-default with the values already given and the remaining scales ready | none | a check-in that needs a note, a tag or a photo belongs in the app, where it can be finished (DD-02) |
| host cancel | tap | nothing is saved and the host dismisses the sheet | none | the user may refuse without a penalty (DD-07) |

## States

### WF-SCR-26.S-default · The value is in hand
- R1 shows the value that was spoken or typed, before anything is written; the host asks for the missing scales and offers the four words of each
- Nothing is guessed: an ambiguous word is resolved by asking which level was meant
- R2 is the only way the value is saved

### WF-SCR-26.S-loading · The host is writing
- The host shows its own progress while the store is written; our value line stays visible and no spinner of ours is added
- The host owns this state, so the sheet never changes its own layout while it runs

### WF-SCR-26.S-success · The entry is saved
- The host's result states "Steady, saved for today" with "21:10 · energy and stress not recorded", and offers "Open for a full check-in", in the host's own result card
- The Lock Screen widget updates with the new value, so the intent feels connected to the record without the app ever opening (DD-01)

### WF-SCR-26.S-error · The write did not reach the store
- The failure is stated in the host's result and nothing is lost; the value can be given again
- A request for a note or a photo opens the app instead of failing

- There is no empty state: the host always supplies a value before the sheet opens, and with no value the host asks instead of opening it

## Adaptivity

- Host size limits: the intent sheet can be shorter than a full screen; R1 and R2 stay together on the host's sheet without a scroll of our own, and R3 sits last and is never the default
- Dark mode: our one line follows the host's label colours (TOK-04 on the host's ground); the accent TOK-60 is the only colour the intent adds to the host's surface
- Dynamic Type: the value line wraps to two lines at the largest sizes and no word is ever truncated; the host's own controls scale with the system
- VoiceOver: reading order R1 → R2 → R3; the value is read as a word and never as a colour; the confirmation reads its full line; the hand-off reads its label and states that the app will open

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The confirmation in R2 is the only filled element and the only accent we add to the host's surface (TOK-60); nothing else is coloured |
| DD-02 | The system finishes the short case — one spoken value is saved without an app launch — and the app is opened only for a full check-in, a note or a photo |
| DD-06 | Every level is a word, spoken and displayed the same way; the value line names words, never colours or numbers |

- Anti-goals respected: one accent family (TOK-60) — no other hue · one filled element — no second filled block · no gradient and no glow · no card of ours, so no nested cards and no card holding a single label · one type family at most · no chart · no orange text below large size · no artwork anywhere on the host's surface.
- Signature motifs used: the word as the value (the value line in R1) · the confirm as the one verb (R2).
- Vocabulary: PRD §8 words only — the three scales verbatim (Mood: Heavy, Unsettled, Steady, Light · Energy: Drained, Low, Steady, Charged · Stress: Calm, Mild, Tense, Overloaded).
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the extension adds one line and one verb to a sheet the host already drew.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the host chrome is named and left alone, and the value is always visible before it is stored.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-26 and to DD-01, DD-02, DD-06
- ✅ Every SCR-26.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B03 in R3; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ The host chrome is named as context in References and is not redrawn as one of our regions
- ✅ The extension's own regions are minimal: one for the job, one for the confirming action, one for the hand-off
- ✅ The hand-off is described: what opens the app, what the host does on cancel, and what the host shows on success
- ✅ Adaptivity covers the host's size limits, dark mode, the largest Dynamic Type and VoiceOver
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Check-in intent · board (Retro Dark) | — (board of sub-states) | one board; five Siri and Shortcuts steps, the wireframe keeps R1 to R3 |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-26, SCR-26.B01…B03 |
| 0.2 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-26 |
| 0.2 | 2026-10-23 | CR-13 review pass 2: the hand-off reads "Open for a full check-in" and the confirmation carries the missing scales and that line | WF-SCR-26, SCR-26.B02, SCR-26.B03 |
