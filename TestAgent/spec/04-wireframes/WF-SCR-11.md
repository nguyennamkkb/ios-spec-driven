---
spec: 04-wireframes/WF-SCR-11
version: 0.1
status: review
built_from:
  - 02-design-direction@0.1
  - 03-screens/SCR-11-settings@0.1
updated: 2026-10-18
---

# WF-SCR-11 · Wireframe Settings
Trace: SCR-11, DD-05
Status: active

## References

- Screen: SCR-11 — set the reminder hour, manage tags, control privacy, data and HealthKit
- Surface: iphone
- Governing principles: DD-01 (groups are separated by spacing and a section title, never by a container), DD-08 (a hairline only at an input boundary), DD-05 (every control states its consequence in words and every system path is named in words), DD-06 (each group answers one thing), DD-07 (switching anything off never removes an entry)
- Option chosen in step 3: one reminder decision, with the hour and the consequence in place (B01 option A), because the reminder's real risk is a user who thinks the app will nag them

## Layout regions

### R1 · The reminder, with its consequence and its hour

- Blocks: SCR-11.B01
- Priority: primary — the reminder is the one habit the product depends on (F-05, KPI-02) and the reason most people open this screen
- Surface: L0 none — the group is a section title, the consequence line and the controls, separated by `TOK-14`; the hour is the only element that takes the input hairline `TOK-17`, because it is an input boundary (DD-08)
- Relation: the first region and visible without scrolling at the default size; the consequence line is read before the control it explains, and both stay together at every text size
- Principle: DD-05

### R2 · Tags the sentence reads

- Blocks: SCR-11.B02
- Priority: secondary — the second errand on this screen and the second most visited group
- Surface: L0 none — rows of words with their counts, separated by `TOK-14`; the tag-name input takes `TOK-17` as an input boundary, and no row is a bordered card
- Relation: directly after R1; the count of free tags stands beside the group title so the limit is known before the add action is reached; a long list is searchable rather than pushed into a second screen
- Principle: DD-06

### R3 · HealthKit: what is written and what is read

- Blocks: SCR-11.B03
- Priority: secondary — one permission whose consequence must be readable on the same view as its switch (PER-02)
- Surface: L0 none — a consequence line, the two directions of the exchange in words, and one switch; a declined access is stated in words rather than shown as an error surface
- Relation: follows R2; the system asks for access only after the user has read what will be written, so the words come first in the reading order
- Principle: DD-03 (the permission is explained where its effect is read)

### R4 · Privacy: analytics and where the data lives

- Blocks: SCR-11.B04
- Priority: tertiary — words that can be trusted without opening anything, read when wanted
- Surface: L0 none — the analytics switch with both of its states written out, the store line, and the security line that states what this version does not yet do
- Relation: its own purpose group after Health; the security statement stays inside this group rather than becoming a group of its own, and nothing here pretends to exist (F-11 is v1.2)
- Principle: DD-06

### R5 · Your data: delete everything

- Blocks: SCR-11.B05
- Priority: secondary — the path out must be findable without hunting, and it must never compete with the reminder for attention
- Surface: L0 none for the group's own content; the two-step confirmation presents the screen's one floating layer `TOK-20` (one sheet at a time, `TOK-22`), because a destructive confirmation must be read before anything happens
- Relation: after privacy, before the plan group; the counts and what the deletion reaches are read before the confirmation is opened
- Principle: DD-05

### R6 · Plan and restore

- Blocks: SCR-11.B06
- Priority: secondary — restore gets a second home outside the offer screen, so a reinstalled app can be recovered without hunting
- Surface: L0 none — the plan state, the restore control, the manage path in words and the line that restoring changes no entry; no accent, because no commit happens here
- Relation: follows the data group; when the plan is free, the way to `SCR-10` is stated in words beside the restore rather than replacing it
- Principle: DD-07

### R7 · How checking in works

- Blocks: SCR-11.B07
- Priority: tertiary — an explanation reopened only when it is wanted
- Surface: L3 elevated — the group is one labelled row that presents the explanation over the group it was opened from, as the screen's presented explanation (`TOK-20`), and nothing else on the screen floats
- Relation: presented from its own row and closed back to the same place in the list, so a returning user never repeats onboarding
- Principle: DD-06

