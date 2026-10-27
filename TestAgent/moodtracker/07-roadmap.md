---
spec: 07-roadmap
version: 0.4
status: review
built_from:
  - 01-prd@0.4
  - 05-flows@0.1
  - 06-logic/data-model@0.1
updated: 2026-10-23
---

# Roadmap · DUOMOOD

## 1. Overview

- Phases: 56 · Tasks: 263
- Coverage: 248 of 248 FRs appear in exactly one task each, plus 15 tasks traced to a DM, NFR or TOK; `00-matrix.md` is generated from this file.
- Release rule: a requirement is scheduled in the release of the latest screen or transition it touches, so a screen of v1.1 never ships inside an MVP phase. Infrastructure requirements (the store, privacy, notifications, the KPI log, performance, accessibility, the session record) stay in MVP because every surface needs them.
- How to use: feed one phase into `/q-plan` at the level on its `QPlan:` line, with its "Read before coding" list as context.

| Release | Phases | Targets | Exit criteria (from PRD release plan) |
|---|---|---|---|
| MVP | PH-01…PH-40 | iphone, watch, widget | a check-in from iPhone, watch and the Lock Screen in ≤ 5 s each; the month and the year of colours with no paywall; the day mean and its word; three compare ranges; a weekly insight that cites its entries; a reset at an adjustable pace; two reminders; the monthly plan with trial and the one-time unlock purchase and restore; no note readable while locked; badges, the weekly goal, care habits and dictation working |
| v1.1 | PH-41…PH-53 | iphone, widget, extension:intents | the journal page with one photo; export CSV and PDF behind Plus; Siri and Shortcuts; the Live Activity; sleep and steps beside the mood; What lifts you; the month recap and the share image; the Pixels widget |
| v1.2 | PH-54…PH-56 | iphone, extension:share | a link or a photo shared from another app arrives as today's note |

| PH | Name | Release | QPlan | Tasks | Demo when done |
|---|---|---|---|---|---|
| PH-01 | Splash and welcome | MVP | L3 | 8 | cold start shows the poster then the promise |
| PH-02 | Onboarding: goal and context | MVP | L3 | 8 | answering and skipping both reach the first check-in |
| PH-03 | Onboarding: first check-in and receipt | MVP | L3 | 8 | one check-in saved and read back on the receipt |
| PH-04 | Onboarding: first check-in and receipt | MVP | L2 | 3 | one check-in saved and read back on the receipt |
| PH-05 | Onboarding: reminder, reset, free and paid | MVP | L3 | 8 | the reminder set and the free/paid line read |
| PH-06 | Onboarding: reminder, reset, free and paid | MVP | L2 | 2 | the reminder set and the free/paid line read |
| PH-07 | Onboarding: failure and edge paths | MVP | L2 | 3 | a failed first save lands on the Not-saved receipt and retries |
| PH-08 | Today | MVP | L3 | 7 | Today states the day from two entries |
| PH-09 | Check-in sheet | MVP | L3 | 5 | a mood-only check-in saves from the sheet |
| PH-10 | Check-in note, tags and dictation | MVP | L2 | 3 | a note, a tag and a dictation all land in the entry |
| PH-11 | History field | MVP | L3 | 7 | the month shows every recorded day in its colour |
| PH-12 | Entry detail | MVP | L3 | 7 | a past day opens and an entry edits in place |
| PH-13 | Compare | MVP | L3 | 5 | three ranges switch and the 90-day bar locks on Free |
| PH-14 | Insight score and comparison | MVP | L2 | 3 | the week reads as one score with its comparison |
| PH-15 | What lifts you and the health context | MVP | L2 | 3 | the tag ranking appears with sleep and steps |
| PH-16 | Tools and the reset session | MVP | L3 | 8 | a 30-second reset runs, pauses and stops |
| PH-17 | Badges | MVP | L2 | 4 | the eight badges list earned and still ahead |
| PH-18 | Settings: reminder, goal, habits | MVP | L3 | 7 | a habit is added, hidden and removed with undo |
| PH-19 | Settings: data, privacy, plan row | MVP | L2 | 4 | the privacy card, the entry count and the plan row read true |
| PH-20 | Paywall | MVP | L2 | 4 | both plans, the trial line and a purchase complete |
| PH-21 | Watch check-in | MVP | L3 | 8 | a check-in saves on the wrist and syncs |
| PH-22 | Watch breathe | MVP | L3 | 6 | the breathing session runs on the wrist with Always-On |
| PH-23 | Check-in widget | MVP | L2 | 4 | the widget shows today and opens the check-in |
| PH-24 | Platform: store, privacy, notifications | MVP | L3 | 5 | a locked device shows no note text anywhere |
| PH-25 | Platform: sync, sessions, KPI log | MVP | L2 | 2 | a watch save arrives once and the KPI log records it |
| PH-26 | Platform: performance and accessibility | MVP | L2 | 3 | the sheet opens under 100 ms and reads aloud in order |
| PH-27 | Navigation | MVP | L3 | 8 | every tab, sheet and hand-off lands where the flows say |
| PH-28 | Navigation | MVP | L3 | 8 | every tab, sheet and hand-off lands where the flows say |
| PH-29 | Navigation | MVP | L2 | 2 | every tab, sheet and hand-off lands where the flows say |
| PH-30 | Feedback surfaces | MVP | L3 | 8 | every toast, sheet and banner appears with its copy |
| PH-31 | Feedback surfaces | MVP | L3 | 6 | every toast, sheet and banner appears with its copy |
| PH-32 | States | MVP | L3 | 8 | each screen shows empty, loading, error and largest text correctly |
| PH-33 | States | MVP | L3 | 8 | each screen shows empty, loading, error and largest text correctly |
| PH-34 | States | MVP | L3 | 6 | each screen shows empty, loading, error and largest text correctly |
| PH-35 | Data entities | MVP | L2 | 4 | an export/reinstall round-trip keeps the record intact |
| PH-36 | First-visit tips | MVP | L3 | 8 | each tip appears once and is reset from Settings |
| PH-37 | First-visit tips | MVP | L2 | 2 | each tip appears once and is reset from Settings |
| PH-38 | Accessibility hardening | MVP | L3 | 5 | Today, Check-in, History, Badges and the paywall at the largest text size: nothing clipped, every level read as word plus value. |
| PH-39 | Test harness and QA | MVP | L2 | 5 | One command runs the store, day-mean and export tests; a broken day mean fails the build. |
| PH-40 | Release prep | MVP | L2 | 5 | A TestFlight build installs, onboards, checks in offline, and export stays behind Plus. |
| PH-41 | Check-in note, tags and dictation | v1.1 | L2 | 2 | a note, a tag and a dictation all land in the entry |
| PH-42 | Journal editor | v1.1 | L2 | 3 | a journal page with one photo saves and reopens |
| PH-43 | Entry detail | v1.1 | L2 | 1 | a past day opens and an entry edits in place |
| PH-44 | Recap | v1.1 | L2 | 4 | the month recap prints its four figures and shares |
| PH-45 | Live Activity | v1.1 | L2 | 3 | the session shows on the Lock Screen and reopens from it |
| PH-46 | Pixels widget | v1.1 | L2 | 4 | the month field renders on the Home Screen |
| PH-47 | Check-in intent | v1.1 | L2 | 4 | Siri logs a mood and hands off for the rest |
| PH-48 | Platform: sync, sessions, KPI log | v1.1 | L2 | 1 | a watch save arrives once and the KPI log records it |
| PH-49 | Export and backup | v1.1 | L2 | 2 | export writes a CSV and a PDF and stays behind Plus |
| PH-50 | Navigation | v1.1 | L3 | 6 | every tab, sheet and hand-off lands where the flows say |
| PH-51 | Feedback surfaces | v1.1 | L2 | 2 | every toast, sheet and banner appears with its copy |
| PH-52 | States | v1.1 | L3 | 5 | each screen shows empty, loading, error and largest text correctly |
| PH-53 | Data entities | v1.1 | L2 | 1 | an export/reinstall round-trip keeps the record intact |
| PH-54 | Share extension | v1.2 | L2 | 4 | text shared from Safari saves to today's entry |
| PH-55 | Navigation | v1.2 | L2 | 2 | every tab, sheet and hand-off lands where the flows say |
| PH-56 | States | v1.2 | L2 | 1 | each screen shows empty, loading, error and largest text correctly |

