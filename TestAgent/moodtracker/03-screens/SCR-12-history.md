---
spec: 03-screens/SCR-12-history
version: 0.14
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-24
---

# SCR-12 · History

Trace: F-02
Kind: main
Surface: iphone
Status: active

## Goal

Let the user read a month or a whole year as a field of day colours and open any past day, without scrolling through a list.
Success metric: the whole month visible in one screen at the default text size; a past day opened in ≤ 2 taps; the year reachable in 1 tap from the month.
First Glance: the field of days — the shape of the month before any number — because that is the question the user came with.
Value contract: every day's colour is the mean of its own entries, every level is also written as a word and a count, and nothing here is behind the plan.

## Usage context

- Persona: PER-03 (wants the record back after losing one), PER-01 (wants to see the month at a glance)
- Moment and mood: reflective or checking a claim ("was last week really that bad?"); may be showing someone else
- Comes from: `SCR-09` week line, the tab bar, a widget (`SCR-24`), a recap link (`SCR-20`)
- Surface context: iPhone in hand, portrait; the range control switches month and year on the same screen

## Functional blocks

### SCR-12.B01 · The field of days
Trace: F-16
Status: active

- Function: show the period as day cells, each carrying the colour of its own mean, with the word of the nearest level available per day.
- Data: a month as its days with weekday names; the drawn cells carry their day numbers over the day's colour (the field prints 3 · 8 · 14 · 23–31 in the default frame; a full month elsewhere prints 1–31); a year as twelve months of days; a day with several entries shows its mean; a day with no entry is an empty slot; today is ringed; a day that has an entry also carries its level's face (TOK-66) at the day's own size, so the field reads as faces and colour rather than as colour alone.
- Actions: tap a day to open `SCR-17`; press and hold a day to read its value and word without leaving; swipe between months.
- Drawn: press and hold raises a day popover over the field with two lines — the day and its word ("Sun 18 Oct · Light") and the day's value with the number of entries behind it ("3.5 · 2 entries").
- Drawn: before three days exist the field carries one banner above it — "Your month starts here", "One day so far. Three days make the month readable — check in once a day." and one "Check in now" action — while the whole grid, the counts and the week goal stay as they are, and no picture is drawn.
- Drawn: when the store cannot be read the field keeps its grid and states the failure above it with one "Try again".
- Drawn (CR-70): on Free the year field is blurred under the "DUOMOOD Plus" pill (Figma `122:13221`); a tap anywhere on it opens `SCR-19` from the year. The year's period title, range control and counts stay readable. The month is never locked.

### SCR-12.B02 · The range control
Trace: F-02
Status: active

- Function: switch between the month and the year without leaving the screen.
- Data: two ranges, Month and Year; the period named once as the screen's largest word ("March 2026", "2026").
- Actions: switch range; step to the previous or next period.

### SCR-12.B03 · Counts per level
Trace: F-16
Status: active

- Function: state how many days sit at each level, so colour is never the only encoding.
- Data: four counts in the vocabulary's order ("Steady 11 · Light 6 · Unsettled 4 · Heavy 4") and the days recorded ("25 of 31 days recorded").
- Actions: tap a count to highlight those days in the field.
- Drawn: the count line reads "19 of 22 days recorded" above the four level counts, and on the year it reads "45 of 295 days recorded · since 3 Sep" under the twelve months.

### SCR-12.B04 · This week's goal
Trace: F-21
Status: active

- Function: show progress against the user's weekly target as filled days, never as a streak.
- Data: the target ("5 days a week"), the current week's count ("This week 3 of 5"), the days already recorded; absent when no goal has been set.
- Actions: open `SCR-18` to change the target.
- Drawn: the week-goal block belongs to the month — the year frame carries the counts line and nothing under it, so no week goal is shown on the year.

### SCR-12.B05 · Share the field
Trace: F-19
Status: active

- Function: export the period as an image, with notes and tags left out unless the user turns them on.
- Data: a preview of exactly what the image will contain — the field, the period, the counts; notes and tags off by default.
- Actions: preview, toggle notes and tags, share through the system sheet; nothing leaves the phone until the share is confirmed. Sharing the month or the year is a Plus feature (CR-70): on Free the preview still opens and shows the image, and "Share image" closes the sheet and opens `SCR-19` from the share instead of the system sheet.
- Drawn: no SCR-12 frame draws a share entry point on the month — the drawn copy begins inside the sheet, so the on-screen trigger is spec-level and undrawn: one quiet text action after the week goal (R5) whose label reuses the sheet's verb ("Share image") rather than adding a new word.
- Drawn: the preview sheet is titled "Share your month" (on the year it is titled "Share your year", spec-level copy, CR-15) and shows the image itself — "OCTOBER 2026", "DUOMOOD", and the same day field across the image's full width, with no summary line (CR-69) — with "Include notes" and "Include tags" above the line "Nothing leaves your phone until you share." and the "Share image" action.
- Built (CR-68): "Share image" opens the system share sheet, which offers "Save Image" because the app declares `NSPhotoLibraryAddUsageDescription` (add-only; nothing is read from the library). iOS asks once, the first time the user saves.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b6_01 (G1) | A counts row above a month grid, several marks on a multi-entry day, an analysis hand-off under it | The counts row above the field; several marks for several entries | Emoji faces as the mark; colour as the only difference | Yes — counts are numbers before the chart (DD-03) |
| b6_04 (G1) | The month named once, one mark per day, today ringed | One mark per day; today ringed rather than coloured | A second encoding on the same field; a share action competing with the field | Yes — DD-01 |
| b6_08 (G2) | A dense field with a legend pairing mark, word and count | The legend as mark + word + count | Five saturated hues; hue with no word | Yes — DD-06 |
| b6_09 (G3) | The period as the largest word, rows as type | The period as the screen's largest word | Colour-blocked rows with four hues | Yes — DD-03 |

