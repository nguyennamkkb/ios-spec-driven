---
spec: 04-wireframes/WF-SCR-18-settings
version: 0.7
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
  - 03-screens/_inventory@0.5
  - 03-screens/SCR-18-settings@0.5
updated: 2026-10-23
---

# WF-SCR-18 · Wireframe Settings
Trace: SCR-18, DD-02, DD-03, DD-05, DD-07
Status: active

> **CR-08 (2026-10-23):** where this wireframe differs from the Figma build, the "Design decisions from Figma" section of `03-screens/SCR-18` wins (Figma is the source of truth).

## References

- Screen: SCR-18 — let the user manage the reminder, the weekly goal, the habits, the data and the plan, and understand what stays on the device
- Surface: iphone
- Governing principles: DD-02 (one job per group, each row asks one thing) · DD-03 (every row prints its current value as a number or a word) · DD-05 (groups are named by job, no row is a card) · DD-07 (the data group is plain about what leaves the device and what cannot be undone)
- Option chosen in step 3: A — five fixed targets in one row group with the current count; a free numeric field with a slider was refused because the PRD already fixes the values and a field would add a validation state

## Layout regions

### R0 · The privacy card
- Blocks: SCR-18.B05 (the card and its privacy lines; the plan and help rows of the same block sit in R5)
- Priority: primary — it is the first thing on the screen and the sentence that makes every setting below it trustworthy; it is a statement, not a control
- Surface: L2 primary — one white card on TOK-42 above the groups, holding a title and one sentence, with no row and no value inside it
- Relation: R0 opens the screen above R1 and is separated from the groups below it, because it states something rather than setting something; the card is not part of the group it is read with, and the plan and the help close the screen in R5
- Principle: DD-07

### R1 · The reminder
- Blocks: SCR-18.B01
- Priority: primary — it is the first group on the screen and the one most people open Settings for; it prints the time it will next fire
- Surface: L2 primary — one white card on TOK-42 holds the one group, the daily reminder, as plain rows with hairline separators (TOK-11)
- Relation: R1 is read before every other group; its next-occurrence line answers "when will it remind me" without opening anything
- Principle: DD-03

### R2 · The weekly goal
- Blocks: SCR-18.B02
- Priority: secondary — the goal is one row with a value and a count, and it is chosen rarely
- Surface: L2 primary — one white card holds the one group, the weekly target and this week's count; the five targets are not five cards (DD-05)
- Relation: R2 sits under R1 and prints both the chosen target and this week's count, so the row answers what is aimed at and where it stands in one read
- Principle: DD-02

### R3 · The care habits
- Blocks: SCR-18.B03
- Priority: secondary — up to five habits, each a name, a tick and a count
- Surface: L2 primary — one white card holds the one group, the habits, one row per habit plus the row that adds another
- Relation: R3 sits under R2; every habit row states its name, whether it is shown on Today and how many days were done this week, with no streak and no failure
- Principle: DD-07

### R4 · The record, the export and the one destructive action
- Blocks: SCR-18.B04
- Priority: primary — the data group is the one people come for when they want their record out, so the export and the destructive action live together; the destructive action that belongs to the same block is the quietest thing on the screen
- Surface: L2 primary — one white card holds the one group, the export action (temporarily hidden, CR-64) and the destructive row last inside the same card in the error colour TOK-12
- Relation: R4 sits under R3; the export action is inside the group (temporarily hidden, CR-64), because taking the record out is the same job as seeing it, and the destructive action follows it directly in the same group; R5 follows R4, so the quiet rows of the plan and the help close the screen
- Principle: DD-03

Inside this region, in reading order:
- the group card — the export action (temporarily hidden, CR-64), then the destructive action, with its caution under it

### R5 · The plan and the help
- Blocks: SCR-18.B05 (the plan and help rows)
- Priority: tertiary — two quiet rows: where the plan lives, and how to replay the explanation
- Surface: L2 primary — one white card holds the one group, the plan and the explanation
- Relation: R5 is the last group on the screen, under R4's card; the card that states what stays on the device is not here — it opens the screen above every group, as its own statement rather than a setting, so what the app does with the data is read before anything can be changed; the plan row opens the paywall without a lock
- Principle: DD-07

## Content slots

