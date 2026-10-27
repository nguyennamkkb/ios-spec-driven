---
spec: 03-screens/SCR-16-badges
version: 0.8
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
updated: 2026-10-27
---

# SCR-16 · Badges

Trace: F-06
Kind: main
Surface: iphone
Status: active

## Goal

Show the milestones the user has earned and what the next ones need, so the record itself is the reward.
Success metric: ≥ 40 % of users who have seven days of entries visit this screen once; a locked badge states the exact threshold that unlocks it.
First Glance: the earned set as one group with its count, because the number of earned milestones is the answer to "what have I done".
Value contract: a locked badge is a fact about the future, never a debt — nothing is lost, and no streak can break.

## Usage context

- Persona: PER-01 (wants a marker of effort) and PER-02 (uses milestones to keep a routine)
- Moment and mood: pleased or curious; suspicious of games that punish a missed day
- Comes from: `SCR-14` (a milestone line), a recap, Settings
- Surface context: iPhone in hand, portrait; a quiet, scannable set

## Functional blocks

### SCR-16.B01 · The earned set
Trace: F-06
Status: active

- Function: show every earned milestone with its own name, its reason and the date it was earned.
- Data: each badge with a name ("First week"), a one-line reason ("7 days with a check-in"), a date; the count of earned badges ("5 earned"). The set (F-06, CR-07 · K): First check-in (your first entry) · First week (7 days with a check-in) · First reset (finished one reset) · 25 check-ins · Five light days (5 days read Light) · Ten resets · A full month (a check-in on every day of a month) · 100 check-ins. Earned badges are listed newest first under the label "Earned · n"; the rest follow under a separate label, "Still ahead" (CR-07 · K).
- Actions: open one badge to read its full reason and the date it was earned.
- Drawn: the screen is headed "Badges" with the count beside it ("5 earned") and one line under the title ("Your record, counted. Nothing here can be lost."); the earned group is labelled "Earned · 5" and each row prints its name, its one-line reason and the date it was earned (newest first, ending at "First check-in · Your first entry · 3 Sep").

### SCR-16.B02 · The locked set
Trace: F-06
Status: active

- Function: show what is still ahead, with the exact threshold and no urgency.
- Data: each locked badge with its name ("Ten resets") and its threshold as a number ("3 of 10").
- Actions: none; locked badges are not tappable to start a task, because that would turn a record into a pressure device.
- Drawn: the locked group is labelled "Still ahead" and each row prints its name and its progress as a number of what is done ("3 of 10", "19 of 31 days", "48 of 100").

### SCR-16.B03 · The next one
Trace: F-06
Status: active

- Function: name the single closest milestone and what it needs.
- Data: three strings — the badge name ("Ten resets"), its progress ("3 of 10") and the line that it arrives on its own ("it earns itself"), printed as "3 of 10 · it earns itself".
- Actions: none; the badge becomes earned on its own.
- Drawn: the closest milestone is a block above the earned set, labelled "Next one", giving its name, its progress and the line that it arrives on its own ("3 of 10 · it earns itself"); with nothing earned yet the same block reads "First check-in · 0 of 1 · it earns itself".

### SCR-16.B04 · The badge-earned toast
Trace: F-06
Status: active

- Function: say that a milestone was just earned at the moment the entries earn it, without taking over the screen the user is on.
- Data: the milestone's name and the condition it was earned by, with the day it was earned ("5 days read Light · earned today").
- Actions: open the badge's sheet ("See"); the toast leaves on its own and nothing is lost when it does.
- Drawn: the toast is an overlay on the screen where the entry was saved — its first line reads "New badge · Five light days", its second line "5 days read Light · earned today", and one action reads "See" (FBK-02).
- Behaviour: when one entry earns several badges, one toast is shown at a time, newest first; the others are still earned and nothing waits on the toast being read.

## Implementation options

### Pattern research


| Keep | Job pattern | Steal | Avoid | Fits the direction? |
|---|---|---|---|---|
| b8_21 Achievements | One flat set of badges, earned filled and locked outlined, each with its name and metric | Earned and locked read as one set, not two lists; each badge states its own number | A progress percentage as the only summary; hue-only difference | Yes — DD-06 and DD-07 |
| b8_23 My Badges | Each earned badge states where it sits in the user's own record, and the next thresholds are printed | The threshold printed as a number; a "next" section | Metallic dark styling; percentile against strangers | Partly: the structure fits, the styling does not |
| b8_25 Badge detail | An earned milestone named, its reason, its date, one share action | The plain reason and the date; a single action | Confetti as the reward | Partly: the receipt structure fits, the celebration does not (DD-07) |

