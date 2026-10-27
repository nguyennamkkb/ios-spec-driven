---
spec: 03-screens/SCR-09-today
version: 0.9
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-23
---

# SCR-09 · Today

Trace: F-01
Kind: home
Surface: iphone
Status: active

## Goal

Let the user read today's state and check in again in one tap, without scrolling to find either.
Success metric: a second check-in of the day takes ≤ 2 taps from launch; ≥ 45 % of sessions open Today and save a check-in in the same session (KPI-02).
First Glance: today's state — the day's colour, its word, and the delta against the last week — because the user opens the app to answer "how am I today".
Value contract: the check-in is always one tap away, and everything on the screen comes from the user's own entries.

## Usage context

- Persona: PER-01 (evening, one hand, wants the entry done) and PER-02 (a mid-day pause between meetings)
- Moment and mood: brief, distracted; will leave in under 20 seconds if the entry is not obvious
- Comes from: launch (returning user), a widget tap (`SCR-23`, `SCR-24`), the watch hand-off (`SCR-21`), a notification
- Surface context: iPhone in hand, portrait; the first screen after onboarding; one-handed reach matters

## Functional blocks

### SCR-09.B01 · Today's reading
Trace: F-01
Status: active

- Function: state the day as it stands — the mean of its entries, as a word and a value, plus what changed against the previous week.
- Data: today's day word and value ("Steady · 2.5" for two check-ins of Steady and Unsettled — a mean of n entries can only take values in steps of 1/n), the number of entries today, the delta against the last seven days in words ("a little steadier than last week"); before any entry: "Not recorded yet".
- Actions: open the day (`SCR-17`) when an entry exists.

### SCR-09.B02 · Check in
Trace: F-01
Status: active

- Function: start or repeat the check-in in one tap.
- Data: one primary action, "Check in" when the day is empty or "Check in again" when it already has an entry; the time of that entry is carried by the band's meta line ("2 check-ins · last 09:12"), not by the action.
- Actions: open `SCR-10` with the mood step ready; the action is the only filled block on the screen.

### SCR-09.B03 · The reset offered after a hard reading
Trace: F-04
Status: active

- Function: after a Tense or Overloaded save, offer the user's own reset first, matching the level.
- Data: one line ("Tense — a 30-second reset?") and the reset from `profile.reset`; absent when the stress level is Calm or Mild or not recorded.
- Actions: start the reset in `SCR-15`; dismiss with one tap and the offer does not return for that entry.

### SCR-09.B04 · Today's care
Trace: F-22
Status: active

- Function: tick up to five small habits once a day, outside the check-in, so the check-in stays three taps.
- Data: the user's habits with their names; "not done" as the unstored state, never "failed"; the count "2 of 4".
- Actions: tick or untick each habit; manage habits in `SCR-18`. Absent until at least one habit exists.

### SCR-09.B05 · This week at a glance
Trace: F-05
Status: active

- Function: give the smallest period view and a way into the week's read.
- Data: the current week as seven weekday labels ("Mon · Tue · Wed · Today · Fri · Sat · Sun"), with today's cell labelled "Today" in place of its weekday; the count of days recorded ("4 of 7 days"); one line into `SCR-14`. At the largest text size the strip becomes seven rows carrying each day's name and word ("Monday · Unsettled", "Friday · —" for a day with no entry).
- Actions: open `SCR-14`; open any day in `SCR-17`.

### SCR-09.B06 · The Plus card at the end (Free only)
Trace: FL-08
Status: active

- Function: close the scroll with one upsell for Free users — the Plus card sits after the week card as the last block of the scroll; Plus users never see it.
- Data: a violet card with the banner `today-plus-banner` (321:181); the kicker "Plus", the title "More from your record" and three additions ("• Charts and AI reads for mood, energy and stress", "• Compare every period", "• Monthly recap and export"); the pill "Plus free for 7 days" and the fine print "Free for 7 days, then $3.99/month. Cancel anytime." — the 7 and the $3.99 follow the Monthly offer, and the Figma copy is its 7-day case.
- Actions: tapping the card opens `SCR-19` titled "More from your record". The card is drawn only when Today is loaded, the user is on Free, the Monthly plan carries a trial and FR-272 allows it; it carries no dismiss (not drawn on Figma).
- Source: Figma `107:20905` in frame `107:20775`; banner asset AST-281.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b5_02 Insight Timer (G1) | A log row above two named analysis sections, a period control beside each title | A one-line explanation of what each section means; period beside the title | Emoji on a chart; colour-only series | Partly: the section split and the explanation fit; the emoji and colour-only encoding do not (DD-06) |
| b1_11 (G2) | Today is the only coloured column in a neutral strip; a delta line under the number | Accent reserved for now; the delta stated in words | Unlabelled icon dock | Yes — DD-01 and DD-03 |
| b5_04 (G2) | One mark per unit, an accent ring on the current unit, a count line below | A plain count line instead of a percentage | Marks that need a word elsewhere | Yes — DD-03 |