### R8 · Ways in: adding the widget

- Blocks: SCR-11.B08
- Priority: tertiary — a static explainer for a surface that is not owned yet, read once before deciding
- Surface: L1 tonal for the preview only (`TOK-19`) — a preview of the widget is an object that must read as that object, exactly as the reminder's preview does; the two numbered steps stay at L0
- Relation: the last region; when the widget is not owned, the group offers `SCR-10` in words instead of showing a locked control
- Principle: DD-05

## Content slots

- **reminder-hour** · control · source: user input, defaulting to the hour already chosen · a time ("21:30") with its day ("every day") · type `TOK-12` · color `TOK-03` · input boundary `TOK-17` · overflow: never truncates
- **reminder-text** · text · source: the reminder's own words · "how did today feel?" with the rough-day action named · type `TOK-12` · color `TOK-03` · overflow: the question never truncates; the rough-day action drops to a second line
- **permission-state** · text · source: the system's permission state · "on", "off in iOS", "not asked yet" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **reminder-consequence** · text · source: what the reminder costs and gives · "without it the app still records — you just have to open it" — at most 80 characters · type `TOK-13` · color `TOK-04` · overflow: two lines maximum, never dropped
- **system-path** · text · source: the system's convention, named as a convention · "Settings → MoodTracker → Notifications" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **tag-row** · control · source: the user's tags · tag name up to 22 characters ("work after 20:00"), its use ("34 entries"), and its actions (rename, retire, bring back), at a full-size target · type `TOK-12` for the name, `TOK-13` for the count · color `TOK-03` / `TOK-04` · overflow: the count drops to a second line before the tag name truncates
- **tag-count** · text · source: the tag list and the tier · "9 of 10 free tags" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **add-tag** · control · source: fixed copy and the tier · "Add a tag"; at the free limit it names the limit in words and points to `SCR-10` · type `TOK-12` · color `TOK-03` with a full-size target · overflow: the limit line never drops
- **tag-search** · control · source: the tag list · a name search, shown when the list is long · type `TOK-12` · input boundary `TOK-17` · overflow: never applicable to a short list
- **retire-consequence** · text · source: what retiring keeps · "past entries keep the tag; only future check-ins lose it" · type `TOK-13` · color `TOK-04` · overflow: two lines, never dropped
- **health-switch** · control · source: the Health permission · "write my check-ins to Health" with its state · type `TOK-12` · color `TOK-03` with a full-size target · overflow: not applicable
- **health-writes** · text · source: what is written · "mood as valence, the tags, and the time of the check-in" · type `TOK-13` · color `TOK-04` · overflow: two lines
- **health-reads** · text · source: what is read · "last night's sleep and the day's activity, as context" · type `TOK-13` · color `TOK-04` · overflow: two lines
- **health-keeps-line** · text · source: fixed copy under NFR-03 · "Health keeps its own copy — turning this off stops future writes and never removes what is already there" · type `TOK-13` · color `TOK-04` · overflow: three lines maximum, never dropped
- **analytics-switch** · control · source: the analytics choice · "share first-party usage events" · type `TOK-12` · color `TOK-03` with a full-size target · overflow: not applicable
- **analytics-state-line** · text · source: the current state written out · "on — first-party events only, no cross-app tracking, no identifiers" / "off" · type `TOK-13` · color `TOK-04` · overflow: wraps to two lines when on, one line when off
- **store-line** · text · source: fixed copy · "entries are written with complete data protection and live in your iCloud private database" · type `TOK-13` · color `TOK-04` · overflow: two lines
- **security-line** · text · source: what this version does not yet do (F-11 is v1.2) · "an app lock arrives in a later version; until then the store's own protection covers it" · type `TOK-13` · color `TOK-04` · overflow: two lines
- **data-counts** · text · source: the local record · "1,140 entries with 312 notes · 9 tags" · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **delete-everything** · control · source: fixed copy · "Delete everything" · type `TOK-12` · color `TOK-03` at rest, because the words carry the meaning and no second accent may appear on the page · overflow: not applicable
- **delete-confirmation** · sheet content · source: the record and the iCloud private database · "this removes 1,140 entries and 312 notes from this phone and from your iCloud private database and cannot be undone", with the subscription named as separate · type `TOK-12` · color `TOK-03` on `TOK-20`, with the destructive action inside the sheet carrying `TOK-07` because it is a state rather than a commit · overflow: the counts and the "cannot be undone" line are never dropped
- **export-before-deleting** · control · source: fixed copy and the tier · "Export first — the summary or the plain CSV" · type `TOK-12` · color `TOK-03` with a full-size target · overflow: the premium statement drops to a second line
- **plan-state** · text · source: the store entitlement · "premium until 18 Oct 2027", "free", "trial until 25 Oct" · type `TOK-12` · color `TOK-03` · overflow: never truncates
- **restore** · control · source: fixed copy · "Restore a purchase" · type `TOK-12` · color `TOK-03` with a full-size target · overflow: not applicable
- **restore-state** · text · source: the Apple Account check · "checking your Apple Account", "restored", "nothing found for this Apple Account" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **restore-entries-line** · text · source: fixed copy · "restoring never changes an entry" · type `TOK-13` · color `TOK-04` · overflow: never truncates
- **prices-link** · control · source: fixed copy · "see the prices" → `SCR-10` · type `TOK-12` · color `TOK-04` with a full-size target · overflow: not applicable
- **explanation-row** · control · source: fixed copy · "How checking in works" · type `TOK-12` · color `TOK-03` with a full-size target · overflow: never truncates
- **explanation-content** · text · source: the same words as `SCR-01` and `SCR-02` · the one question, the rough-day action, what the app does with the answers, and the reminder's explanation · type `TOK-12` with the question in `TOK-10` · color `TOK-03` · overflow: scrolls inside the presented explanation; the question is never truncated
- **close-explanation** · control · source: the presented explanation · "Done" · type `TOK-12` · color `TOK-04` with a full-size target · overflow: not applicable
- **widget-steps** · text · source: fixed copy · step one "touch and hold the Home Screen until it jiggles", step two "choose the MoodTracker widget and place it" · type `TOK-12` · color `TOK-03` · overflow: each step keeps its own line and neither is dropped
- **widget-preview** · preview · source: what the widget will show · today's mark and a way to add today's entry, drawn as a labelled preview (`TOK-19`) · type `TOK-13` · color `TOK-03` / `TOK-04` · overflow: the preview keeps its shape while the copy around it grows
- **widget-note** · text · source: the tier · "the widget is premium; the Lock Screen and the evening Live Activity use the same data" · type `TOK-13` · color `TOK-04` · overflow: two lines