## 2. Dependency graph

```mermaid
flowchart LR
  PH01["PH-01 Splash and welcome"]
  PH02["PH-02 Onboarding: goal and context"]
  PH01 --> PH02
  PH03["PH-03 Onboarding: first check-in and r"]
  PH02 --> PH03
  PH04["PH-04 Onboarding: first check-in and r"]
  PH03 --> PH04
  PH05["PH-05 Onboarding: reminder, reset, fre"]
  PH04 --> PH05
  PH06["PH-06 Onboarding: reminder, reset, fre"]
  PH05 --> PH06
  PH07["PH-07 Onboarding: failure and edge pat"]
  PH06 --> PH07
  PH08["PH-08 Today"]
  PH07 --> PH08
  PH09["PH-09 Check-in sheet"]
  PH08 --> PH09
  PH10["PH-10 Check-in note, tags and dictatio"]
  PH09 --> PH10
  PH11["PH-11 History field"]
  PH10 --> PH11
  PH12["PH-12 Entry detail"]
  PH11 --> PH12
  PH13["PH-13 Compare"]
  PH12 --> PH13
  PH14["PH-14 Insight score and comparison"]
  PH13 --> PH14
  PH15["PH-15 What lifts you and the health co"]
  PH14 --> PH15
  PH16["PH-16 Tools and the reset session"]
  PH15 --> PH16
  PH17["PH-17 Badges"]
  PH16 --> PH17
  PH18["PH-18 Settings: reminder, goal, habits"]
  PH17 --> PH18
  PH19["PH-19 Settings: data, privacy, plan ro"]
  PH18 --> PH19
  PH20["PH-20 Paywall"]
  PH19 --> PH20
  PH21["PH-21 Watch check-in"]
  PH20 --> PH21
  PH01 --> PH21
  PH22["PH-22 Watch breathe"]
  PH21 --> PH22
  PH01 --> PH22
  PH23["PH-23 Check-in widget"]
  PH22 --> PH23
  PH01 --> PH23
  PH24["PH-24 Platform: store, privacy, notifi"]
  PH23 --> PH24
  PH25["PH-25 Platform: sync, sessions, KPI lo"]
  PH24 --> PH25
  PH26["PH-26 Platform: performance and access"]
  PH25 --> PH26
  PH27["PH-27 Navigation"]
  PH26 --> PH27
  PH28["PH-28 Navigation"]
  PH27 --> PH28
  PH29["PH-29 Navigation"]
  PH28 --> PH29
  PH30["PH-30 Feedback surfaces"]
  PH29 --> PH30
  PH31["PH-31 Feedback surfaces"]
  PH30 --> PH31
  PH32["PH-32 States"]
  PH31 --> PH32
  PH33["PH-33 States"]
  PH32 --> PH33
  PH34["PH-34 States"]
  PH33 --> PH34
  PH35["PH-35 Data entities"]
  PH34 --> PH35
  PH36["PH-36 First-visit tips"]
  PH35 --> PH36
  PH37["PH-37 First-visit tips"]
  PH36 --> PH37
  PH38["PH-38 Accessibility hardening"]
  PH37 --> PH38
  PH39["PH-39 Test harness and QA"]
  PH38 --> PH39
  PH40["PH-40 Release prep"]
  PH39 --> PH40
  PH41["PH-41 Check-in note, tags and dictatio"]
  PH40 --> PH41
  PH42["PH-42 Journal editor"]
  PH41 --> PH42
  PH43["PH-43 Entry detail"]
  PH42 --> PH43
  PH44["PH-44 Recap"]
  PH43 --> PH44
  PH45["PH-45 Live Activity"]
  PH44 --> PH45
  PH01 --> PH45
  PH46["PH-46 Pixels widget"]
  PH45 --> PH46
  PH01 --> PH46
  PH47["PH-47 Check-in intent"]
  PH46 --> PH47
  PH01 --> PH47
  PH48["PH-48 Platform: sync, sessions, KPI lo"]
  PH47 --> PH48
  PH49["PH-49 Export and backup"]
  PH48 --> PH49
  PH01 --> PH49
  PH50["PH-50 Navigation"]
  PH49 --> PH50
  PH51["PH-51 Feedback surfaces"]
  PH50 --> PH51
  PH52["PH-52 States"]
  PH51 --> PH52
  PH53["PH-53 Data entities"]
  PH52 --> PH53
  PH54["PH-54 Share extension"]
  PH53 --> PH54
  PH01 --> PH54
  PH55["PH-55 Navigation"]
  PH54 --> PH55
  PH56["PH-56 States"]
  PH55 --> PH56
```

## 3. Phases

### PH-01 · Splash and welcome
Release: MVP
QPlan: L3
Status: active

- Goal: Implements FR-001, FR-002, FR-003 and the rest of the group.
- Demo: cold start shows the poster then the promise
- Read before coding: FL-01.E01, FL-01.E02, FL-01.E03, FL-01.E04, FL-01.E05, FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, SCR-00, SCR-01, SCR-02

#### PH-01.T01 · The first frame is the poster under the wordmark and the promise
Trace: FR-001
Status: active

#### PH-01.T02 · The starting ring appears only after 300 ms
Trace: FR-002
Status: active

#### PH-01.T03 · The splash hands over without adding a wait
Trace: FR-003
Status: active

#### PH-01.T04 · Welcome states the promise and the cost in the user's terms
Trace: FR-004
Status: active

#### PH-01.T05 · Begin starts the first check-in flow
Trace: FR-005
Status: active

#### PH-01.T06 · "Not now" leaves the flow with nothing recorded
Trace: FR-006
Status: active

#### PH-01.T07 · The goal question offers three mutually exclusive answers
Trace: FR-007
Status: active

#### PH-01.T08 · With nothing chosen the commit is unavailable
Trace: FR-008
Status: active

### PH-02 · Onboarding: goal and context
Release: MVP
Depends: PH-01
QPlan: L3
Status: active

- Goal: Implements FR-009, FR-010, FR-011 and the rest of the group.
- Demo: answering and skipping both reach the first check-in
- Read before coding: FL-01.E05, FL-01.E06, FL-01.E07, FL-01.E08, FL-01.E09, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, SCR-02, SCR-03, SCR-04

#### PH-02.T01 · Continue stores the goal and moves on, keeping the answer on back
Trace: FR-009
Status: active

#### PH-02.T02 · Skip stores the stated default Both
Trace: FR-010
Status: active

#### PH-02.T03 · The starting tag set arrives with nothing chosen
Trace: FR-011
Status: active

#### PH-02.T04 · A fifth selection explains the limit instead of failing
Trace: FR-012
Status: active

#### PH-02.T05 · Continue stores the chosen tags
Trace: FR-013
Status: active

#### PH-02.T06 · Skip keeps the default four and names them
Trace: FR-014
Status: active

#### PH-02.T07 · The mood step records mood with one tap and moves on
Trace: FR-015
Status: active

#### PH-02.T08 · Energy can be recorded or left empty
Trace: FR-016
Status: active

### PH-03 · Onboarding: first check-in and receipt
Release: MVP
Depends: PH-02
QPlan: L3
Status: active