### Block SCR-12.B01

| Criterion | Option A: one month field with the year one tap away | Option B: a scrolling list of days with a small month header |
|---|---|---|
| Steps to answer "how was the month" | 1 glance | Scroll and assemble |
| Fit with DD-01 | One mark per day, one ring for today | Rows carry repeated accent marks, diluting today |
| Informed by | b6 G1 (01, 04) | none — MKT-06 rejects the endless list |
| Risk / build cost | A reusable day-cell component for month and year | A list plus a header plus a second aggregation view |
| Accessibility | Each day is one element with its date, word and value | A list needs scrolling and still hides the month |

**Choice:** A — because MKT-06 records that users want the whole month visible at once, and the direction's first signature is the field of day colours; a list would also break DD-01 by repeating the accent on every row.

## Delight moments

- Pressing and holding a day reads its value and word in place, so the user can inspect the month without leaving it — the interaction signature of the direction (DD-03).
- **TIP-04 · History · Hold a day** says so once, over the field: "Hold a day to peek", then "See its word, value and check-ins without leaving the month.", with "Got it" or the ✕ to dismiss it (CR-33). It is dismissed for good after either action.

## Image need

- spec-only, not drawn — no SCR-12 frame carries a picture: the drawn empty state is a banner over the field, so AST-04 stays a fallback concept (the empty-state imagery role TOK-47) rather than a shipped layer: a hand holds one disc just above an empty month, so the first entry is the first cell that fills.

## Edge cases

- First launch: only the current month exists, with one day filled and the rest empty; the empty state is shown until three days are recorded.
- No data: the field keeps its whole grid with the start-here banner above it and "Check in now" as the one action into `SCR-10`; no picture is drawn.
- A lot of data: a year of daily entries renders as twelve month blocks; the counts stay one line each.
- Error / lost permission: if the store cannot be read, the field states "Your entries couldn’t be read" with a retry; the share action is disabled rather than exporting an empty field.
- Goal absent: the goal block is absent, not zero — PRD §8 says no goal means none is shown.
- Largest text size: the counts wrap under the field; day cells stay tappable at 44 pt; the year scrolls.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent per day mark and a ring on today; the share action is quiet, not filled |
| DD-02 | The field is the subject; counts and goal sit under it in that order |
| DD-03 | The period word and the counts lead; the field is the chart and it never appears without its numbers |
| DD-06 | Each level has a word, a count and its own face (TOK-66); empty days are absence, never Heavy |
| DD-07 | The record is never paywalled and the goal never becomes a streak |