- **reminder-time** · text · source: the time the user chose · "21:00" · type TOK-30 · color TOK-04 · overflow: never truncates
- **reminder-next** · text · source: the next occurrence of the reminder · "Next: today at 21:00", one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **reminder-permission** · text · source: the notification permission state, as a title over one sentence · "Reminders are off" over "Notifications are turned off for DUOMOOD in iOS Settings.", the two lines of one banner · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **open-settings-label** · control label · source: the way to the system permission screen, beside the banner · "Open" · type TOK-30 · color TOK-04 · overflow: never truncates
- **goal-target** · text · source: the name of the row, which is what the goal is measured in · "Days a week" · type TOK-30 · color TOK-04 · overflow: never truncates
- **goal-progress** · text · source: the check-in days counted this week against the target · "This week 4 of 5", one line · type TOK-31 · color TOK-05 · overflow: never truncates
- **goal-choice-mark** · mark · source: which of the five targets is chosen · one accent check in TOK-07 on the chosen value alone, never by colour alone and never by a word (DD-06); the five targets and "None" are drawn inline in the row, not behind a tap
- **habit-name** · text · source: the habit's name, written by the user · "Walk after lunch", one line · type TOK-30 · color TOK-04 · overflow: wraps to two lines
- **habit-today** · text · source: whether the habit is shown on Today, and how many days it was done this week, on one line · "Shown on Today · done 3 days this week" / "Hidden from Today", one line · type TOK-31 · color TOK-05 · overflow: wraps to two lines
- **habit-week** · text · source: the count printed as the second half of that same line, after the "·" · "done 3 days this week", withdrawn when the habit is hidden from Today · type TOK-31 · color TOK-05 · overflow: never truncates
- **data-count** · removed (CR-64): the entry count is still named in the delete confirm, but no longer printed on the group
- **data-range** · removed (CR-64): the first and the last day are still named in the delete confirm, but no longer printed on the group
- **data-export-date** · removed (CR-64): the last completed export is stored but no longer printed
- **export-label** · control label · source: the verb of the export, with its sub-line under it · "Export all entries"; sub-line "CSV and PDF · part of Plus" (or "Writing 48 entries…" while it is written, with "Exporting…" as the value), and "Available after your first entry" when there is nothing to export yet · type TOK-30 · color TOK-04 · overflow: wraps to two lines (CR-64: the row is temporarily hidden)
- **delete-label** · control label · source: the verb of the one irreversible action · "Delete everything" · type TOK-30 · color TOK-12 · overflow: never truncates
- **privacy-line** · text · source: the fixed statement about where the record lives, in the card at the top of the screen · "Stays on this iPhone" as the title over "No account, no cloud. Every entry, note and photo is stored on your device." · type TOK-29 · color TOK-04 · overflow: wraps to two lines
- **plan-value** · text · source: the current plan, printed as the word alone, with its note as the row's second line only when Plus is active · value one of "Free" · "Plus"; no note on the free tier (CR-64); note "Monthly · renews 29 Nov" once Plus is active · type TOK-30 · color TOK-04 · overflow: never truncates
- **replay-label** · removed (CR-64): no row offers the replay

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| reminder-time | tap | pushes `SCR-06` with the four times (08:00 · 12:30 · 18:00 · 21:00, DM-08, FL-08.E07) and the chosen one marked; no system time picker opens (CR-15) | haptic.select TOK-51 | the reminder is set where the user already knows how to set a time (DD-02) |
| reminder-switch | tap | the reminder is turned off and the next-occurrence line is withdrawn | haptic.select TOK-51 | turning it off costs one tap and loses nothing (DD-07) |
| open-settings-label | tap | iOS Settings opens on this app's notification screen | none | a permission is granted where iOS grants it, not inside our app (DD-07) |
| goal-row | tap | one of the five targets or "None" is chosen from the choices drawn in the row, each labelled with its own number | haptic.select TOK-51 | the goal is one tap away and never a typed field with a spoken error (DD-03) |
| habit-row | tap | the habit's name and its "Shown on Today" state are edited; removing it raises the undo toast "Water removed from Today" over "Its past ticks stay in your days", with "Undo" | haptic.warning TOK-53 on removal, haptic.select TOK-51 on undo | a habit is a name and a tick, and it can be taken away without a ceremony, but never without a way back (DD-07) |
| add-habit-label | tap | a name is typed for the next habit and the habit is added | haptic.select TOK-51 | adding a habit is one step, and the list never exceeds five |
| export-label | tap | on Plus, the export is written and the system sheet opens with the file; on Free, SCR-19 opens (export is a Plus addition, CR-07 · B) | haptic.success TOK-52 when the file is ready | the export is a receipt of the user's own record, and the count of entries stays on screen while it is written (DD-03) |
| delete-label | tap | a confirmation passes over the screen — "Delete everything?" over "Every entry, note and photo will be erased from this iPhone. This can’t be undone.", with the count and the range it will take, then "Delete everything" and "Cancel" | haptic.warning TOK-53 | one action on the screen asks, and it asks because it is the one that destroys the record (DD-07) |
| plan-row | tap | the paywall opens | motion.transition TOK-49 | the plan lives in one place, and the user's own record never moves behind it (DD-07) |
| replay-label | tap | the explanation steps replay one by one, with no questions | motion.transition TOK-49 | replaying the explanation is not taking the questions again (DD-02) |