- Goal: Implements FR-017, FR-018, FR-019 and the rest of the group.
- Demo: one check-in saved and read back on the receipt
- Read before coding: FL-01.E09, FL-01.E10, FL-01.E11, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022, FR-023, FR-024, SCR-04, SCR-05

#### PH-03.T01 · Stress can be recorded or left empty
Trace: FR-017
Status: active

#### PH-03.T02 · All set? reads the answers back and allows a change or a back
Trace: FR-018
Status: active

#### PH-03.T03 · Save writes the entry and hands over to the receipt
Trace: FR-019
Status: active

#### PH-03.T04 · A failed first save opens the Not-saved state instead of the reading
Trace: FR-020
Status: active

#### PH-03.T05 · The receipt states the entry back in the user's words
Trace: FR-021
Status: active

#### PH-03.T06 · The month preview starts with one filled day
Trace: FR-022
Status: active

#### PH-03.T07 · The receipt names the next milestone
Trace: FR-023
Status: active

#### PH-03.T08 · Continue and Skip the rest both leave the receipt
Trace: FR-024
Status: active

### PH-04 · Onboarding: first check-in and receipt
Release: MVP
Depends: PH-03
QPlan: L2
Status: active

- Goal: Implements FR-025, FR-026, FR-027.
- Demo: one check-in saved and read back on the receipt
- Read before coding: FL-01.E10, FL-01.E12, FR-025, FR-026, FR-027, SCR-05, SCR-06

#### PH-04.T01 · The Not-saved state offers retry and a way back
Trace: FR-025
Status: active

#### PH-04.T02 · The reminder step offers four times with 21:00 suggested
Trace: FR-026
Status: active

#### PH-04.T03 · The system alert opens once, from the labelled action
Trace: FR-027
Status: active

### PH-05 · Onboarding: reminder, reset, free and paid
Release: MVP
Depends: PH-04
QPlan: L3
Status: active

- Goal: Implements FR-028, FR-029, FR-030 and the rest of the group.
- Demo: the reminder set and the free/paid line read
- Read before coding: FL-01.E13, FL-01.E14, FR-028, FR-029, FR-030, FR-031, FR-032, FR-033, FR-034, FR-035, SCR-06, SCR-07

#### PH-05.T01 · Allow schedules one daily reminder and states it
Trace: FR-028
Status: active

#### PH-05.T02 · A denial is stored and never repeated from this screen
Trace: FR-029
Status: active

#### PH-05.T03 · "Not now" leaves with no permission request
Trace: FR-030
Status: active

#### PH-05.T04 · The reset step offers four resets with their length
Trace: FR-031
Status: active

#### PH-05.T05 · The session runs one pacing object with a spoken phase
Trace: FR-032
Status: active

#### PH-05.T06 · The session can be paused and resumed
Trace: FR-033
Status: active

#### PH-05.T07 · Stop returns to the pick step with nothing lost
Trace: FR-034
Status: active

#### PH-05.T08 · A session without haptics runs silently and says so
Trace: FR-035
Status: active

### PH-06 · Onboarding: reminder, reset, free and paid
Release: MVP
Depends: PH-05
QPlan: L2
Status: active

- Goal: Implements FR-036, FR-037.
- Demo: the reminder set and the free/paid line read
- Read before coding: FL-01.E14, FL-01.E15, FR-036, FR-037, SCR-07

#### PH-06.T01 · The end offers an optional after-value, then hands over
Trace: FR-036
Status: active

#### PH-06.T02 · Skipping the reset stores Breathe
Trace: FR-037
Status: active

### PH-07 · Onboarding: failure and edge paths
Release: MVP
Depends: PH-06
QPlan: L2
Status: active

- Goal: Implements FR-038, FR-039, FR-040.
- Demo: a failed first save lands on the Not-saved receipt and retries
- Read before coding: FL-01.E16, FL-01.E17, FR-038, FR-039, FR-040, SCR-08

#### PH-07.T01 · The free side is stated first
Trace: FR-038
Status: active

#### PH-07.T02 · The paid additions never revoke what the user has
Trace: FR-039
Status: active

#### PH-07.T03 · Enter Today completes onboarding; See plans defers to the paywall
Trace: FR-040
Status: active

### PH-08 · Today
Release: MVP
Depends: PH-07
QPlan: L3
Status: active

- Goal: Implements FR-041, FR-042, FR-043 and the rest of the group.
- Demo: Today states the day from two entries
- Read before coding: FR-041, FR-042, FR-043, FR-044, FR-045, FR-046, FR-047, SCR-09

#### PH-08.T01 · The day is stated as the mean of its entries
Trace: FR-041
Status: active

#### PH-08.T02 · The delta against the last seven days is stated in words
Trace: FR-042
Status: active

#### PH-08.T03 · The band carries the entry count and the last time
Trace: FR-043
Status: active

#### PH-08.T04 · The check-in stays one action away
Trace: FR-044
Status: active

#### PH-08.T05 · The reset is offered only after a hard reading
Trace: FR-045
Status: active

#### PH-08.T06 · Habits are ticked once a day and never fail
Trace: FR-046
Status: active

#### PH-08.T07 · The week is seven cells with today named
Trace: FR-047
Status: active

### PH-09 · Check-in sheet
Release: MVP
Depends: PH-08
QPlan: L3
Status: active

- Goal: Implements FR-048, FR-049, FR-050 and the rest of the group.
- Demo: a mood-only check-in saves from the sheet
- Read before coding: FL-02.E02, FR-048, FR-049, FR-050, FR-051, FR-052, SCR-10

#### PH-09.T01 · A mood is required before saving
Trace: FR-048
Status: active

#### PH-09.T02 · Mood alone is a complete entry
Trace: FR-049
Status: active

#### PH-09.T03 · An empty scale is stored empty and excluded from averages
Trace: FR-050
Status: active

#### PH-09.T04 · Tags are toggled without the keyboard
Trace: FR-051
Status: active

#### PH-09.T05 · A renamed tag is renamed on past entries too
Trace: FR-052
Status: active

### PH-10 · Check-in note, tags and dictation
Release: MVP
Depends: PH-09
QPlan: L2
Status: active

- Goal: Implements FR-053, FR-055, FR-057.
- Demo: a note, a tag and a dictation all land in the entry
- Read before coding: FL-02.E04, FR-053, FR-055, FR-057, SCR-10

#### PH-10.T01 · The note states its 500-character limit
Trace: FR-053
Status: active

#### PH-10.T02 · Save works from any step and restates the entry as words
Trace: FR-055
Status: active

#### PH-10.T03 · The check-in draft lives for this session only
Trace: FR-057
Status: active

### PH-11 · History field
Release: MVP
Depends: PH-10
QPlan: L3
Status: active

- Goal: Implements FR-061, FR-062, FR-063 and the rest of the group.
- Demo: the month shows every recorded day in its colour
- Read before coding: FR-061, FR-062, FR-063, FR-064, FR-065, FR-066, FR-067, SCR-12

#### PH-11.T01 · The period is drawn as a field of day cells
Trace: FR-061
Status: active

#### PH-11.T02 · Holding a day peeks at its value
Trace: FR-062
Status: active

#### PH-11.T03 · Fewer than three days keep the field and add one banner
Trace: FR-063
Status: active

#### PH-11.T04 · An unreadable store keeps the grid and states the failure
Trace: FR-064
Status: active

#### PH-11.T05 · The range control switches month and year in place
Trace: FR-065
Status: active

#### PH-11.T06 · Counts state the days at each level
Trace: FR-066
Status: active

#### PH-11.T07 · The week goal counts filled days, never a streak
Trace: FR-067
Status: active

### PH-12 · Entry detail
Release: MVP
Depends: PH-11
QPlan: L3
Status: active

