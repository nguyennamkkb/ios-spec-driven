---
spec: 03-screens/SCR-21-watch-checkin
version: 1.0
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-21 · Watch check-in

Trace: F-01
Kind: main
Surface: watch
Status: active

## Goal

Save mood, energy and stress on the wrist in under five seconds after a wrist raise, without taking the phone out.
Success metric: a full entry saved in ≤ 5 s and ≤ 4 taps; ≥ 30 % of the user's check-ins are made from the watch within the first month.
First Glance: today's stress level with its word, because the user glances to see where they stand before deciding to log.
Value contract: the wrist is the short way in — the same three scales, the same words, and nothing extra.

## Usage context

- Persona: PER-02 (walking to a meeting, phone in a bag) and PER-01 (on the way home)
- Moment and mood: short attention, one hand busy, possibly in motion
- Comes from: the watch face complication or the watch app
- Surface context: wrist raise on watchOS 11; a glance lasts about three seconds; the phone may be out of reach; Always-On dims the screen while the wrist is down

## Functional blocks

### SCR-21.B01 · Where I stand
Trace: F-01
Status: active

- Function: state today's stress level and its word, and the time of the last entry.
- Data: the last recorded stress word with its mark, the time ("last at 09:12"), or "Not recorded" before the first entry of the day.
- Actions: none; the glance is the job.

### SCR-21.B02 · The three scales
Trace: F-01
Status: active

- Function: record mood, energy and stress by tapping a word for each.
- Data: the three scales in the PRD's order, one scale at a time, four words each; the chosen word is stated as a word.
- Actions: tap one word per scale, with the Digital Crown scrolling the list and a touch alternative for every step; the entry saves automatically after the last scale, with a haptic confirmation.

### SCR-21.B03 · The complication
Trace: F-01
Status: active

- Function: let the watch face carry the same fact so the check-in does not need the app opened.
- Data: circular and rectangular families — today's stress level with its word; the small circular variant shows the level's mark with the word in the label.
- Actions: tap the complication to open the check-in; the data refreshes after a save and at the day's rollover.

### SCR-21.B04 · The queue
Trace: F-01
Status: active

- Function: tell the user their entry is safe when the phone is not reachable.
- Data: one line — "On the watch · syncs when the phone is back".
- Actions: none; the queued entry merges into the shared store on reconnect.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b7_04 (G1) | One number with its unit, one context line, a short labelled list; a dark ground that survives Always-On | One reading wins the glance; the accent stays on the value | Six rows at caption size; a colour key that is the only label | Yes — DD-03 and DD-01 |
| b7_02 (G3) | A chart comparing two contexts on the wrist | A direct comparison when it is the one job | A chart with three encodings on a 45 mm face | No — a chart cannot be read in three seconds (DD-03 inverted) |

### Block SCR-21.B02

| Criterion | Option A: one scale at a time, tapped through | Option B: a single screen with all three scales and three rows |
|---|---|---|
| Steps for the main task | 3 taps | 3 taps |
| Fit with DD-01 | One accent on the chosen word at a time | Three accent rows on a 45 mm face |
| Informed by | b7 G1 (04) | b7 G1 (04)'s list variant |
| Risk / build cost | Three short steps with a carried draft | One screen, three lists, more crown scrolling |
| Accessibility | One focus group per step; VoiceOver reads four words | Twelve words in one focus order |

**Choice:** A — because DD-02 keeps one question in front of the user and the watch has a three-second attention span; the reference b7 04 shows a list only because its device is larger, and the direction's rule is that the number and its word win the glance.

## Delight moments

- The entry saves itself after the last scale with a single haptic, so the wrist never needs a confirmation tap and the hand can go back to whatever it was doing (DD-04).

## Image need

- none — the watch is a numeric, word-based surface; an illustration would not survive a 45 mm face or Always-On.

## Edge cases

- First launch: the watch has no data before the first sync; the app says "Hello" and "Check in now — it syncs once your iPhone connects.", so the first check-in saves on the watch and syncs when the phone connects.
- No data: "Not recorded" is shown with the word, never as an empty mark.
- A lot of data: the glance shows today's value only; history stays on the phone.
- Error / lost permission: an unreachable phone queues the entry and says so; a rejected notification permission does not block the check-in.
- Stale data: the complication shows the last known value and its time, never a value that looks current.
- Always-On: the level's word and its mark stay; the secondary time dims.
- Phone disconnected: the queue state is stated, and the entry is merged on reconnect.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the chosen word or the current value; no second colour on the face |
| DD-02 | One scale at a time, then the save |
| DD-03 | The value and its word lead; the glance is one reading |
| DD-06 | Every level is a word; the mark never carries the level alone |
| DD-04 | The save is a haptic, not a motion; Reduce Motion removes the transition |