- Anti-goals respected: one accent family plus the four mood colours, used only on day marks; at most one filled block (none on this screen); no gradients or glows; no nested cards; no chart without numbers.
- Signature motifs used: the mood colour field with blended day means; today ringed; the period as the screen's largest word; the ink pill is not used because this screen has no single verb.
- Vocabulary: PRD §8 words only — the four levels in their order, "no entry" for an empty day, and the weekly goal as a number of days.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated as spec-only and undrawn (the build draws a banner instead); every level word and the day-mean rule come from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to an F (F-02, F-16, F-21, F-19)
- ✅ Blocks ordered by value: field, range, counts, goal, share
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03
- ✅ Edge cases cover first time, empty, error, a lot of data
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- Under the counts, a raised link card **"See the October recap"** with a sparkle and, on Free, a "Plus" badge opens `SCR-20` for the shown month (Plus) or the paywall (Free) (CR-47); the week-goal block stays the one filled block (#4).

## States drawn or dropped (CR-09, 2026-10-23)

- Largest text: the month field gains a list of recent days above it (date · word) with "Show all 22 days ›"; counts wrap; the week block hides its dots (55:17521).

## Copy as built (CR-10, 2026-10-23)

Quoted verbatim from the History frames as drawn on the 📱 Screens page.

- Period named once: "October 2026" on the month, "2026" on the year · range control "Month" · "Year"
- Counts: "19 of 22 days recorded" · "Steady 9" · "Light 4" · "Unsettled 4" · "Heavy 2" · year "45 of 295 days recorded · since 3 Sep"
- Week goal: "This week 4 of 5" · recap link "See the October recap"
- Hold a day (FBK-05): "Sun 18 Oct · Light" · "3.5 · 2 entries"
- Hold-a-day tip (TIP-04): "Hold a day to peek" · "See its word, value and check-ins without leaving the month." · action "Got it" · ✕ ("Open today" removed, CR-33)
- Fewer than three days: "Your month starts here" · "One day so far. Three days make the month readable — check in once a day." · action "Check in now" · a ✕ hides the banner for that month (CR-33)
- Loading: "Opening your entries…"
- Store unreadable: "Your entries couldn’t be read" · "Nothing is lost. Try again — check-in still works from Today." · action "Try again"
- Share sheet: no share label is drawn on the month frame — the trigger is spec-level; inside the sheet "Share your month" (year: "Share your year") · image title "OCTOBER 2026" · image footer "DUOMOOD" · toggles "Include notes" · "Include tags" · "Nothing leaves your phone until you share." · action "Share image"
- Largest text: "Thu 22" · "Show all 22 days ›"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. The Retro Dark month is the default, and the Retro Light frames change appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | History · Month (Retro Dark) | Default, month | The default column: October grid, today ringed, counts line, recap link, week goal; no share label is drawn — the trigger is spec-level (B05) |
| 2 | History · Empty (fewer than 3 days) (Retro Dark) | Fewer than three days | A banner above the grid: "Your month starts here" with the three-day rule and "Check in now"; the grid, the counts line and the week goal stay exactly as drawn; no recap link and no picture |
| 3 | History · Loading (skeleton) (Retro Dark) | Loading | No day carries a mark yet and "Opening your entries…" stands where the field's reading goes; the four level counts and the week goal are still printed; the days-recorded line is replaced by "Opening your entries…"; no recap link |
| 4 | History · Error (store unreadable) (Retro Dark) | Store unreadable | The failure is stated above the grid ("Your entries couldn’t be read") with "Try again"; the grid, the counts line and the week goal stay; no recap link |
| 5 | History · Month · Largest text (AX adapted) · full scroll (Retro Dark) | Month at the largest text size | Six recent day rows (date · word) with "Show all 22 days ›" sit above the field, which keeps its grid and day numbers; the frame grows past the screen height |
| 6 | History · Year (Retro Dark) | Year | Twelve months instead of one; the period reads "2026"; the counts line becomes "45 of 295 days recorded · since 3 Sep"; no week-goal block and no recap link |
| 7 | History · Share preview (Retro Dark) | Share preview | A sheet over the month with the image itself, the notes and tags toggles, the privacy line and "Share image" |
| 8 | History · Month (Retro Light) | Month, light appearance | Same content as column 1 in the light appearance |
| 9 | History · Year (Retro Light) | Year, light appearance | Same content as column 6 in the light appearance |
| 10 | History · Year · Locked (Free) (Retro Dark) | Year locked on Free | The year field blurred under the "DUOMOOD Plus" pill; title, range control and counts unchanged (CR-70) |
| 11 | History · Share preview · Year · Locked (Free) (Retro Dark) | Year share locked on Free | The year's share sheet: the field inside the image blurred under the "DUOMOOD Plus" pill; title "2026", toggles, privacy line and "Share image" unchanged (CR-71) |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft; the month and year are mood-only fields, energy and stress live on the day | SCR-12, SCR-12.B01…B05 |
| 0.2 | 2026-10-20 | CR-02 applied: the mood level now also carries its face (TOK-66) beside the PRD §8 word | SCR-12, SCR-12.B01, DD-06, TOK-66 |
| 0.3 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-12 |
| 0.4 | 2026-10-23 | CR-09: states drawn / dropped | SCR-12 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-12, SCR-12.B01…B05 |
| 0.6 | 2026-10-23 | CR-13 review pass 2: Empty keeps the field, counts and week goal with only a banner added; year shows no week goal; hold-a-day popover and TIP-04 copy added; share entry point marked spec-level; AST-04 picture spec-only; recap link absent in Empty/Loading/Error | SCR-12, SCR-12.B01, SCR-12.B04, SCR-12.B05 |
| 0.7 | 2026-10-23 | CR-15: the year's share preview title "Share your year" | SCR-12.B05 |
| 0.8 | 2026-10-24 | CR-20: share in the header; count highlight; loading, thin, error and largest-text states keep the field and counts | SCR-12.B01, SCR-12.B04, SCR-12.B05 |
| 0.9 | 2026-10-25 | CR-33: TIP-04 offers "Got it" and ✕; the thin banner can be hidden per month | TIP-04, SCR-12.B01 |
| 0.11 | 2026-10-27 | CR-68: the share sheet offers Save Image (add-only Photos permission declared) | SCR-12 |
| 0.12 | 2026-10-27 | CR-69: share image without the summary line; the field fills the image width | SCR-12.B05 |
| 0.13 | 2026-10-27 | CR-70: the year field and sharing are Plus; the year is blurred under a Plus pill on Free | SCR-12.B01, SCR-12.B05 |
| 0.14 | 2026-10-27 | CR-71: the year's share preview is blurred on Free | SCR-12.B05 |