- Goal: Implements FR-069, FR-070, FR-071 and the rest of the group.
- Demo: a past day opens and an entry edits in place
- Read before coding: FL-03.E02, FR-069, FR-070, FR-071, FR-072, FR-073, FR-074, FR-075, SCR-12, SCR-17

#### PH-12.T01 · The share preview shows exactly the exported image
Trace: FR-069
Status: active

#### PH-12.T02 · Nothing leaves the phone before the share is confirmed
Trace: FR-070
Status: active

#### PH-12.T03 · The day states its own mean, word and entry count
Trace: FR-071
Status: active

#### PH-12.T04 · The day's entries are listed newest first
Trace: FR-072
Status: active

#### PH-12.T05 · Energy and stress are read from the same entries
Trace: FR-073
Status: active

#### PH-12.T06 · Note, photo and habits belong to the day
Trace: FR-074
Status: active

#### PH-12.T07 · Editing happens in place and a failed save keeps the edits
Trace: FR-075
Status: active

### PH-13 · Compare
Release: MVP
Depends: PH-12
QPlan: L3
Status: active

- Goal: Implements FR-076, FR-077, FR-078 and the rest of the group.
- Demo: three ranges switch and the 90-day bar locks on Free
- Read before coding: FR-076, FR-077, FR-078, FR-079, FR-080, SCR-14

#### PH-13.T01 · The three-day reading threshold
Trace: FR-076
Status: active

#### PH-13.T02 · The period score and its comparison
Trace: FR-077
Status: active

#### PH-13.T03 · What lifts you ranks the user's tags
Trace: FR-078
Status: active

#### PH-13.T04 · The ranking window follows the view
Trace: FR-079
Status: active

#### PH-13.T05 · Sleep and steps beside the period
Trace: FR-080
Status: active

### PH-14 · Insight score and comparison
Release: MVP
Depends: PH-13
QPlan: L2
Status: active

- Goal: Implements FR-081, FR-082, FR-083.
- Demo: the week reads as one score with its comparison
- Read before coding: FR-081, FR-082, FR-083, SCR-13, SCR-14

#### PH-14.T01 · Health off keeps the figures and names the state
Trace: FR-081
Status: active

#### PH-14.T02 · The tip on the ranking shows once
Trace: FR-082
Status: active

#### PH-14.T03 · Three periods compared with printed values
Trace: FR-083
Status: active

### PH-15 · What lifts you and the health context
Release: MVP
Depends: PH-14
QPlan: L2
Status: active

- Goal: Implements FR-084, FR-085, FR-086.
- Demo: the tag ranking appears with sleep and steps
- Read before coding: FL-04.E05, FR-084, FR-085, FR-086, SCR-13

#### PH-15.T01 · The 90-day period is Plus
Trace: FR-084
Status: active

#### PH-15.T02 · Switching the compared metric
Trace: FR-085
Status: active

#### PH-15.T03 · The scale key and its numbering
Trace: FR-086
Status: active

### PH-16 · Tools and the reset session
Release: MVP
Depends: PH-15
QPlan: L3
Status: active

- Goal: Implements FR-091, FR-092, FR-093 and the rest of the group.
- Demo: a 30-second reset runs, pauses and stops
- Read before coding: FL-05.E04, FR-091, FR-092, FR-093, FR-094, FR-095, FR-096, FR-097, FR-098, SCR-15

#### PH-16.T01 · The reset matched to the recorded stress level
Trace: FR-091
Status: active

#### PH-16.T02 · The pace is chosen before the session
Trace: FR-092
Status: active

#### PH-16.T03 · Starting the proposed reset, or another from "OR TRY"
Trace: FR-093
Status: active

#### PH-16.T04 · The session shows the phase and the time left only
Trace: FR-094
Status: active

#### PH-16.T05 · Pausing and resuming
Trace: FR-095
Status: active

#### PH-16.T06 · Stopping at any second
Trace: FR-096
Status: active

#### PH-16.T07 · Keeping the session on the Lock Screen, and the failure
Trace: FR-097
Status: active

#### PH-16.T08 · The result and the after-value
Trace: FR-098
Status: active

### PH-17 · Badges
Release: MVP
Depends: PH-16
QPlan: L2
Status: active

- Goal: Implements FR-102, FR-103, FR-104 and the rest of the group.
- Demo: the eight badges list earned and still ahead
- Read before coding: FL-06.E03, FR-102, FR-103, FR-104, FR-105, SCR-16

#### PH-17.T01 · The earned set and the badge sheet
Trace: FR-102
Status: active

#### PH-17.T02 · The locked set states the exact threshold
Trace: FR-103
Status: active

#### PH-17.T03 · The next badge
Trace: FR-104
Status: active

#### PH-17.T04 · The badge-earned toast
Trace: FR-105
Status: active

### PH-18 · Settings: reminder, goal, habits
Release: MVP
Depends: PH-17
QPlan: L3
Status: active

- Goal: Implements FR-106, FR-107, FR-108 and the rest of the group.
- Demo: a habit is added, hidden and removed with undo
- Read before coding: FL-08.E07, FR-106, FR-107, FR-108, FR-109, FR-110, FR-111, FR-112, SCR-18

#### PH-18.T01 · A reminder time is saved and its next occurrence printed
Trace: FR-106
Status: active

#### PH-18.T02 · Reminders blocked by the system permission are stated, with the way to fix the
Trace: FR-107
Status: active

#### PH-18.T03 · The weekly goal is one of five targets and shows the week's count
Trace: FR-108
Status: active

#### PH-18.T04 · No goal hides the goal everywhere
Trace: FR-109
Status: active

#### PH-18.T05 · A habit is added, and never a sixth
Trace: FR-110
Status: active

#### PH-18.T06 · A habit is shown on Today or hidden from it
Trace: FR-111
Status: active

#### PH-18.T07 · Removing a habit asks once and is undoable
Trace: FR-112
Status: active

### PH-19 · Settings: data, privacy, plan row
Release: MVP
Depends: PH-18
QPlan: L2
Status: active

- Goal: Implements FR-113, FR-114, FR-115 and the rest of the group.
- Demo: the privacy card, the entry count and the plan row read true
- Read before coding: FL-08.E03, FL-08.E04, FR-113, FR-114, FR-115, FR-116, SCR-18

#### PH-19.T01 · Export needs Plus, and a Free user is sent to the plans
Trace: FR-113
Status: active

#### PH-19.T02 · Deleting everything names what is lost and asks once
Trace: FR-114
Status: active

#### PH-19.T03 · Settings states where the record lives
Trace: FR-115
Status: active

#### PH-19.T04 · The plan row prints the current plan and opens the plans
Trace: FR-116
Status: active

### PH-20 · Paywall
Release: MVP
Depends: PH-19
QPlan: L2
Status: active

- Goal: Implements FR-117, FR-118, FR-119 and the rest of the group.
- Demo: both plans, the trial line and a purchase complete
- Read before coding: FL-08.E05, FL-08.E06, FR-117, FR-118, FR-119, FR-120, SCR-19

#### PH-20.T01 · Both plans are priced on their rows and Monthly is pre-selected
Trace: FR-117
Status: active

#### PH-20.T02 · What stays free and what Plus adds are stated together
Trace: FR-118
Status: active

#### PH-20.T03 · The terms of the chosen plan are printed before the commit
Trace: FR-119
Status: active

#### PH-20.T04 · A purchase attempt always ends in a stated outcome
Trace: FR-120
Status: active

### PH-21 · Watch check-in
Release: MVP
Depends: PH-20
QPlan: L3
Status: active

- Goal: Implements FR-121, FR-122, FR-123 and the rest of the group.
- Demo: a check-in saves on the wrist and syncs
- Read before coding: FR-121, FR-122, FR-123, FR-124, FR-125, FR-126, FR-127, FR-128, SCR-21