## Interactions

| Control | Gesture | Result | Feedback | Intent |
|---|---|---|---|---|
| reminder-hour | tap or drag | sets the reminder hour and the reminder's words restate it in place | `TOK-28` haptic.select, `TOK-25` motion.feedback | the consequence follows the choice in the same reading (DD-05) |
| reminder switch (the permission is turned on) | tap | the system asks for notification permission (the system draws that dialog; this wireframe does not) | `TOK-29` haptic.success on grant; the switch carries `TOK-05` only while it is the control being committed and returns to its resting treatment once saved | the permission arrives with its benefit already shown (F-05) |
| system-path | tap | opens the system Settings app at the app's page, named as the system convention it is | none | a declined permission is a route, not a dead end (DD-07) |
| tag-row | tap | opens the tag's actions: rename, retire, bring back, each stating what it keeps | `TOK-28` | tidying up never looks like deleting the record (DD-07) |
| add-tag | tap | adds a tag; at the free limit it names the limit in words and points to `SCR-10` | `TOK-25` | the boundary is stated, never shown as a lock (DD-05) |
| tag-search | tap | searches the list by name when it is long | none | a long list never slows the reading of the sentence (DD-06) |
| health-switch | tap | writes or stops writing to Health; the system asks for access only after the words above it are read | `TOK-28`; the switch carries `TOK-05` only while it is the control being committed | one permission, one consequence (DD-03) |
| analytics-switch | tap | turns first-party usage events off or on; the state line rewrites itself in words | `TOK-28`; the switch carries `TOK-05` only while it is the control being committed | the state is a word, not just the switch's position (DD-05) |
| delete-everything | tap | presents the confirmation as the screen's one floating layer, naming the entries, the notes, the iCloud private database and that it cannot be undone | none | a destructive act is read before it is taken (DD-08) |
| export-before-deleting | tap | opens `SCR-09` before anything is deleted | `TOK-26` motion.transition | the path out offers the record first (DD-07) |
| restore | tap | checks the Apple Account and states the result in words; nothing changes until the store answers | `TOK-26` | restore has a second home outside the offer screen (MKT-08) |
| prices-link | tap | opens `SCR-10` with the standing and both prices in words | `TOK-26` | the price is read where the plan is read (DD-05) |
| explanation-row | tap | presents "How checking in works" over this group; closing returns focus to the row | `TOK-26` | a returning user finds the explanation without repeating onboarding (F-01) |
| widget steps | tap | no step is itself a control; the group's offers `SCR-10` when the widget is not owned | none | the surface can be judged before it is bought (DD-05) |