### Block SCR-16.B01

| Criterion | Option A: one screen, the earned rows and the locked rows as two labelled groups | Option B: two separate screens, earned and locked |
|---|---|---|
| Steps to see what is next | 0 — the locked group sits under the earned one on the same screen | 1 navigation step |
| Fit with DD-01 | One accent on the earned mark; the locked marks stay quiet | Two sets would need two accents or two screens |
| Informed by | b8 G3 (21) | none — no reference separates the sets |
| Risk / build cost | One screen, two labelled groups | Two screens, two navigation destinations |
| Accessibility | Each badge announces its state and its number | The user must remember what they saw on another screen |

**Choice:** A — because DD-07 puts trust above growth: a locked badge shown on the same screen as an earned one is a fact, not a debt, and one screen makes the user's own record the subject (MKT-08).

## Delight moments

- When a badge is earned, the app shows the reason and the date of the milestone as a receipt — "First week · 7 days with a check-in · 12 March" — instead of confetti (DD-03, DD-07).

## Image need

- milestone-badge (milestone-badge) — one badge object for the earned milestone that is closest to being earned, so the reward is the user's own record rather than a trophy; the badge mark itself is drawn natively so it can carry the level colours.

## Edge cases

- First launch: no badge is earned yet; the set shows the first thresholds and the count is "0 earned" without shame.
- No data: with no entries, the set states that the first badge needs one check-in.
- A lot of data: the set lists all eight badges F-06 defines; the count line states how many are earned.
- Error / lost permission: if the badge rules cannot be evaluated, the screen states that and keeps the earned badges visible.
- A badge earned today: shown with today's date and no animation beyond a short crossfade.
- Largest text size: badge rows stack their reason and count line; the set stays scannable.

## Direction check

| DD | How this screen honours it |
|---|---|
| DD-01 | One accent on the earned mark; locked badges stay quiet so the earned ones are found first |
| DD-02 | One subject — the milestones; the closest one is a line, not a second screen |
| DD-03 | Every badge states a number; the count line is the primary reading |
| DD-06 | Each badge carries a name and a number; state is shown by form, not by hue alone |
| DD-07 | No points, no streak, no penalty; the reward is the record itself (MKT-08) |

- Anti-goals respected: one accent family; one filled block at most; no gradients or glows; no more than four containers in any group and no nesting; no chart without numbers.
- Signature motifs used: the number with a smaller unit; the ink pill appears only if a share action is offered.
- Vocabulary: PRD §8 words only — the badge set uses the PRD's own milestone names and the "done or not done" logic of the habit scale; no new scale is introduced.
- Verdict: on direction.

## Self-check

- ✅ Goal is one sentence with a measurable metric; First Glance and value contract stated as intent
- ✅ Image need stated (milestone-badge, with its one-line meaning)
- ✅ Direction check cites DD-01, DD-02, DD-03, DD-06, DD-07, every anti-goal and the motifs; verdict on direction
- ✅ `Surface:` iphone; Kind main; matches `_inventory.md`
- ✅ Every block traces to F-06
- ✅ Blocks ordered by value: the earned, locked, next, then the toast that announces one
- ✅ Two options compared with a choice and a DD-based reason
- ✅ Delight moment traced to DD-03 and DD-07
- ✅ Edge cases cover first time, empty, error, large data
- ✅ No words for position, size, colour or layout components
- ✅ No feature beyond the PRD

## Design decisions from Figma (CR-08, 2026-10-23)