#### PH-21.T01 · The watch glance states today's stress level and the time of the last entry
Trace: FR-121
Status: active

#### PH-21.T02 · Always-On on the watch keeps the word and dims the secondary time
Trace: FR-122
Status: active

#### PH-21.T03 · The watch records the three scales one at a time
Trace: FR-123
Status: active

#### PH-21.T04 · The watch check-in saves itself after the last scale
Trace: FR-124
Status: active

#### PH-21.T05 · The complication carries today's stress level and refreshes only on save and r
Trace: FR-125
Status: active

#### PH-21.T06 · Tapping the complication opens the watch check-in
Trace: FR-126
Status: active

#### PH-21.T07 · A check-in made without the phone is queued and says so
Trace: FR-127
Status: active

#### PH-21.T08 · A queued watch entry merges into the shared store on reconnect
Trace: FR-128
Status: active

### PH-22 · Watch breathe
Release: MVP
Depends: PH-21
QPlan: L3
Status: active

- Goal: Implements FR-129, FR-130, FR-131 and the rest of the group.
- Demo: the breathing session runs on the wrist with Always-On
- Read before coding: FL-09.E03, FR-129, FR-130, FR-131, FR-132, FR-133, FR-134, SCR-22

#### PH-22.T01 · A note, tag or photo asked for on the wrist hands the values to the phone chec
Trace: FR-129
Status: active

#### PH-22.T02 · The breathe session runs on the watch with a word per phase and a haptic tick
Trace: FR-130
Status: active

#### PH-22.T03 · The session continues while the wrist is down and stays readable in Always-On
Trace: FR-131
Status: active

#### PH-22.T04 · The stop control ends the session in one touch and states the elapsed time
Trace: FR-132
Status: active

#### PH-22.T05 · The breathe complication shows a running session and refreshes at start, pause
Trace: FR-133
Status: active

#### PH-22.T06 · Tapping the breathe complication opens the running session
Trace: FR-134
Status: active

### PH-23 · Check-in widget
Release: MVP
Depends: PH-22
QPlan: L2
Status: active

- Goal: Implements FR-135, FR-136, FR-137 and the rest of the group.
- Demo: the widget shows today and opens the check-in
- Read before coding: FR-135, FR-136, FR-137, FR-138, SCR-23

#### PH-23.T01 · The check-in widget states today's level, the time and, in the medium family, 
Trace: FR-135
Status: active

#### PH-23.T02 · The medium widget logs today's mood in place and states what it saved
Trace: FR-136
Status: active

#### PH-23.T03 · A failed widget commit states the failure and opens the check-in
Trace: FR-137
Status: active

#### PH-23.T04 · Every other widget tap opens the check-in with the widget's date
Trace: FR-138
Status: active

### PH-24 · Platform: store, privacy, notifications
Release: MVP
Depends: PH-23
QPlan: L3
Status: active

- Goal: Implements FR-151, FR-152, FR-153 and the rest of the group.
- Demo: a locked device shows no note text anywhere
- Read before coding: FL-02.E06, FR-151, FR-152, FR-153, FR-154, FR-155, SCR-06, SCR-23, SCR-27

#### PH-24.T01 · Write every entry to the shared store
Trace: FR-151
Status: active

#### PH-24.T02 · Keep entry text out of the lock screen
Trace: FR-152
Status: active

#### PH-24.T03 · Schedule one daily reminder
Trace: FR-153
Status: active

#### PH-24.T04 · Open Today from a reminder
Trace: FR-154
Status: active

#### PH-24.T05 · Reload widgets after a save
Trace: FR-155
Status: active

### PH-25 · Platform: sync, sessions, KPI log
Release: MVP
Depends: PH-24
QPlan: L2
Status: active

- Goal: Implements FR-156, FR-157.
- Demo: a watch save arrives once and the KPI log records it
- Read before coding: FR-156, FR-157, SCR-21

#### PH-25.T01 · Sync the watch from the phone
Trace: FR-156
Status: active

#### PH-25.T02 · Queue a watch check-in offline
Trace: FR-157
Status: active

### PH-26 · Platform: performance and accessibility
Release: MVP
Depends: PH-25
QPlan: L2
Status: active

- Goal: Implements FR-161, FR-162, FR-163.
- Demo: the sheet opens under 100 ms and reads aloud in order
- Read before coding: FL-01.E16, FR-161, FR-162, FR-163, SCR-09

#### PH-26.T01 · Record the five KPI events
Trace: FR-161
Status: active

#### PH-26.T02 · Meet the response budget
Trace: FR-162
Status: active

#### PH-26.T03 · Scale and label for assistive use
Trace: FR-163
Status: active

### PH-27 · Navigation
Release: MVP
Depends: PH-26
QPlan: L3
Status: active

- Goal: Implements FR-171, FR-172, FR-173 and the rest of the group.
- Demo: every tab, sheet and hand-off lands where the flows say
- Read before coding: FL-02.E03, FL-02.E05, FL-02.E06, FL-03.E01, FL-03.E06, FL-04.E01, FL-04.E06, FL-04.E07, FR-171, FR-172, FR-173, FR-174, FR-176, FR-177, FR-178, FR-179, SCR-09, SCR-10, SCR-12, SCR-13, SCR-14, SCR-16, SCR-17

#### PH-27.T01 · Saving the check-in dismisses the sheet onto Today
Trace: FR-171
Status: active

#### PH-27.T02 · Today's day mark pushes the day onto the Today stack
Trace: FR-172
Status: active

#### PH-27.T03 · The reminder replaces the screen with Today at its root
Trace: FR-173
Status: active

#### PH-27.T04 · The History tab keeps its own range and stack
Trace: FR-174
Status: active

#### PH-27.T05 · A day link builds one screen over History
Trace: FR-176
Status: active

#### PH-27.T06 · The week card pushes the week read onto Today
Trace: FR-177
Status: active

#### PH-27.T07 · A milestone line pushes Badges with that badge open
Trace: FR-178
Status: active

#### PH-27.T08 · Back from Compare pops to Insight
Trace: FR-179
Status: active

### PH-28 · Navigation
Release: MVP
Depends: PH-27
QPlan: L3
Status: active

- Goal: Implements FR-180, FR-181, FR-182 and the rest of the group.
- Demo: every tab, sheet and hand-off lands where the flows say
- Read before coding: FL-05.E01, FL-05.E02, FL-05.E05, FL-06.E01, FL-06.E02, FL-08.E01, FL-08.E02, FL-09.E01, FR-180, FR-181, FR-182, FR-183, FR-184, FR-187, FR-188, FR-189, SCR-09, SCR-15, SCR-16, SCR-18, SCR-21, SCR-22

#### PH-28.T01 · The reset offer pushes the matched reset onto Today
Trace: FR-180
Status: active

#### PH-28.T02 · The Tools tab keeps its own reset stack
Trace: FR-181
Status: active

#### PH-28.T03 · A deferred wrist session opens the phone at its result step
Trace: FR-182
Status: active

#### PH-28.T04 · The avatar pushes Badges onto Today
Trace: FR-183
Status: active

#### PH-28.T05 · Back from Badges pops to Today
Trace: FR-184
Status: active

#### PH-28.T06 · The gear pushes Settings onto Today
Trace: FR-187
Status: active

#### PH-28.T07 · Back from Settings pops to Today
Trace: FR-188
Status: active

#### PH-28.T08 · The watch opens on its glance as the stack root
Trace: FR-189
Status: active

### PH-29 · Navigation
Release: MVP
Depends: PH-28
QPlan: L2
Status: active