- Anti-goals respected: one accent family plus the level marks; no gradient or glow; no chart; no text below 11 pt; labels are three words or fewer.
- Signature motifs used: the number with a smaller unit; the level's mark sized by level; the today rule on the complication.
- Vocabulary: PRD §8 words only — the three scales verbatim, "Not recorded", "Saved", and "On the watch · syncs when the phone is back".
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric (≤ 5 s); First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); every level word from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-04, DD-06, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` watch, a declared target, matching `_inventory.md`
- ✅ The served F (F-01) has `Target: iphone, watch, widget`; blocks are few, glanceable, and the hand-off is named
- ✅ Every block traces to F-01
- ✅ Blocks ordered by value: the glance, the check-in, the complication, the queue
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-04
- ✅ Edge cases cover first launch, empty, error, stale data, phone disconnected
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- After saving, a **"Saved"** screen (word line + "On the watch · syncs when the phone is back" when offline) shows briefly, then returns to the glance (#16).
- On first launch the check-in **works offline**: "Check in now — it syncs once your iPhone connects." (#17).

## States drawn or dropped (CR-09, 2026-10-23)

- Empty: the glance reads "Today · Not recorded · no check-in yet" with "Check in" (board item 8); the complications carry the same fact as the level word rather than a placeholder ("TENSE · STRESS TODAY · Tense · last at 09:12").
- The board draws the three scales as separate steps ("Mood · 1/3", "Energy · 2/3", "Stress · 3/3"), the saved state with its queue line, the first launch that works offline, and Always-On with the word kept and the time dimmed.
- Nothing is dropped: every state in the board is described here or in `SCR-21.B01`…`B04`.

## Copy as built (CR-10, CR-13, 2026-10-23)

Every level word on this surface is set in sentence case, as written below; the display style no longer sets capitals (CR-27, CR-61).

- Queued save: "On the watch · syncs when the phone is back".
- Hand-off for a note, tag or photo (spec-level, CR-15): offered through Handoff as "Continue on iPhone"; the watch never opens the phone app by itself (FR-129, FL-09.E03).
- Glance: "Where you stand" · the stress word ("Tense") · "last at 09:12" · "Check in".
- Steps: "Mood · 1/3" with "Light · Steady · Unsettled · Heavy"; "Energy · 2/3" with "Charged · Steady · Low · Drained"; "Stress · 3/3" with "Calm · Mild · Tense · Overloaded".
- Saved: "Saved" · "Steady · Low · Tense" · "On the watch · syncs when the phone is back".
- First launch: "First time" · "Hello" · "Check in now — it syncs once your iPhone connects." · "Check in".
- Empty: "Today" · "Not recorded" · "no check-in yet" · "Check in"; the word wraps onto two lines inside the 180 pt column and carries no level mark (CR-27, CR-28).
- Complication: "Stress today" · "Tense" · "last at 09:12".

## States drawn (columns, left→right)

CR-13 (2026-10-23): the board draws every state of the watch app side by side; the column below is the one board frame for `SCR-21`, its items left→right, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-21 · Watch check-in · board (Retro Dark) | Board of eight items plus the complications | The board reads left→right as: every item opens with the app header "DUOMOOD" over the time "21:10"; then 1 Glance ("Where you stand" · "Tense" · "last at 09:12" · "Check in") · 2 Mood, 1 of 3 (four words) · 3 Energy, 2 of 3 (four words) · 4 Stress, 3 of 3 (four words) · 5 Saved, queued ("Saved" · "Steady · Low · Tense" · "On the watch · syncs when the phone is back") · 6 First launch, works offline ("First time" · "Hello" · "Check in now — it syncs once your iPhone connects." · "Check in") · 7 Always-On (the word stays, the time dims) · 8 Empty ("Today" · "Not recorded" on two lines · "no check-in yet" · "Check in", no level mark). The complications follow the app items: "TENSE" · "Stress today" · "Tense" · "last at 09:12". |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-21, SCR-21.B01…B04 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-21 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-21 |
| 0.4 | 2026-10-23 | CR-10: copy as built in Figma | SCR-21 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-21, SCR-21.B01…B04 |
| 0.6 | 2026-10-23 | CR-13 review pass 2: board header named, the queue line reads "On the watch · syncs when the phone is back", the first launch saves offline | SCR-21, SCR-21.B04 |
| 0.7 | 2026-10-23 | CR-15: the note, tag or photo hand-off is Handoff ("Continue on iPhone") | SCR-21 |
| 1.0 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
