---
spec: 03-screens/SCR-20-recap
version: 0.6
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-20 · Recap

Trace: F-18
Kind: main
Surface: iphone
Status: active

## Goal

Show the month or year back to the user as a short record of their own — the dominant colour, the lightest day, the most-used tag, the check-in count — and let them share it.
Success metric: a recap read in ≤ 10 s; ≥ 25 % of users with a month of entries open it once per month; every figure links to the entries behind it.
First Glance: the period's dominant colour and its count, because that is the one-line summary of a month.
Value contract: every figure is computed from the user's own entries and can be opened to see the entries behind it — nothing is a summary without a way to check it.

## Usage context

- Persona: PER-01 (end of a term, wants to see it) and PER-03 (wants to share a record without exposing notes)
- Moment and mood: reflective, sometimes proud; wants something worth keeping
- Comes from: `SCR-12` (a period), a monthly notification, `SCR-14`
- Surface context: iPhone in hand, portrait; the period is chosen at the top and stays while the figures are read

## Functional blocks

### SCR-20.B01 · The headline of the period
Trace: F-18
Status: active

- Function: state the period and the one figure that summarises it.
- Data: the period named once; the dominant level and how many days it holds ("Steady · 11 days"); the day's own colour field, small, as the evidence.
- Actions: change the period between the month and the year.

### SCR-20.B02 · The figures of the record
Trace: F-18
Status: active

- Function: give the four figures that make the period a record.
- Data: the lightest day with its date and word; the most-used tag on Light days with the number of days; the check-in count; the change against the previous period in words ("steadier than February").
- Actions: open the entries behind each figure in `SCR-12` or `SCR-17`.

### SCR-20.B03 · The share
Trace: F-19
Status: active

- Function: export the period as an image that carries no private text unless the user asks for it.
- Data: a preview of the image with the field, the period and the figures; notes and tags off by default; the state of what is included stated in words.
- Actions: toggle the notes and tags, preview, share through the system sheet; nothing leaves the phone until the share is confirmed.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b8_25 Badge detail | A milestone named, its reason in plain language, its date, one share action | The reason in words under the name; a single share action | Confetti as the reward | Partly: the receipt structure fits; the celebration does not (DD-07) |
| b4_13 (G2) | A receipt of what happened, with one continue and one defer | The receipt names the action, not the app's feature | Gradient celebration, generic praise | Yes — DD-03 |
| b3_20 (G2) | One accent on the data mark, full-round bars with direct labels, a comparison stated in words | The comparison in words under the number | A second colour for a second metric | Yes — DD-01, DD-03 |

### Block SCR-20.B02

| Criterion | Option A: four figures, each linking to the entries behind it | Option B: one long summary sentence with the numbers inline |
|---|---|---|
| Steps to check a claim | 1 tap per figure | Read and trust |
| Fit with DD-01 | One accent on the dominant colour; the figures stay ink | A wall of numbers with no visual anchor |
| Informed by | b8 G3, b3 G2 | b4 G2 |
| Risk / build cost | Four figures with a drill-down each | One generated sentence, which needs a template per period and can drift from the data |
| Accessibility | Each figure is a labelled element with its own action | A long sentence is read as one block and cannot be checked |

**Choice:** A — because F-18 requires every figure to link to the entries behind it, which needs one element per figure; a single sentence would also need generated prose, and the PRD forbids generative analysis (MKT-07).

## Delight moments

- The lightest day of the period is named with its date and its words ("8 April · Light"), so the user gets one specific day back rather than a grade for a month (DD-03, DD-06).

## Image need

- none — the record is the user's own field and figures; the shared image is rendered from the same data on device.

## Edge cases

- First launch: never reached with an empty record; the entry into it is blocked until a period has entries.
- No data: a period with no entries states "Nothing recorded in this period" and offers the previous period.
- A lot of data: a year recap uses the same four figures computed over the year; the field stays one glance.
- Error / lost permission: an export failure states that the image could not be made and offers a retry; a figure that cannot be computed states which period it failed on rather than showing a zero.
- Privacy: notes and tags stay out of the image until the user turns them on, and the preview shows exactly what will be shared.
- Largest text size: the figures stack; the field stays small; the share action remains reachable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent: the dominant colour; the figures and the field stay quiet |
| DD-02 | One period, one record; the period switch is a control, not a second subject |
| DD-03 | Every figure is a number with its word, and the change against the previous period is stated in words |
| DD-06 | The dominant level, the lightest day and the tags all carry their words |
| DD-07 | The reward is the user's own record, not a mascot or a points total; the share never exposes notes by default (MKT-09) |