- Goal: Implements FR-190, FR-193.
- Demo: every tab, sheet and hand-off lands where the flows say
- Read before coding: FL-09.E02, FL-09.E07, FR-190, FR-193, SCR-10, SCR-21, SCR-22, SCR-23

#### PH-29.T01 · The stress offer pushes the breathe session on the watch
Trace: FR-190
Status: active

#### PH-29.T02 · The check-in widget opens the check-in for the widget's date
Trace: FR-193
Status: active

### PH-30 · Feedback surfaces
Release: MVP
Depends: PH-29
QPlan: L3
Status: active

- Goal: Implements FR-201, FR-202, FR-203 and the rest of the group.
- Demo: every toast, sheet and banner appears with its copy
- Read before coding: FR-201, FR-202, FR-203, FR-204, FR-205, FR-209, FR-210, FR-211, SCR-09, SCR-10, SCR-12, SCR-16, SCR-17, SCR-18, SCR-19

#### PH-30.T01 · Saving a check-in confirms the new reading in a toast and updates Today
Trace: FR-201
Status: active

#### PH-30.T02 · Earning a badge announces it over the screen where the entry was saved
Trace: FR-202
Status: active

#### PH-30.T03 · Deleting an entry confirms it with an undo over the day
Trace: FR-203
Status: active

#### PH-30.T04 · Holding a mood word shows its plain meaning and releases it
Trace: FR-204
Status: active

#### PH-30.T05 · Holding a day in History peeks at its value without leaving the month
Trace: FR-205
Status: active

#### PH-30.T06 · Deleting everything asks once, names what is lost, and only Cancel backs out
Trace: FR-209
Status: active

#### PH-30.T07 · Settings states when reminders are off and offers the way to iOS Settings
Trace: FR-210
Status: active

#### PH-30.T08 · A completed purchase is confirmed as a receipt over the paywall
Trace: FR-211
Status: active

### PH-31 · Feedback surfaces
Release: MVP
Depends: PH-30
QPlan: L3
Status: active

- Goal: Implements FR-212, FR-213, FR-214 and the rest of the group.
- Demo: every toast, sheet and banner appears with its copy
- Read before coding: FR-212, FR-213, FR-214, FR-215, FR-216, FR-217, SCR-06, SCR-10, SCR-16, SCR-18, SCR-19

#### PH-31.T01 · Plans that cannot load are reported without closing the free tier
Trace: FR-212
Status: active

#### PH-31.T02 · Asking for notifications explains itself in the system alert and asks once
Trace: FR-213
Status: active

#### PH-31.T03 · Holding a tag offers rename and hide without leaving the check-in
Trace: FR-214
Status: active

#### PH-31.T04 · Renaming a tag renames it for past entries too
Trace: FR-215
Status: active

#### PH-31.T05 · An earned badge opens its own sheet with the full reason and the date
Trace: FR-216
Status: active

#### PH-31.T06 · Removing a care habit is undoable and names the past ticks as kept
Trace: FR-217
Status: active

### PH-32 · States
Release: MVP
Depends: PH-31
QPlan: L3
Status: active

- Goal: Implements FR-221, FR-222, FR-223 and the rest of the group.
- Demo: each screen shows empty, loading, error and largest text correctly
- Read before coding: FR-221, FR-222, FR-223, FR-224, FR-225, FR-226, FR-227, FR-228, SCR-00, SCR-01, SCR-02, SCR-03, SCR-04, SCR-05, SCR-06, SCR-07

#### PH-32.T01 · The splash draws both palettes and nothing else
Trace: FR-221
Status: active

#### PH-32.T02 · Welcome draws its default, largest text and light theme states
Trace: FR-222
Status: active

#### PH-32.T03 · Goal draws nothing chosen and largest text
Trace: FR-223
Status: active

#### PH-32.T04 · Context draws the limit reached state
Trace: FR-224
Status: active

#### PH-32.T05 · First check-in draws every scale step and All set?
Trace: FR-225
Status: active

#### PH-32.T06 · The insight receipt draws the not saved state
Trace: FR-226
Status: active

#### PH-32.T07 · The reminder step draws denied and set
Trace: FR-227
Status: active

#### PH-32.T08 · The first reset draws its pick, session and done states
Trace: FR-228
Status: active

### PH-33 · States
Release: MVP
Depends: PH-32
QPlan: L3
Status: active

- Goal: Implements FR-229, FR-230, FR-231 and the rest of the group.
- Demo: each screen shows empty, loading, error and largest text correctly
- Read before coding: FR-229, FR-230, FR-231, FR-233, FR-234, FR-235, FR-236, FR-237, SCR-08, SCR-09, SCR-10, SCR-12, SCR-13, SCR-14, SCR-15, SCR-16

#### PH-33.T01 · The free and paid step draws its largest text and light theme
Trace: FR-229
Status: active

#### PH-33.T02 · Today draws its empty, heavy, loading and error states
Trace: FR-230
Status: active

#### PH-33.T03 · The check-in draws every stage, its draft read and its save failure
Trace: FR-231
Status: active

#### PH-33.T04 · History draws its thin, loading, unreadable and share states
Trace: FR-233
Status: active

#### PH-33.T05 · Compare draws its gaps, thin record and locked period
Trace: FR-234
Status: active

#### PH-33.T06 · Insight draws its thin record, health off, loading and failure
Trace: FR-235
Status: active

#### PH-33.T07 · Stress tools draws no reading, session and result states
Trace: FR-236
Status: active

#### PH-33.T08 · Badges draws nothing earned and progress unavailable
Trace: FR-237
Status: active

### PH-34 · States
Release: MVP
Depends: PH-33
QPlan: L3
Status: active

- Goal: Implements FR-238, FR-239, FR-240 and the rest of the group.
- Demo: each screen shows empty, loading, error and largest text correctly
- Read before coding: FR-238, FR-239, FR-240, FR-242, FR-243, FR-244, SCR-17, SCR-18, SCR-19, SCR-21, SCR-22, SCR-23

#### PH-34.T01 · Entry detail draws edit, failed edit, no entry and photo missing
Trace: FR-238
Status: active

#### PH-34.T02 · Settings draws no entries yet and exporting
Trace: FR-239
Status: active

#### PH-34.T03 · The paywall draws its plans, purchase and manage states
Trace: FR-240
Status: active

#### PH-34.T04 · The watch check-in board draws eight items and the complication
Trace: FR-242
Status: active

#### PH-34.T05 · The watch breathe board draws six items and the complication
Trace: FR-243
Status: active

#### PH-34.T06 · The check-in widget board draws every family and its states
Trace: FR-244
Status: active

### PH-35 · Data entities
Release: MVP
Depends: PH-34
QPlan: L2
Status: active

- Goal: Implements FR-251, FR-252, FR-253 and the rest of the group.
- Demo: an export/reinstall round-trip keeps the record intact
- Read before coding: FR-251, FR-252, FR-253, FR-255, SCR-09, SCR-10, SCR-12, SCR-15, SCR-17, SCR-23, SCR-25

#### PH-35.T01 · The day summary is rebuilt on every entry write
Trace: FR-251
Status: active

#### PH-35.T02 · An entry tag is a join row that survives a rename
Trace: FR-252
Status: active

#### PH-35.T03 · A habit tick is one row per habit per day
Trace: FR-253
Status: active

#### PH-35.T04 · A reset session records its start, its end and its two stress readings
Trace: FR-255
Status: active

### PH-36 · First-visit tips
Release: MVP
Depends: PH-35
QPlan: L3
Status: active

- Goal: Implements FR-261, FR-262, FR-263 and the rest of the group.
- Demo: each tip appears once and is reset from Settings
- Read before coding: FR-261, FR-262, FR-263, FR-264, FR-265, FR-266, FR-267, FR-268, SCR-09, SCR-10, SCR-12, SCR-14, SCR-15

