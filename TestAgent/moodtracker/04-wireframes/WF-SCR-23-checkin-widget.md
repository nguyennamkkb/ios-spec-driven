---
spec: 04-wireframes/WF-SCR-23-checkin-widget
version: 0.5
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-23-checkin-widget@0.5
updated: 2026-10-27
---

# WF-SCR-23 · Wireframe Check-in widget
Trace: SCR-23, DD-01, DD-03, DD-06, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-23` wins (Figma is the source of truth).

## References

- Screen: SCR-23 — log today's mood from the Lock Screen or Home Screen without opening the app
- Surface: widget (from the screen file)
- Families carried by this widget: systemSmall, systemMedium, accessoryCircular, accessoryRectangular, accessoryInline
- Governing principles: DD-01 (one accent: the commit; every other orange is a data mark) · DD-03 (the word and the time are the reading) · DD-06 (the level is a word, never a colour alone) · DD-07 (the widget never pushes; it updates only after a save, a watch merge or the day's rollover)
- Target overrides in §7 of the direction: DD-02 is overridden — one reading per family · DD-05 is overridden — the widget's own container is the only surface
- Option chosen in step 3: A — an in-place commit that saves today's mood, beside a deep link into the app

## Layout regions

Each region below belongs to one family. A block is placed once per family; where a family cannot carry it, the reason is written on the line.

### R1 · Today's reading (systemSmall)
- Blocks: SCR-23.B01, SCR-23.B03
- Priority: primary — the small family answers one question, "have I logged today", with the word and the time
- Surface: L0 none — the widget's own container is the only surface on this target (DD-05 is overridden); the small family carries no fill of its own, since it has no commit
- Relation: R2 sits under R1 and is the read-only "Check in" line, not a commit — the small family carries no faces and no in-place write, so the word is read first and the tap takes the user into the app; the small family keeps the word and the time and drops the level's mark, so the word carries the level alone (DD-06)
- Principle: DD-03

### R2 · The check-in link (systemSmall)
- Blocks: SCR-23.B03
- Priority: secondary — it is one line, "Check in", and it answers to the reading above it
- Surface: L0 none — a line of text on the widget's ground, not a filled control; systemSmall carries no accent of its own
- Relation: after the tap nothing changes in place — `SCR-10` opens with the mood question ready, because the small family has no room for the four faces the in-place write needs
- Not shown in systemSmall: SCR-23.B02 — the commit needs the four faces of the systemMedium family, so the small family deep-links instead of logging in place
- Principle: DD-07

### R3 · Today's reading (systemMedium)
- Blocks: SCR-23.B01, SCR-23.B03
- Priority: primary — the medium family keeps the same one reading and adds how many entries the day already holds
- Surface: L0 none — the widget's own container is the only surface on this target
- Relation: R3 reads "Today" over "Steady" and "2 entries", so the medium family states the count the small family has no room for; R4 sits under it with the same control, so the hierarchy of the small family is preserved rather than spread side by side
- Principle: DD-03

### R4 · The commit (systemMedium)
- Blocks: SCR-23.B02
- Priority: secondary — the one control, under the reading that names the four faces it saves
- Surface: L2 primary — the only filled element in the medium family (DD-01)
- Relation: R4 is where the four faces ("Heavy · Unsettled · Steady · Light") sit under "Log how you feel"; it logs in place and never grows a second verb
- Principle: DD-01

### R5 · The plus (accessoryCircular)
- Blocks: SCR-23.B03
- Priority: primary — the circular accessory is one glyph and one destination
- Surface: L0 none — a Lock Screen accessory is rendered in the system tint; the accent belongs to the whole accessory
- Relation: the circular accessory is a single "+" glyph, not a reading — it carries no level word, no mark and no time; the whole glyph is one tap target that opens `SCR-10` with the mood question ready
- Not shown in accessoryCircular: SCR-23.B01 and SCR-23.B02 — a circle this size has room for one glyph, so it offers the check-in rather than repeating the reading or writing in place
- Principle: DD-01

### R6 · Today's level and time (accessoryRectangular)
- Blocks: SCR-23.B01, SCR-23.B03
- Priority: primary — the rectangular accessory carries the app name, the word and the time, one line each
- Surface: L0 none — a Lock Screen accessory is rendered in the system tint
- Relation: the accessory reads "DUOMOOD" over "Steady · 09:12" with "Tap to check in" beneath it, and its whole area is the tap that opens `SCR-10`; the extra width buys the time and the tap label, never a second verb
- Principle: DD-01

### R7 · One line (accessoryInline)
- Blocks: SCR-23.B01, SCR-23.B03
- Priority: primary — the inline accessory is a single line of text and holds one reading
- Surface: L0 none — a Lock Screen accessory is rendered in the system tint
- Relation: the inline line carries the word and the time, and its tap opens SCR-10 like the other accessories
- Not shown in accessoryInline: SCR-23.B02 — an inline accessory is one line of text with no control of its own; the in-place write is offered by the systemMedium family alone, and every other family deep-links
- Principle: DD-03

## Content slots

- **level-word** · word · source: the day's mood level, PRD §8 mood scale · one of Heavy, Unsettled, Steady, Light · type TOK-58 · color TOK-04 · overflow: never truncated — the widget is sized for one word
- **level-mark** · level mark · source: the same mood level · one mark whose size carries the level, drawn in the colour of that mood level (TOK-14 to TOK-17); the small family keeps the word and the time only, so the mark is dropped there · overflow: shrinks to the smallest legible size, never disappears; in tinted mode it collapses to the system tint and the word still carries the level
- **last-time** · time · source: the timestamp of the day's last entry · one time value: "last at 09:12" in systemSmall and accessoryInline, "09:12" beside the word in accessoryRectangular; systemMedium trades it for "2 entries" and states the save time only after a tap ("Steady · saved 21:10") · type TOK-31 · color TOK-05 · overflow: never truncated; the accessoryCircular carries no time at all
- **not-recorded** · text · source: no entry yet today · one fixed line, "Not recorded", carrying the date · type TOK-58 · color TOK-05 · overflow: never truncated
- **commit-label** · control label · source: the control's own state · "Log how you feel" over the four faces before a tap, then the word that was saved with its time, "Steady · saved 21:10" · type TOK-30 · color TOK-64 · overflow: never truncated — the label changes instead of growing; systemMedium only
- **failed-label** · control label · source: a write that did not reach the store, in the systemMedium family · one line, "Couldn't save — tap to open" · type TOK-30 · color TOK-12 · overflow: never truncated; the tap opens `SCR-10`
- **checkin-link** · text · source: the deep link offered by systemSmall and by the accessories · one line, "Check in" in systemSmall, "Tap to check in" in accessoryRectangular, the glyph "+" in accessoryCircular · type TOK-58 · color TOK-04 · overflow: never truncated
- **inline-line** · text · source: the day's reading · one line, "Steady · last at 09:12", or "Not recorded" · type TOK-58 · color TOK-04 · overflow: never truncated; the time is dropped before the word

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| commit-label (R4) | tap | runs the intent in place in the systemMedium family: it writes today's mood into the shared store, updates the widget's own reading and states the word it saved; no screen opens | none — a widget cannot play a haptic (FR-136, CR-15) | the Lock Screen shows that the check-in landed without opening anything (DD-03) |
| checkin-link (R2) | tap | opens SCR-10 in S-default with the mood question ready, carrying the widget's date so a day cannot be mis-attributed; nothing is written from the widget itself | none | systemSmall has no room for the four faces, so it hands the logging over in one tap (DD-07) |
| level-word (R3) | tap | opens SCR-10 in S-default with the mood question ready, carrying the widget's date so a day cannot be mis-attributed | none | the widget answers "have I logged today" and hands the logging over in one tap, without pushing (DD-07) |
| accessory tap (R5, R6) | tap | opens SCR-10 in S-default with the mood question ready | none | the accessory has no room for a write control, so it is a deep link and nothing else (SCR-23.B03) |
| inline-line (R7) | tap | opens SCR-10 in S-default with the mood question ready | none | one line, one destination; the inline accessory states the reading and nothing else |

## States

### WF-SCR-23.S-default · The day is logged
- The reading shows today's word with its mark and the time of the last entry
- In systemMedium the commit is available and carries the single accent; it states what it saved the last time it was used. In systemSmall and the accessory families the reading ends in its one deep link ("Check in", "Tap to check in", or the "+" glyph), and nothing is written in place
- The widget changes only after a save, a watch merge or the day's rollover — it never refreshes on a timer (NFR-07)

### WF-SCR-23.S-empty · Nothing recorded today
- The reading shows "Not recorded" with the date; no empty chart and no invitation paragraph
- The deep link is still present, so the first entry of the day can be started from the widget in one tap; where the four faces are drawn (systemMedium) the commit is available too

### WF-SCR-23.S-placeholder · Before the first entry
- In the widget gallery and before the app has ever been opened, the level word, the level's mark and the time are redacted in TOK-59 and keep their shape, so the gallery shows the widget's structure and not an invented reading
- The deep link keeps its shape and its label but is inert in the gallery
- The word is never replaced by a sample value: the placeholder states what will appear there

### WF-SCR-23.S-error · The write did not reach the store
- The commit in systemMedium reads "Couldn't save — tap to open" in place, and that tap opens `SCR-10` so the check-in is not lost
- The reading keeps the last known word and its time, so the user can see that nothing changed; the failure is never silent

## Adaptivity

- Tinted rendering on the Lock Screen: the level's mark collapses to the single system accent and the commit loses its fill; the word, the time and the commit's label stay readable in the label colours, so the level is never carried by colour alone (DD-06)
- Accented rendering on the Home Screen: the mark keeps its mood colour and the commit keeps the accent; nothing else in the widget takes colour
- Always-On and luminance-reduced display: the reading dims with the system and stays legible; the commit's accent dims rather than disappearing, so the control is still findable
- Smallest family: the circular accessory is the "+" glyph alone, with no word, mark or time; the inline accessory keeps one line and drops the time before the word
- Largest Dynamic Type: the readout grows and the commit label wraps to at most two lines; the time shortens to "09:12" and is dropped before the word is shortened
- VoiceOver: the whole widget reads as "DUOMOOD, Steady, last entry at 09:12", followed by "Check in, button" in systemSmall or "Log how you feel, button" in systemMedium; the accessoryCircular reads as "Add, button" and the other accessories read the same way with the tap labelled "Open the check-in"; the mark is decorative and hidden

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The commit in R4 is the only filled element in the widget; the level's mark is a data mark in its own colour and no second orange appears in any family |
| DD-03 | The word and the time are the reading; the commit states the word it saved, so the Lock Screen shows the outcome without a screen, and the families without a commit say where their one tap leads |
| DD-06 | Every level is a word; the mark carries the level's size but never the level alone, and it survives tinted mode as a size rather than a colour |
| DD-07 | The widget updates only after a save, a watch merge or the day's rollover; there is no streak, no count of days and no pressure anywhere on it |

- Anti-goals respected: one accent family (the commit) plus the four mood marks on the level mark only — no other hue · one filled element per family — no second filled block · no gradient and no glow · no card inside the widget, so no nested cards and no card holding a single label · two type families at most (TOK-58 with TOK-31 as its unit) · no chart, so no chart without numbers · no orange text below large size.
- Signature motifs used: the level's mark sized by level (the reading in every family) · the word beside the value (the reading in every family) · the time as the smaller unit (the reading in the medium family).
- Vocabulary: PRD §8 words only — the four mood words (Heavy, Unsettled, Steady, Light), "Not recorded", "Couldn't save — tap to open", "Check in", "Tap to check in".
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no decorative icon, no gradient, no centred-everything, no token explosion; the widget is one reading and one verb.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; every tap target states where it leads, and the Lock Screen families stay readable with the colour removed.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-23 and to DD-01, DD-03, DD-06, DD-07
- ✅ Every SCR-23.Bxx block sits in exactly one region within each family — B01 and B03 in the reading regions and the accessories, B02 only in the systemMedium commit region, and B02 marked "not shown" in systemSmall, accessoryCircular and accessoryInline with the reason
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ One region group per supported family: systemSmall, systemMedium, accessoryCircular, accessoryRectangular, accessoryInline
- ✅ Slots sized to real data at the smallest family, with what is truncated first and what is never truncated
- ✅ WF-SCR-23.S-placeholder present: the redacted slots and the slots that keep their shape are named
- ✅ Every tap target names its deep-link intent and the state it lands in
- ✅ Adaptivity covers tinted and accented rendering, always-on, the smallest family, the largest Dynamic Type and VoiceOver
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Check-in widget · board (Retro Dark) | — (board of sub-states) | one board; two sizes plus three Lock Screen families, seven regions |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-23, SCR-23.B01…B03 |
| 0.2 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-23 supersede conflicting slots | WF-SCR-23 |
| 0.3 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-23 |
| 0.3 | 2026-10-23 | CR-13 review pass 2: systemSmall deep-links instead of committing, accessoryCircular is a "+" tap, "Couldn't save — tap to open", VoiceOver reads "DUOMOOD" | WF-SCR-23, SCR-23.B02, SCR-23.B03 |
| 0.4 | 2026-10-23 | CR-15: the widget commit carries no haptic | WF-SCR-23 |
| 0.5 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
