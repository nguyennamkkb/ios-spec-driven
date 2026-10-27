---
spec: 04-wireframes/WF-SCR-21-watch-checkin
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-21-watch-checkin@0.6
updated: 2026-10-27
---

# WF-SCR-21 · Wireframe Watch check-in
Trace: SCR-21, DD-01, DD-03, DD-04, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-21` wins (Figma is the source of truth).

## References

- Screen: SCR-21 — save mood, energy and stress on the wrist in under five seconds after a wrist raise, without taking the phone out
- Surface: watch (from the screen file)
- Governing principles: DD-01 (one accent on the face, every other orange is a data mark) · DD-03 (the reading and its word lead) · DD-04 (the save is a haptic, not a motion) · DD-06 (every level is a word) · DD-07 (the entry belongs to the user and is never lost)
- Target overrides in §7 of the direction: DD-02 is overridden — the watch screen is one reading plus one action · DD-05 is overridden — the wrist face is the surface, so there is no card on it
- Option chosen in step 3: A — one scale at a time, tapped through, with the entry saving itself after the last scale

## Layout regions

### R1 · Where I stand
- Blocks: SCR-21.B01
- Priority: primary — the wrist was raised to see today's stress level; this region answers it without any scroll at the smallest case
- Surface: L0 none — the wrist face is the surface itself; a card here would be a container inside a container (DD-05 is overridden on this target)
- Relation: R1 is the region the wrist is raised for; R2 takes it over while a scale is being answered and hands the new word back to R1 when the entry saves
- Principle: DD-03

### R2 · The scale in hand
- Blocks: SCR-21.B02
- Priority: secondary — it is the work of the moment, but it is entered after the glance and gone after three taps
- Surface: L0 none — the words sit directly on the face; only the chosen word carries the accent (TOK-57)
- Relation: R2 covers R1 while a scale is open; one scale is shown at a time and its name tells the user which of the three is being answered
- Principle: DD-01

### R3 · The queue
- Blocks: SCR-21.B04
- Priority: tertiary — it appears only when the phone is out of reach, and it is one line of reassurance
- Surface: L0 none — a line on the face, never a banner or a card
- Relation: R3 appears under R1 after a save the phone could not receive; it never replaces R1 and never blocks the next check-in
- Principle: DD-07

### R4 · The complication on the watch face
- Blocks: SCR-21.B03
- Priority: tertiary — it is the way in, not a step of the check-in
- Surface: L0 none — the face carries it directly; the accent is used for today's value alone (TOK-57)
- Relation: R4 lives outside the app: tapping it opens this screen at R1; it refreshes after a save and at the day's rollover, and it always shows the last known value with its time so a stale value never looks current
- Principle: DD-01

## Content slots

- **stress-word** · level word · source: PRD §8 stress scale, the last entry of the day · one of Calm, Mild, Tense, Overloaded · type TOK-56 · color TOK-04 · overflow: never truncated — the face is sized for one word
- **stress-mark** · level mark · source: the same stress level · one mark whose size carries the level, drawn in the colour of that stress level (TOK-22 to TOK-25) · overflow: shrinks to the smallest legible size, never disappears
- **last-time** · time · source: the timestamp of the last entry · one time value, written as "last at 09:12" · type TOK-31 · color TOK-05 · overflow: never truncated; it is the first slot dropped when the face is small
- **not-recorded** · text · source: no entry yet today · one fixed line, "Not recorded" · type TOK-56 · color TOK-05 · overflow: never truncated
- **scale-name** · label · source: the PRD §8 scale being answered · one of Mood, Energy, Stress · type TOK-30 · color TOK-05 · overflow: never truncated
- **scale-word** · control label · source: one word of the open scale · four words, one chosen at a time — listed best-first (CR-07 · G) — Mood: Light, Steady, Unsettled, Heavy · Energy: Charged, Steady, Low, Drained · Stress: Calm, Mild, Tense, Overloaded · type TOK-30 · color TOK-04 · overflow: never truncated; the set is read one word at a time so four words never share the face
- **queue-line** · text · source: the sync state of the shared store · one fixed line, "On the watch · syncs when the phone is back" · type TOK-31 · color TOK-05 · overflow: wraps to two lines on the smallest case, never truncated
- **complication-mark** · level mark · source: today's stress level · the mark of the level, sized by the level, in the single face accent (TOK-57) · overflow: the small circular variant keeps the mark and lets the word live in the face's label slot
- **complication-label** · text · source: the watch face's own label slot · one word naming the scale the complication carries, "Stress" · type TOK-31 · color TOK-05 · overflow: never truncated
- **today-rule** · mark · source: the current day · one rule under the complication's value marking that the reading is today's, never a second accent · overflow: never truncated

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| stress-word (R1) | tap | enters R2 with the Mood scale open | haptic.select TOK-51 | the wrist was raised for the reading; the tap is the shortest way into the real job (DD-01) |
| scale-word (R2) | tap | selects that word for the open scale and moves on to the next scale; after the third scale the entry saves by itself, the "Saved" screen confirms it, and R1 returns with the new word and the new time | haptic.select TOK-51 per word, haptic.success TOK-52 on the save | one question at a time and no confirm tap, so the hand can go back to whatever it was doing (DD-04) |
| scale list (R2) | Digital Crown | scrolls the four words of the open scale; the crown moves the selection and never changes a value by itself | haptic.select TOK-51 as each word is passed | every step has a non-touch alternative, and the crown is the wrist's natural scroll (DD-03) |
| complication (R4) | tap | opens this screen at R1 in S-default | none | the face carries the fact so the check-in needs no app opened (DD-03) |
| queue-line (R3) | tap | nothing — the line is not a control | none | the queue is a statement about the user's own data, not a task (DD-07) |

- Hand-off to the phone: a note, a tag or a photo is out of scope on the wrist — asking for one opens SCR-10 on the phone instead of opening an editor on the face.

## States

### WF-SCR-21.S-default · The wrist was raised
- R1 shows today's stress word with its mark and the time of the last entry
- R2 is closed and R3 is absent, because the last save reached the phone
- The complication in R4 shows the same word and marks it as today's

### WF-SCR-21.S-empty · Nothing recorded today
- R1 shows the "Today" label over "Not recorded" and "no check-in yet", and carries the "Check in" control under them
- No mark at all is drawn for the empty day — an empty mark would read as a level (DD-06)
- The "Check in" control opens R2 at the Mood scale, so the first check-in of the day never needs the phone

### WF-SCR-21.S-loading · The watch has never synced
- R1 keeps its shape with the last known word when there is one; the glance never waits on a sync
- With no data at all, R1 shows the first-launch state — "First time" over "Hello", "Check in now — it syncs once your iPhone connects." and a "Check in" control — so the first check-in is saved on the watch and syncs when the phone connects

### WF-SCR-21.S-offline · The phone is out of reach
- R3 appears under R1 after a save: "On the watch · syncs when the phone is back"
- The next check-in still works; the queued entry merges into the shared store when the phone returns, and nothing is lost in between

### WF-SCR-21.S-success · The entry is saved
- After the third scale the face shows the "Saved" screen: "Saved" over the three chosen words, "Steady · Low · Tense", with the queue line under them when the phone is out of reach
- The "Saved" screen is what confirms the entry; it shows briefly and returns to R1 with the new word and the save time, so a save is never a bare tick on the wrist
- The save itself fires haptic.success (TOK-52) as the "Saved" screen appears, and the reading is never covered by a message the user has to dismiss

## Adaptivity

- Always-On (luminance-reduced): the word and its mark stay readable in TOK-04; the time dims to TOK-05; the face never shows a second accent
- Smallest case size: R1 keeps the word and the mark; the time line is dropped first; in R2 the four words stay legible because they are the only controls, and the scale name shortens to its first word
- Largest Dynamic Type: the word in R1 and the chosen word in R2 keep their full size; the queue line wraps rather than truncating
- VoiceOver: reading order R1 → R2 → R3; a level is announced as the word and its place in the scale ("Stress, Tense, 3 of 4"), the mark is decorative and hidden, the time reads as "last entry at 09:12", and the complication announces today's word with the mark hidden
- Reduce Motion: the move between R1 and R2 is an instant change with no scale animation; the save is a haptic, not a motion (TOK-48 falls back to an instant state change)

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The chosen word in R2 and the value in R1 carry the single face accent (TOK-57); nothing else on the face is accented and the complication shows one accent mark |
| DD-03 | R1 is the reading and its word, with the time as the smaller unit beside it; there is no chart on the wrist |
| DD-04 | The save is a haptic (TOK-52), not a motion; nothing animates on the face and Reduce Motion removes the transition |
| DD-06 | Every level is a word — the mark never carries the level alone, and the four words of the open scale are the only controls in R2 |
| DD-07 | The queued entry is stated in plain words and is never lost; nothing on the wrist scores, streaks or praises the user |

- Anti-goals respected: one accent family (TOK-57) plus the stress level marks — no other hue · one accented element per state — no second filled block · no gradient and no glow · no card anywhere, so no nested cards and no card holding a single label · two type families at most (TOK-56 with TOK-31 as its unit) · no chart, so no chart without numbers · no orange text below large size.
- Signature motifs used: the number with a smaller unit (the time under the word in R1) · the level's mark sized by level (R1 and R4) · the today rule on the complication (R4).
- Vocabulary: PRD §8 words only — the three scales verbatim (Mood: Heavy, Unsettled, Steady, Light · Energy: Drained, Low, Steady, Charged · Stress: Calm, Mild, Tense, Overloaded), "Not recorded", "no check-in yet", "Saved", "On the watch · syncs when the phone is back".
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the only marks on the face carry a level.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the glance is one reading, the crown never changes a value silently, and every step has a touch alternative.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-21 and to DD-01, DD-03, DD-04, DD-06, DD-07
- ✅ Every SCR-21.Bxx block sits in exactly one region — B01 in R1, B02 in R2, B04 in R3, B03 in R4; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Exactly one primary glance region (R1), fully visible without scrolling at the smallest case; R2, R3 and R4 are secondary or tertiary
- ✅ Digital Crown and scroll behaviour are described, with the haptic each one fires
- ✅ Short-session states present: default, empty, loading that never blocks the glance, offline queue, success through the "Saved" screen
- ✅ Adaptivity covers always-on, the smallest case size, the largest Dynamic Type, VoiceOver reading order and Reduce Motion
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Watch check-in · board (Retro Dark) | — (board of sub-states) | one board; eight sub-states inside, the wireframe keeps R1 to R4 |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-21, SCR-21.B01…B04 |
| 0.2 | 2026-10-23 | CR-07 · G: scale words listed best-first | WF-SCR-21 |
| 0.3 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-21 supersede conflicting slots | WF-SCR-21 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-21, TOK-05 |
| 0.4 | 2026-10-23 | CR-13 review pass 2: queue line reads "On the watch · syncs when the phone is back", success returns through the "Saved" screen, the empty and first-launch states quote the board | WF-SCR-21, TOK-31, TOK-52 |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