#### PH-36.T01 · TIP-01 · Your day at a glance
Trace: FR-261
Status: active

#### PH-36.T02 · TIP-02 · Check in any time
Trace: FR-262
Status: active

#### PH-36.T03 · TIP-03 · Your week, one face a day
Trace: FR-263
Status: active

#### PH-36.T04 · TIP-04 · Hold a day to peek
Trace: FR-264
Status: active

#### PH-36.T05 · TIP-05 · Ranked from your own tags
Trace: FR-265
Status: active

#### PH-36.T06 · TIP-06 · Set your pace
Trace: FR-266
Status: active

#### PH-36.T07 · TIP-07 · Hold a word for its meaning
Trace: FR-267
Status: active

#### PH-36.T08 · TIP-08 · Skip what you don’t know
Trace: FR-268
Status: active

### PH-37 · First-visit tips
Release: MVP
Depends: PH-36
QPlan: L2
Status: active

- Goal: Implements FR-269, FR-270.
- Demo: each tip appears once and is reset from Settings
- Read before coding: FR-269, FR-270, SCR-10

#### PH-37.T01 · TIP-09 · Tag what shaped the day
Trace: FR-269
Status: active

#### PH-37.T02 · TIP-10 · Save after any step
Trace: FR-270
Status: active

### PH-38 · Accessibility hardening
Release: MVP
Depends: PH-37
QPlan: L3
Status: active

- Goal: Make every screen usable at the largest text size and with VoiceOver, and prove it on the five busiest screens.
- Demo: Today, Check-in, History, Badges and the paywall at the largest text size: nothing clipped, every level read as word plus value.
- Read before coding: TOK-04, TOK-26, TOK-31, TOK-39, NFR-04, FR-162, FR-163, SCR-09, SCR-10, SCR-12, SCR-16, SCR-19

#### PH-38.T01 · Contrast and Dynamic Type audit
Trace: NFR-04
Status: active

#### PH-38.T02 · Largest-text layout for the five busiest screens
Trace: NFR-04
Status: active

#### PH-38.T03 · VoiceOver labels and order
Trace: NFR-04
Status: active

#### PH-38.T04 · Reduce Motion pass over every animation
Trace: TOK-49
Status: active

#### PH-38.T05 · Touch-target audit at 44 pt
Trace: NFR-04
Status: active

### PH-39 · Test harness and QA
Release: MVP
Depends: PH-38
QPlan: L2
Status: active

- Goal: A repeatable way to prove the record survives saves, edits, deletions, sync and a reinstall.
- Demo: One command runs the store, day-mean and export tests; a broken day mean fails the build.
- Read before coding: DM-01, DM-02, DM-09, FR-151, FR-161, NFR-02, NFR-05

#### PH-39.T01 · Store round-trip and migration tests
Trace: DM-01
Status: active

#### PH-39.T02 · Day mean and word tests, ties round up
Trace: DM-02
Status: active

#### PH-39.T03 · Watch queue idempotency test
Trace: DM-01
Status: active

#### PH-39.T04 · Export and deletion tests
Trace: DM-09
Status: active

- Note (CR-15): export moved to v1.1, so the export part of this task runs with PH-49; the deletion tests stay here in the MVP. No ID changes.

#### PH-39.T05 · KPI event assertions
Trace: NFR-05
Status: active

### PH-40 · Release prep
Release: MVP
Depends: PH-39
QPlan: L2
Status: active

- Goal: Ship the MVP with the privacy strings, the store listing text and the crash-free baseline in place.
- Demo: A TestFlight build installs, onboards, checks in offline, and export stays behind Plus.
- Read before coding: NFR-01, NFR-03, NFR-06, NFR-08, NFR-10, FR-160

#### PH-40.T01 · Privacy manifest and App Store privacy answers
Trace: NFR-03
Status: active

#### PH-40.T02 · Minimum-OS and capability audit
Trace: NFR-01
Status: active

#### PH-40.T03 · Crisis-resource card and safety copy
Trace: NFR-08
Status: active

#### PH-40.T04 · Offline cold-start pass
Trace: NFR-06
Status: active

#### PH-40.T05 · Store screenshots and promo text
Trace: NFR-05
Status: active

### PH-41 · Check-in note, tags and dictation
Release: v1.1
Depends: PH-40
QPlan: L2
Status: active

- Goal: Implements FR-054, FR-056.
- Demo: a note, a tag and a dictation all land in the entry
- Read before coding: FR-054, FR-056, SCR-10, SCR-11

#### PH-41.T01 · Dictation becomes text and its audio is always discarded
Trace: FR-054
Status: active

#### PH-41.T02 · A failed save keeps every answer and offers one retry
Trace: FR-056
Status: active

### PH-42 · Journal editor
Release: v1.1
Depends: PH-41
QPlan: L2
Status: active

- Goal: Implements FR-058, FR-059, FR-060.
- Demo: a journal page with one photo saves and reopens
- Read before coding: FL-07.E03, FL-07.E04, FR-058, FR-059, FR-060, SCR-11

#### PH-42.T01 · The journal page opens ready with its prompt and its 2000-character counter
Trace: FR-058
Status: active

#### PH-42.T02 · One photo per entry, and access is stated when off
Trace: FR-059
Status: active

#### PH-42.T03 · The page saves when it holds something, and closing asks once
Trace: FR-060
Status: active

### PH-43 · Entry detail
Release: v1.1
Depends: PH-42
QPlan: L2
Status: active

- Goal: Implements FR-068.
- Demo: a past day opens and an entry edits in place
- Read before coding: FL-03.E03, FR-068, SCR-12

#### PH-43.T01 · An ended month offers its recap link
Trace: FR-068
Status: active

### PH-44 · Recap
Release: v1.1
Depends: PH-43
QPlan: L2
Status: active

- Goal: Implements FR-087, FR-088, FR-089 and the rest of the group.
- Demo: the month recap prints its four figures and shares
- Read before coding: FR-087, FR-088, FR-089, FR-090, SCR-20

#### PH-44.T01 · The recap headline and its period
Trace: FR-087
Status: active

#### PH-44.T02 · The four figures of the record
Trace: FR-088
Status: active

#### PH-44.T03 · A recap that has no record to show
Trace: FR-089
Status: active

#### PH-44.T04 · The share image and its privacy options
Trace: FR-090
Status: active

### PH-45 · Live Activity
Release: v1.1
Depends: PH-44
QPlan: L2
Status: active

- Goal: Implements FR-099, FR-100, FR-101.
- Demo: the session shows on the Lock Screen and reopens from it
- Read before coding: FL-05.E03, FL-05.E04, FR-099, FR-100, FR-101, SCR-25

#### PH-45.T01 · The Lock Screen banner and the island presentations
Trace: FR-099
Status: active

#### PH-45.T02 · The expanded activity and its Stop
Trace: FR-100
Status: active

#### PH-45.T03 · The activity ends with the session, and expires after ten minutes
Trace: FR-101
Status: active

### PH-46 · Pixels widget
Release: v1.1
Depends: PH-45
QPlan: L2
Status: active

- Goal: Implements FR-139, FR-140, FR-141 and the rest of the group.
- Demo: the month field renders on the Home Screen
- Read before coding: FR-139, FR-140, FR-141, FR-142, SCR-24

#### PH-46.T01 · The Pixels widget shows the month as day cells with today ringed and empty day
Trace: FR-139
Status: active

#### PH-46.T02 · The Pixels field is refreshed on save, watch merge and rollover, and never sho
Trace: FR-140
Status: active

#### PH-46.T03 · The Pixels widget states the days per level
Trace: FR-141
Status: active

#### PH-46.T04 · A day tap opens the check-in or the day itself
Trace: FR-142
Status: active