## States

### WF-SCR-18.S-default · Every group with its current value
- The privacy card opens the screen, then R1 through R5 each print the value of their job; the destructive action of R4 is the one action that cannot be undone, and it sits inside the data group
- Every row reads as name, then value; no row is empty because every setting has a stated default
- The data group holds the export (temporarily hidden, CR-64) and the destructive action, so taking the record out and destroying it stay in the same place

### WF-SCR-18.S-empty · Nothing recorded yet
- The data group shows only the disabled delete row (CR-64)
- The other groups keep their values; an empty record is not a reason to empty the settings

### WF-SCR-18.S-error · The export failed
- Nothing is removed from the record, because the failure never touches it
- Nothing else on the screen changes; a failed export never touches the record

### WF-SCR-18.S-permission · The reminder permission was refused
- A banner above the privacy card states "Reminders are off" over "Notifications are turned off for DUOMOOD in iOS Settings.", with "Open" to the system screen; the reminder row keeps its chosen time, so the state is visible without being wrong
- R1 to R5 are untouched; refusing a notification never costs the user their settings
- The refusal is stated in words, and the screen does not ask again

### WF-SCR-18.S-loading · The export is being written
- No spinner is drawn while the export row is hidden (CR-64); the write cannot be repeated while it runs
- Every other group keeps its value; the screen stays readable while the file is written
- The file is handed to the system sheet when it is ready

## Adaptivity

- Largest Dynamic Type: every row stacks its value line under its name, the five goal targets wrap into two lines, and the destructive action of R4 keeps its own row inside the data group rather than joining the export above it
- Smallest supported screen: the privacy card, R1 and R4 are kept first — what stays on the device, the reminder, and the record with the one irreversible action — and the habit rows shorten to their names
- Dark mode: the groups use the dark card ground TOK-02, the values keep TOK-04 and TOK-05 on TOK-01, and the destructive action keeps the dark error colour TOK-12
- VoiceOver: reading order R0 → R1 → R2 → R3 → R4 → R5, and the destructive action of R4 is read after the export inside the same group, because it destroys what that count names; each row announces its name and then its value, "Days a week, this week 4 of 5"; the chosen target announces itself as selected rather than adding a word to the row; the delete row is announced as the one action that cannot be undone
- Reduce Motion: the system sheet, the reminder push and the paywall cross-fade (TOK-49); the rows do not animate in

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | One accent on the chosen goal target, marked with a check only, without a word; the rows and groups stay ink, and the only colour besides ink is the error colour on the one destructive action |
| DD-02 | One job per group and one question per row; the plan and the explanation sit in their own group, one level down from the record |
| DD-03 | Every row prints its current value as a number or a word, and the data group prints the count and the range the user has built |
| DD-05 | Five groups, each named by a job and each one white card with plain rows inside, opened by the one statement card that is not a group; no row is wrapped in a card and no card holds a lone label |
| DD-07 | The record is plain about what leaves the device, the export sits in Settings and is visible to every user — a Free user sees it marked Plus and a tap opens SCR-19 (CR-07 · B), and the one action that destroys the record follows the export inside the same group, in the error colour, and asks once |