## States

### WF-SCR-11.S-default · Every group on the screen

- R1 reads the hour, the reminder's words, the permission state and the consequence, with the hour as the only input boundary
- R2 lists the tags with their counts, the free-tag count, the add action and the retire consequence; a long list shows the search
- R3 states what is written and what is read before its switch; R4 writes out both analytics states and the store line; R5 states the counts and the two-step deletion; R6 shows the plan, the restore and the manage path; R7 is one labelled row that presents the explanation; R8 shows the two steps and the widget preview

### WF-SCR-11.S-error · A permission was declined, or a change did not save

- Regions that change: R1, R3, or the group whose change failed
- Replacement content: a declined notification or Health permission states its result in words ("off in iOS"), keeps the reminder's or the switch's own words visible so the user can judge what was declined, names the system path, and confirms that the app still records as before; a rename or a deletion that failed states in words what remains on the phone and what is still in the iCloud private database, keeps the previous name in place, and offers a retry
- What the user does next: follow the named system path, or retry; no group locks and no entry is lost by a declined permission (DD-07)

### WF-SCR-11.S-success · A change is saved

- Regions that change: the group whose control changed
- Replacement content: one line beside the control states the new value in words ("saved · 21:30", "renamed · sleep under 7h", "usage events off"), with no banner, no toast and no second confirmation; a tag that was retired states what its entries keep
- What the user does next: continue in the same group or leave; nothing else on the screen moves and no other group is disturbed (DD-06)

## Adaptivity

- Largest Dynamic Type: every group stacks its section title, its consequence line, its control and its state line in that order, so the consequence is always read before the control; the hour reads on its own line without truncating; each tag row stacks its count under its name; the widget preview keeps its shape while the copy grows; the groups scroll while the reminder group stays the first thing reached
- Smallest supported screen: the store line, the security line and the widget note drop first, then each tag's count; the reminder with its consequence, the tag list, the Health lines, the delete path and the plan stay
- Dark mode: every slot follows its `TOK` pair; the input hairlines keep their contrast against the page; R8's preview uses the inverted `TOK-19` value; the destructive label keeps its contrast without becoming a second accent
- VoiceOver: each group reads its title, then its consequence, then its control and its state, so no control is reached before its consequence; the hour reads as an adjustable value with its time and its day; each tag row reads its name, its use count and its actions; the permission and plan states are read as words rather than as a switch position; the confirmation sheet reads its counts and its "cannot be undone" line before its two actions; closing the presented explanation returns focus to `explanation-row`
- Reduce Motion: the presented explanation and the confirmation fade in place instead of a directional transition; the hour change keeps an opacity acknowledgement instead of `TOK-25`; nothing else on the screen moves

## Direction check