### Block SCR-09.B01

| Criterion | Option A: the state band with the day's word and delta | Option B: a chart of the last seven days |
|---|---|---|
| Steps to answer "how am I today" | 1 glance | Read a chart, then infer |
| Fit with DD-01 | The day's mark is one accent; the band is the one filled block | A chart adds a second accent surface and competes with the check-in |
| Informed by | b1 G2, b5 G2 | b5 G1 (02) |
| Risk / build cost | One value, one word, one delta line | A chart component, an axis, a legend and empty-day handling |
| Accessibility | A sentence a screen reader can repeat | A chart needs a table equivalent to be legible |

**Choice:** A — because DD-03 says the number stays primary and the chart supports it; the direction's structural signature is the state band with a period delta, and a chart here would put a second accent surface on the screen where the check-in must stay the only filled block.

## Delight moments

- When a second entry of the day is saved, the day's value moves and the delta line rewrites itself, so the user sees their day being averaged rather than overwritten (DD-03).

## Image need

- none — every value on this screen is the user's own data; a picture would be the only element not made of their record.

## Edge cases

- First launch: never seen in this state — onboarding hands over with one entry saved.
- No data: "Not recorded yet" with the check-in as the only action; the week strip shows seven empty days.
- A lot of data: the band still shows one day; older days live in `SCR-12` and the week line keeps a single count.
- Error / lost permission: if the shared store cannot be read, the screen states "Couldn’t read your entries" with "Your check-in still works." and a "Try again" action, and the check-in action stays available.
- Habits: none configured → the block is absent rather than empty.
- Largest text size: blocks stack; the delta line wraps to two lines; the check-in action stays within reach.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One filled block: the check-in. The day's mark is the only accent inside the band; the week strip keeps today ringed, not filled |
| DD-02 | The screen answers one question — how today is; habits and the week line sit below it in that order |
| DD-03 | The value and the word lead; the week strip supports them |
| DD-05 | Each block is one meaningful group; no block is nested inside another |
| DD-06 | Every day states its word; the ring marks today instead of relying on hue |
| DD-07 | No streak, no points; habits are never "failed" |