- Anti-goals respected: one accent family, the orange is the only hue besides the neutrals and the four mood colours, and no mood colour appears on a settings row; no filled block on the screen at all, apart from the destructive confirmation that is raised on top; no gradient and no glow; five stacked groups under the one statement card rather than a grid of tiles, and no nested card; two type families; no chart without numbers — this screen has no chart.
- Signature motifs used: the number with a smaller unit on every value row ("4 of 5", "48 entries"); the hairline separator in TOK-11 between the rows of a group.
- Vocabulary: PRD §8 words only — the weekly goal values 3 · 4 · 5 · 6 · 7, the habit done-or-not-done, and the scale words where a level is shown.
- Anti-slop scan (style vocabulary section 5): none found — no card soup, no icon on every row, no toggle standing in for a value, no gamified progress bar, and the destructive action is deliberately not a card.
- Review: `mobile-ui-master` mode=review target=lowfi — no BLOCKER or HIGH finding; the groups read as sections rather than as a grid of tiles, every value is visible without opening anything, and the one irreversible action is unmistakably separated.
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-18 and DD-02, DD-03, DD-05, DD-07
- ✅ Every SCR-18.Bxx block sits in one or two regions — B01 in R1, B02 in R2, B03 in R3, B04 in R4 (the record group and the one destructive action are one block), B05 split between R0 (the card) and R5 (the plan and help rows) in R0 and R5 (the block spans the card at the top and the plan rows at the foot); B05's privacy card is drawn where the screen opens it, as R0 above the groups; no element outside a block
- ✅ Every region has a visual priority, a surface level with a reason, and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Color, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states the edge cases require (empty, error, permission, loading)
- ✅ Adaptivity complete for the surface: Dynamic Type, small screen, dark mode, VoiceOver, Reduce Motion
- ✅ No image slot — a settings screen is words and values, and a picture would add nothing to the decision
- ✅ No ASCII, coordinates, pixel or point sizes, color codes, "like app X"

## States (columns, left→right)

> CR-13: the Figma build draws this screen as one column per state. Wireframe states keep the `WF-SCR-NN.S-…` vocabulary only where an id already exists; the Figma columns are listed here for reference.

| # | Figma column | State | What the wireframe changes |
|---|---|---|---|
| 1 | Settings · full scroll (Retro Dark) | WF-SCR-18.S-default | baseline: the privacy card, R1 reminder, R2 goal, R3 habits, R4 data with the delete row only (export hidden, CR-64), R5 plan and help |
| 2 | Settings · No entries yet (Retro Dark) | WF-SCR-18.S-empty | R4 shows only the disabled delete row |
| 3 | Settings · Exporting (Plus) · full scroll (Retro Dark) | WF-SCR-18.S-loading | R4 stays unchanged while the hidden export runs |
| 4 | Settings · Largest text (AX adapted) · full scroll (Retro Dark) | — (not drawn) | every group runs taller, actions sit under their labels |
| 5 | Settings · full scroll (Retro Light) | — (not drawn) | same regions and copy — theme only, no layout change |

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft | WF-SCR-18, SCR-18.B01…B05 |
| 0.2 | 2026-10-20 | SCR-18.B04 merged into one region (R4, the record, the export and the one destructive action); the destructive action keeps its place at the foot of the screen and every cross-reference is updated | WF-SCR-18, SCR-18.B04 |
| 0.3 | 2026-10-23 | CR-06: the plan value no longer lists Annual · CR-07 · B: export is Plus; a Free user sees the row marked Plus and the tap opens SCR-19 | WF-SCR-18 |
| 0.4 | 2026-10-23 | CR-08 pointer: Figma decisions in SCR-18 supersede conflicting slots | WF-SCR-18 |
| 0.5 | 2026-10-23 | CR-13: states drawn as columns + content synced to the Figma build | WF-SCR-18, WF-SCR-18.S-default, WF-SCR-18.S-empty, WF-SCR-18.S-loading |
| 0.5 | 2026-10-23 | CR-13 review pass 2: privacy card opens the screen as R0, delete row inside YOUR DATA after the export, "Next: today at 21:00", "Days a week" + "This week 4 of 5" with the targets inline, plan value "Free" / "Plus", FBK-10 banner and toast copy, "Available after your first entry" | WF-SCR-18, WF-SCR-18.S-default, WF-SCR-18.S-empty, WF-SCR-18.S-error, WF-SCR-18.S-permission, WF-SCR-18.S-loading |
| 0.6 | 2026-10-23 | CR-15: the reminder time is one of the four times on `SCR-06` (DM-08, FL-08.E07), not the system time picker | WF-SCR-18 |