| DD | How this wireframe honours it |
|---|---|
| DD-01 | The eight groups are separated by `TOK-14` and a section title; no bordered container exists on the screen, and the security statement stays inside the privacy group by spacing rather than by a card |
| DD-08 | The only borders are the hour input and the tag-name input, both input boundaries; tone groups R8's preview because it must read as the widget object; the screen's only floating layer is the deletion confirmation, and the presented explanation is a second presentation, never open at the same time |
| DD-05 | Every control states its consequence in words and every system path is named in words; no entry is icon-only; the analytics state and the permission state are written out rather than left to the switch |
| DD-06 | Each group answers one thing — the reminder, the tags, Health, privacy, the data, the plan, the explanation, the ways in — and no group asks a question about the user's mood |
| DD-07 | Retiring a tag and deleting data state what is kept; the reminder states that a skipped night costs nothing; nothing counts missed days, and a declined permission leaves the app recording as before |
| DD-02 | The accent belongs to the control being committed: a switch or the hour carries `TOK-05` only while that change is made and returns to its resting treatment once saved, so no view holds two accents and no group title or tag line is accented |

- Anti-goals respected: no chart without a sentence — the screen carries no chart, and no number appears outside a labelled line · at most 1 question per screen — the screen asks nothing about the user's mood, and each group holds one decision · at most 2 type families — system type throughout, and `TOK-10` appears only inside the presented explanation's own question · at most 1 accent colour per view — `TOK-05` appears only on the one switch or control being committed at that moment and returns to its resting treatment once saved, so no view holds two accents (DD-02); the destructive action takes the error token `TOK-07` inside the confirmation sheet, where it is a state rather than a commit · no numeral without a label — "21:30" with its day, "9 of 10 free tags", "34 entries", "1,140 entries with 312 notes" · no gradient anywhere — flat groups on the page ground, and the widget preview carries no gradient of its own · mood never carried by colour alone — no mood is shown on the screen, and permission, plan and analytics states are words
- Signature motifs used: the hairline only at input boundaries, the hour and the tag name · the today tint is not used — no day is on this screen · the serif is not used, because a settings group title would spend the sentence role on something that is not the product (the only `TOK-10` on the screen belongs to the explanation's own question, which is the same question as `WF-SCR-01`)
- Anti-slop scan (style vocabulary section 5): no bordered card stack, no badge, no decorative icon, no equal-weight groups, no one-off radius or illustration — nothing found
- Review: `mobile-ui-master` mode=review target=lowfi — 1 HIGH fixed: the file declared that `TOK-05` is used nowhere, while the screen's own file allows a switch to carry the accent while it is the control being committed; the accent now appears only transiently on the control being committed, so the direction and the anti-goal both hold. 1 MEDIUM fixed: the destructive label took `TOK-07` at rest, which is not that token's role, so the resting label stays `TOK-03` and the error token is confined to the destructive action inside the confirmation sheet. Also fixed: tag rows keep full-size targets
- Verdict: on direction

## Self-check

- ✅ Traces to SCR-11 and to DD-01, DD-08, DD-05, DD-06, DD-07
- ✅ Meets section 6 of onboarding-wireframes.md: not applicable — this is a main iPhone screen, and R0 belongs to `WF-SCR-01` alone
- ✅ Every SCR-11.Bxx block sits in exactly one region (B01 in R1, B02 in R2, B03 in R3, B04 in R4, B05 in R5, B06 in R6, B07 in R7, B08 in R8); no element outside a block
- ✅ Every region has a priority, a surface level with a reason and a governing DD
- ✅ Direction check cites the governing DDs, every anti-goal, the motifs, the anti-slop scan and the lowfi review; verdict on direction
- ✅ Colour, type, spacing, motion and haptics referenced only by TOK ID
- ✅ Has the default state and the states its edge cases require (a declined permission and a change that did not save, a change saved)
- ✅ Adaptivity complete for iPhone (Dynamic Type, smallest screen, dark mode, VoiceOver, Reduce Motion)
- ✅ Slots are sized to real data (a 22-character tag name, "9 of 10 free tags", "1,140 entries with 312 notes", a plan state with its end date)
- ✅ No ASCII, no coordinates, no pixel or point sizes, no colour codes, no "like app X"

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