- Anti-goals respected: one accent family; one filled block; no gradient or glow; at most four containers and no nesting; no chart without numbers; mood colours only on mood marks.
- Signature motifs used: the state band with period delta; the mood colour of the day; the ink pill for the check-in; today ringed in the week strip.
- Vocabulary: PRD §8 words only — Heavy · Unsettled · Steady · Light; Calm · Mild · Tense · Overloaded; "Not recorded"; habits as done or not done.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); every scale uses PRD §8 words
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-05, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind home; matches `_inventory.md`
- ✅ Every block traces to an F or FL edge (F-01, F-04, F-22, F-05, FL-08 for B06)
- ✅ Blocks ordered by value: today, check in, the reset, habits, week, the Plus card
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, large data
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- The header carries the **avatar** (opens `SCR-16` Badges; a yellow dot marks a new badge) and the **gear** (opens `SCR-18`) (#5, #22).
- The last check-in time sits in the state band ("2 check-ins · last 09:12"), not under the check-in button; the week card opens `SCR-14` from its ↗ icon (#22).
- The screen sits in the three-tab bar — **Today** · **History** · **Tools** — with Today active.

## States drawn or dropped (CR-09, 2026-10-23)

- Drawn: seven frames — the default screen (Retro Dark and Retro Light), the heavy day, the empty day, the loading state, the error state and one largest-text frame.
- Largest text: the week card lists the seven days as rows (initial · day name · word), using CMP-R02 WeekStrip Size=Largest text; a second line "last at 09:12" sits under the reset offer; the screen scrolls (10:6401).
- Empty: eyebrow "0 check-ins", title "Not recorded yet today", support "Three taps, no typing.", commit "Check in"; care "0 of 4"; week "3 of 7 days".
- Heavy day: word "Heavy", value "1.3 / 4", "3 check-ins · last 18:40", delta "Heavier than last week. Go gently.", reset offer "Overloaded — a 30-second reset?".
- Loading: the band keeps the date and the check-in action only — no word, value or delta — and the week link reads "See the week".
- Error: "Couldn’t read your entries" with "Your check-in still works." and "Try again"; the care count reads "—" and the week link reads "See the week".

## Copy as built (CR-10, 2026-10-23)

- Empty: eyebrow "0 check-ins" · title "Not recorded yet today" · "Three taps, no typing." Heavy day keeps the delta line "Heavier than last week. Go gently." (the one supportive phrase allowed on Today).
- No change (spec-level, CR-15): delta "About the same as last week" (FR-042.AC4).
- Default: date "Thursday 22 Oct" · delta "A little steadier than last week" · band meta "2 check-ins · last 09:12" · commit "Check in again" · reset offer "Tense — a 30-second reset?" with "Start" · care title "Today's care" / count "2 of 4" / habits "Water" · "Walk" · "Stretch" · "Read" · week title "This week" / "4 of 7 days" · tabs "Today" · "History" · "Tools" · loading and error week link "See the week".
- Week strip, every state: "Mon" · "Tue" · "Wed" · "Today" · "Fri" · "Sat" · "Sun" — seven weekday labels, today's cell labelled "Today" in place of its weekday. Day names and day words are printed only by the largest-text frame, one row per day: "M" · "Monday" · "Unsettled", "T" · "Tuesday" · "Steady", "W" · "Wednesday" · "Light", "T" · "Today · Thursday" · "Steady", "F" · "Friday" · "—", "S" · "Saturday" · "—", "S" · "Sunday" · "—".
- Largest text, under the reset offer: the second line "last at 09:12"; the screen scrolls inside the screen height.
- Plus card (CR-57): kicker "Plus" · title "More from your record" · additions "• Charts and AI reads for mood, energy and stress" · "• Compare every period" · "• Monthly recap and export" · pill "Plus free for 7 days" · fine print "Free for 7 days, then $3.99/month. Cancel anytime.".
- Check-in saved toast (`FBK-01`): "Steady · saved" · "Today now reads 2.5".
- New badge toast (`FBK-02`): "New badge · Five light days" · "5 days read Light · earned today" · action "See".

## States drawn (columns, left→right)

> CR-13: Figma is the source of truth. Each column is a state frame in section 09 of the Figma file; the default state is the first column. A screen may therefore have several state screens.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | `SCR-09 · Today · Default (Retro Dark)` | default | — |
| 2 | `SCR-09 · Today · Default (Retro Light)` | light theme | same copy and layout on the light palette |
| 3 | `SCR-09 · Today · Heavy day (Retro Dark)` | heavy day | word "Heavy", 1.3 / 4, 3 check-ins, "Heavier than last week. Go gently.", reset offer "Overloaded" |
| 4 | `SCR-09 · Today · Empty (Retro Dark)` | empty day | "0 check-ins", "Not recorded yet today", "Check in", care 0 of 4, week 3 of 7 days |
| 5 | `SCR-09 · Today · Loading (Retro Dark)` | loading | band holds the date and the commit only; week link reads "See the week" |
| 6 | `SCR-09 · Today · Error (Retro Dark)` | error | "Couldn’t read your entries", "Your check-in still works.", "Try again"; care "—" |
| 7 | `SCR-09 · Today · Largest text (AX adapted) · full scroll (Retro Dark)` | largest text | week card becomes seven rows (initial · day name · day word, "—" for a day with no entry); a second line "last at 09:12" sits under the reset offer; the content scrolls inside the screen height rather than growing the screen |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-09, SCR-09.B01…B05 |
| 0.2 | 2026-10-23 | Example value made reachable for two entries (2.5) | SCR-09.B01 |
| 0.3 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-09 |
| 0.4 | 2026-10-23 | CR-09: states drawn / dropped | SCR-09 |
| 0.5 | 2026-10-23 | CR-10: copy as built in Figma | SCR-09 |
| 0.6 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-09 |
| 0.7 | 2026-10-23 | CR-13 review pass 2: band meta carries the last time, error line quoted as "Couldn’t read your entries", weekday-only strip labels, largest-text second line and scrolling, FBK-01/FBK-02 toast copy | SCR-09, SCR-09.B02, SCR-09.B05 |
| 0.8 | 2026-10-23 | CR-15: the no-change delta "About the same as last week" | SCR-09.B01 |
| 0.9 | 2026-10-27 | CR-57: Plus card at the end for Free users | SCR-09, SCR-09.B06 |