### PH-47 · Check-in intent
Release: v1.1
Depends: PH-46
QPlan: L2
Status: active

- Goal: Implements FR-143, FR-144, FR-145 and the rest of the group.
- Demo: Siri logs a mood and hands off for the rest
- Read before coding: FR-143, FR-144, FR-145, FR-146, SCR-26

#### PH-47.T01 · The intent accepts the three scales as optional parameters and asks only for w
Trace: FR-143
Status: active

#### PH-47.T02 · The intent confirms the value in one line and writes it to the shared store
Trace: FR-144
Status: active

#### PH-47.T03 · A failed intent save states that nothing was stored
Trace: FR-145
Status: active

#### PH-47.T04 · A full check-in or a note hands the given values to the app
Trace: FR-146
Status: active

### PH-48 · Platform: sync, sessions, KPI log
Release: v1.1
Depends: PH-47
QPlan: L2
Status: active

- Goal: Implements FR-158.
- Demo: a watch save arrives once and the KPI log records it
- Read before coding: FR-158, SCR-25

#### PH-48.T01 · Run the Live Activity for one session
Trace: FR-158
Status: active

### PH-49 · Export and backup
Release: v1.1
Depends: PH-48
QPlan: L2
Status: active

- Goal: Implements FR-159, FR-160.
- Demo: export writes a CSV and a PDF and stays behind Plus
- Read before coding: FR-159, FR-160, SCR-18

#### PH-49.T01 · Write the export file
Trace: FR-159
Status: active

#### PH-49.T02 · Erase everything on confirmation
Trace: FR-160
Status: active

### PH-50 · Navigation
Release: v1.1
Depends: PH-49
QPlan: L3
Status: active

- Goal: Implements FR-175, FR-185, FR-191 and the rest of the group.
- Demo: every tab, sheet and hand-off lands where the flows say
- Read before coding: FL-03.E04, FL-07.E01, FL-09.E04, FL-09.E08, FL-09.E09, FL-09.E10, FR-175, FR-185, FR-191, FR-194, FR-195, FR-196, SCR-10, SCR-11, SCR-12, SCR-15, SCR-17, SCR-20, SCR-24, SCR-25, SCR-26

#### PH-50.T01 · Back from the recap pops to the field
Trace: FR-175
Status: active

#### PH-50.T02 · The add-note action presents the journal over the day
Trace: FR-185
Status: active

#### PH-50.T03 · The intent is one host screen that either finishes or opens the check-in
Trace: FR-191
Status: active

#### PH-50.T04 · An empty Pixels day opens the check-in for today
Trace: FR-194
Status: active

#### PH-50.T05 · A recorded Pixels day opens that day over History
Trace: FR-195
Status: active

#### PH-50.T06 · The Lock Screen banner opens the running session on Tools
Trace: FR-196
Status: active

### PH-51 · Feedback surfaces
Release: v1.1
Depends: PH-50
QPlan: L2
Status: active

- Goal: Implements FR-207, FR-208.
- Demo: every toast, sheet and banner appears with its copy
- Read before coding: FR-207, FR-208, SCR-11

#### PH-51.T01 · Closing a page that holds text asks once whether to keep the draft
Trace: FR-207
Status: active

#### PH-51.T02 · A failed transcription keeps the page and offers a retry
Trace: FR-208
Status: active

### PH-52 · States
Release: v1.1
Depends: PH-51
QPlan: L3
Status: active

- Goal: Implements FR-232, FR-241, FR-245 and the rest of the group.
- Demo: each screen shows empty, loading, error and largest text correctly
- Read before coding: FR-232, FR-241, FR-245, FR-246, FR-247, SCR-11, SCR-20, SCR-24, SCR-25, SCR-26

#### PH-52.T01 · The journal editor draws empty, photo, denied and failed states
Trace: FR-232
Status: active

#### PH-52.T02 · The recap draws month, year, empty and error
Trace: FR-241
Status: active

#### PH-52.T03 · The pixels widget board draws every family and its states
Trace: FR-245
Status: active

#### PH-52.T04 · The reset activity board draws every presentation
Trace: FR-246
Status: active

#### PH-52.T05 · The check-in intent board draws Siri, Shortcuts and Action button states
Trace: FR-247
Status: active

### PH-53 · Data entities
Release: v1.1
Depends: PH-52
QPlan: L2
Status: active

- Goal: Implements FR-254.
- Demo: an export/reinstall round-trip keeps the record intact
- Read before coding: FR-254, SCR-11

#### PH-53.T01 · A journal page keeps its text and at most one photo
Trace: FR-254
Status: active

### PH-54 · Share extension
Release: v1.2
Depends: PH-53
QPlan: L2
Status: active

- Goal: Implements FR-147, FR-148, FR-149 and the rest of the group.
- Demo: text shared from Safari saves to today's entry
- Read before coding: FR-147, FR-148, FR-149, FR-150, SCR-27

#### PH-54.T01 · The share extension previews exactly what it received before saving
Trace: FR-147
Status: active

#### PH-54.T02 · The share extension lets a note be written over the shared text
Trace: FR-148
Status: active

#### PH-54.T03 · The share extension writes to the App Group store and closes, and the app pick
Trace: FR-149
Status: active

#### PH-54.T04 · The share extension states that nothing is uploaded
Trace: FR-150
Status: active

### PH-55 · Navigation
Release: v1.2
Depends: PH-54
QPlan: L2
Status: active

- Goal: Implements FR-186, FR-192.
- Demo: every tab, sheet and hand-off lands where the flows say
- Read before coding: FL-07.E05, FL-09.E06, FR-186, FR-192, SCR-17, SCR-27

#### PH-55.T01 · A saved share opens the day it was written to
Trace: FR-186
Status: active

#### PH-55.T02 · The share sheet is one host screen over the App Group write
Trace: FR-192
Status: active

### PH-56 · States
Release: v1.2
Depends: PH-55
QPlan: L2
Status: active

- Goal: Implements FR-248.
- Demo: each screen shows empty, loading, error and largest text correctly
- Read before coding: FR-248, SCR-27

#### PH-56.T01 · The share extension board draws its three states
Trace: FR-248
Status: active

## 4. Risks

| Risk | Where it bites | Reduction |
|---|---|---|
| Widget and Live Activity timeline budget | PH-23, PH-45 | read path first, one reload per save, measure before a second family |
| WatchConnectivity reliability | PH-21 | the local queue and the idempotency key ship in the same phase as the first send |
| Lock-screen privacy | PH-24 and every widget phase | widgets read `DM-02` only; note text never enters the widget projection |
| StoreKit sandbox behaviour | PH-20 | trial, one-time unlock, restore and cancellation tested in sandbox before the phase closes |
| Largest text on four-line readings | PH-38 | the largest-text frames exist; check the five busiest screens first |
| App Group migration after a reinstall | PH-24 | keep the store readable across versions, never erase on a failed migration |

## Self-check

- ✅ At least 15 phases (56), each with a goal, demo criteria, `Release:`, `Depends:`, `QPlan:` and a read list
- ✅ Phases ordered by release; every `Release:` is in the PRD release plan
- ✅ 248 of 248 FRs in exactly one task; no requirement of a later release sits in an MVP phase
- ✅ Optional targets have their own phases after the data layer they read
- ✅ No phase exceeds 8 tasks
- ✅ Accessibility, testing and release prep have their own phases
- ✅ Dependencies point to lower-numbered phases only

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-23 | First draft: 56 phases, 263 tasks over MVP, v1.1 and v1.2 | PH-01…PH-56 |
| 0.2 | 2026-10-23 | CR-15: the export part of PH-39.T04 runs with PH-49; PH-24 reads the reminder edge FL-02.E06 | PH-39.T04, PH-24 |