- Entry point: the avatar on `SCR-09` Today (#5). Tapping an earned badge opens a **sheet** (CMP-R21): the medallion, name, the long reason, "Earned <date>", **Done** and **Share as image** (FBK-16) (#6).

## States drawn or dropped (CR-09, 2026-10-23)

- Error: earned rows stay; an inline banner "Progress couldn't be checked" with Retry; locked rows show "—" (55:15406).
- Largest text: CMP-R18 BadgeRow Size=Largest text stacks name, reason and date/count (55:17321).

## Copy as built (CR-10, 2026-10-23)

Quoted verbatim from the Badges frames as drawn on the 📱 Screens page.

- Title "Badges" · count "5 earned" / "0 earned" · sub-line "Your record, counted. Nothing here can be lost." / "Your record, counted. The first one needs a single check-in."
- Next block: "Next one" · "Ten resets" · "3 of 10 · it earns itself" · first-week variant "First check-in" · "0 of 1 · it earns itself"
- Groups: "Earned · 5" · "Still ahead"
- Earned rows: "Five light days" "5 days read Light" "Today" · "25 check-ins" "25 entries saved" "30 Sep" · "First reset" "Finished one reset" "12 Sep" · "First week" "7 days with a check-in" "9 Sep" · "First check-in" "Your first entry" "3 Sep"
- Reasons not drawn (CR-23): "Ten resets" "Finished ten resets" · "A full month" "A check-in on every day of a month" · "100 check-ins" "100 entries saved"
- Locked rows: "Ten resets" "3 of 10" / "0 of 10" · "A full month" "19 of 31 days" / "0 of 31 days" · "100 check-ins" "48 of 100" / "0 of 100"
- Progress unavailable: "Progress couldn’t be checked" · "Earned badges are safe." · action "Retry"
- Badge toast (FBK-02): "New badge · Five light days" · "5 days read Light · earned today" · action "See"
- Earned badge sheet (FBK-16): "Five light days" · "Five days read Light. Badges never expire — this one stays with your record." · "Earned Thu 22 Oct" · "Done" · "Share as image"

## States drawn (columns, left→right)

CR-13 (2026-10-23): every state below is a column on the 📱 Screens page, in the order the file draws them left to right; the frame name in the table is the reference. Every Badges frame is drawn at full scroll height, because the set is longer than one screen. The Retro Dark full scroll is the default, and the Retro Light frame changes appearance only.

| # | Frame | State | What differs from the default |
|---|---|---|---|
| 1 | Badges · full scroll (Retro Dark) | Default | "5 earned", the next block, the five earned rows with dates, three locked rows with progress |
| 2 | Badges · None yet (first week) (Retro Dark) | Nothing earned | Count reads "0 earned", the sub-line says the first one needs one check-in, the next block is "First check-in · 0 of 1"; earned rows keep their reasons but the locked rows reset to 0 |
| 3 | Badges · Error (progress can’t be checked) (Retro Dark) | Progress unavailable | A banner under the title states "Progress couldn’t be checked" with "Retry"; the earned rows stay, the locked rows show "—" instead of their numbers |
| 4 | Badges · Largest text (AX adapted) · full scroll (Retro Dark) | Largest text size | The frame is taller; each row stacks its name, reason and date or count |
| 5 | Badges · full scroll (Retro Light) | Light appearance | Same content as column 1 in the light appearance |

The badge-earned toast lives on another screen and is not a column here: `FBK-02` draws "New badge · Five light days" · "5 days read Light · earned today" · "See" over Today (`SCR-16.B04`).

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | SCR-16, SCR-16.B01…B03 |
| 0.2 | 2026-10-23 | CR-07 · K: the badge set as built in Figma (eight badges incl. Five light days, 25 and 100 check-ins); Earned and Still ahead listed as two groups on one screen | SCR-16.B01, B02 |
| 0.3 | 2026-10-23 | CR-08: design decisions taken from Figma | SCR-16 |
| 0.4 | 2026-10-23 | CR-09: states drawn / dropped | SCR-16 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | SCR-16, SCR-16.B01…B03 |
| 0.6 | 2026-10-23 | CR-13 review pass 2: the badge-earned toast added as SCR-16.B04 with its two lines and "See", the sheet's long reason, "Earned Thu 22 Oct" and both actions in the copy block, no entries list behind a badge, the locked threshold reads "3 of 10", the error state has only the dash | SCR-16, SCR-16.B04, SCR-16.B01, SCR-16.B02, SCR-16.B03 |
| 0.7 | 2026-10-24 | CR-23: reasons for Ten resets, A full month and 100 check-ins; NEXT ONE hidden when progress is unavailable; all eight under STILL AHEAD when nothing is earned; progress bars | SCR-16.B01, SCR-16.B02, SCR-16.B03 |
| 0.8 | 2026-10-27 | CR-61: section labels, eyebrows and widget/watch labels quoted in sentence case | — |