- Anti-goals respected: one accent family plus the four mood colours on mood marks only; one filled block at most; no gradients or glows; no nested cards; no chart without numbers.
- Signature motifs used: the mood colour field; the number with a smaller unit; the period as the screen's largest word.
- Vocabulary: PRD §8 words only — the four levels, the day mean, the tag labels.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (none, with a reason); all level words from PRD §8
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-18 or F-19
- ✅ Blocks ordered by value: headline, figures, share
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03 and DD-06
- ✅ Edge cases cover first time, empty, error, privacy
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- A mascot illustration sits beside the month headline (#29). Reached from `SCR-12` ("See the October recap ›").

## Copy as built (CR-13, 2026-10-23)

- Header: "Recap" with the period tabs "Month" · "Year"; the period is named once under them ("October 2026").
- The headline carries its own label above the four figures: "October · Mostly" / "Steady" / "9 of 19 days". The four figures under it are labelled in sentence case: "Lightest day" / "Sun 18" / "Light · 3.5"; "On light days" / "Exercise" / "3 of 4 Light days"; "Check-ins" / "27" / "on 19 days"; "Vs September" / "Steadier" / "2.7 vs 2.4". The year column reads "2026 · Mostly" / "21 of 45 days", "Sun 18 Oct", "7 of 10 Light days", "68" / "on 45 days" and "Since you started" / "Steadier" / "Oct 2.7 vs Sep 2.4".
- Share block: "Share as an image" · "The image shows the field, the month and these four figures." · "Include notes" · "Include tags" · "Preview & share".
- Empty: "Your first recap is on its way" · "October’s recap arrives on 1 Nov. 19 days so far — every check-in counts." · "See the month".
- Error: "This recap couldn’t be made" · "Your entries are safe. Try again in a moment." · "Try again".

## States drawn or dropped (CR-09, 2026-10-23)

- Year: same layout, the field shows twelve months, the figures count the year since the first entry (55:14358).
- Empty: StateMessage "Your first recap is on its way" with "October’s recap arrives on 1 Nov. 19 days so far — every check-in counts." and "See the month" (55:14493).
- Error: StateMessage "This recap couldn’t be made" with "Your entries are safe. Try again in a moment." and "Try again" (55:14626).
- Largest text and light theme are drawn as their own columns of the Month recap; both keep the four labelled figures and the share block (CR-11).

## States drawn (columns, left→right)

CR-13 (2026-10-23): the Figma build draws each state as its own column; every column below is a frame in `SCR-20` in file order, and the build wins on every conflict.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | SCR-20 · Recap · Month · full scroll (Retro Dark) | Month (default) | Default: the Month tab, "October 2026", the field with the four labelled figures and the share block; the frame is drawn at full scroll height. |
| 2 | SCR-20 · Recap · Year · full scroll (Retro Dark) | Year | The Year tab: header "2026", "2026 · Mostly" / "21 of 45 days", lightest day "Sun 18 Oct", "7 of 10 Light days", "68" / "on 45 days", "Since you started" / "Steadier" / "Oct 2.7 vs Sep 2.4". |
| 3 | SCR-20 · Recap · Empty (month not finished) (Retro Dark) | Empty | A StateMessage above the figures: "Your first recap is on its way" · "October’s recap arrives on 1 Nov. 19 days so far — every check-in counts." · "See the month". |
| 4 | SCR-20 · Recap · Error (Retro Dark) | Error | A StateMessage: "This recap couldn’t be made" · "Your entries are safe. Try again in a moment." · "Try again"; the figures stay behind it. |
| 5 | SCR-20 · Recap · Month · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text | The Month recap at the largest text size, scrolled to its full height; the figures stack and the share block stays last. |
| 6 | SCR-20 · Recap · Month · full scroll (Retro Light) | Light theme | The Month recap on the light ground. |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft; the share action added per F-19 | SCR-20, SCR-20.B01…B03 |
| 0.2 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-20 |
| 0.3 | 2026-10-23 | CR-09: states drawn / dropped | SCR-20 |
| 0.4 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-20, SCR-20.B01, SCR-20.B02, SCR-20.B03 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: curly apostrophes in the Empty and Error copy as drawn; the headline label is stated as separate from the four figure labels | SCR-20 |
| 0.6 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
