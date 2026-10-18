---
spec: 03-screens/_inventory
version: 0.1
status: approved
built_from:
  - 01-prd@0.1
  - 02-design-direction@0.1
updated: 2026-10-18
---

# Screen inventory · MoodTracker

## Splash and onboarding

- Onboarding style: **B (try the main task) + D (explain the permission first)** — 2 steps, both skippable. Because F-01 is the whole loop and the user's first value is a real check-in, and the only permission the app needs at full value is the reminder (F-05), which the app can run without (a skipped step leaves F-05 available later from SCR-11, per DD-03 and `onboarding-screens` §3).
- No splash: there is no first-launch work to cover and the pre-sentence state is a real home state, so a brand moment would only delay the first check-in (`onboarding-screens` §2 default).
- Launch screen: resembles **SCR-03** (today, before any entry) for returning users and **SCR-01** for new users; both cases resemble the same image — a plain white page with no text and no logo — so one launch image serves both.
- Returning users: onboarding is skipped through a stored completion flag and the app restores the screen they left (SCR-03, or the day they were reviewing); the reminder hour is editable in SCR-11.
- Reopen onboarding/tutorial from: SCR-11 → "How checking in works".

| SCR | Kind | Step | Goal | Skippable | Trace |
|---|---|---|---|---|---|
| SCR-01 | onboarding | 1/2 | Log the first real check-in (mood and energy) while the app explains why it asks | yes | F-01 |
| SCR-02 | onboarding | 2/2 | Choose the reminder hour and decide whether notifications are on | yes | F-05 |

## Screen inventory

| SCR | Name | User goal | Type | Surface |
|---|---|---|---|---|
| SCR-03 | Today | See today's state, this week's sentence and the way to check in | main | iphone |
| SCR-04 | Check-in question | Answer how today felt | main | iphone |
| SCR-05 | Check-in context | Add energy, context tags and an optional note to the entry just made | main | iphone |
| SCR-06 | Day page | Read or amend one day in full | main | iphone |
| SCR-07 | Days | Move through past days and see how much of the period has an entry | main | iphone |
| SCR-08 | Week insight | Understand what moved the mood over a week | main | iphone |
| SCR-09 | Export summary | Produce a summary to hand to a therapist | secondary | iphone |
| SCR-10 | Premium | Decide about the subscription, start the trial or restore a purchase | system | iphone |
| SCR-11 | Settings | Set the reminder hour, manage tags, control privacy, data and HealthKit | system | iphone |

## F → SCR matrix

| F | Priority | Target | SCR |
|---|---|---|---|
| F-01 | Must | iphone | SCR-01, SCR-04, SCR-05 |
| F-02 | Must | iphone | SCR-05, SCR-06 |
| F-03 | Must | iphone | SCR-08, SCR-03 |
| F-04 | Must | iphone | SCR-07, SCR-06 |
| F-05 | Must | iphone | SCR-02, SCR-03, SCR-11 |
| F-06 | Must | iphone, widget, extension:intents | SCR-04, SCR-12, SCR-13, SCR-16 |
| F-07 | Must | iphone | SCR-10, SCR-11 |
| F-08 | Should | iphone | SCR-11 |
| F-09 | Should | watch | SCR-14, SCR-15 |
| F-10 | Should | iphone | SCR-09 |
| F-11 | Could | iphone | — (no screen, see below) |
| F-12 | Could | iphone | — (no screen, see below) |
| F-13 | Won't | iphone | — (rejected in the PRD) |
| F-14 | Won't | iphone | — (rejected in the PRD) |

## Features without screens

| F | Priority | Reason |
|---|---|---|
| F-11 | Could | The Face ID lock (v1.2) adds no goal of its own; iOS data protection covers the store until it ships, and SCR-11 keeps a grouped security section ready for it |
| F-12 | Could | The monthly report (v1.2) reuses SCR-08's period toggle; it needs a screen only when the feature ships |
| F-13 | Won't | Rejected in `01-prd` §4 (social sharing) |
| F-14 | Won't | Rejected in `01-prd` §4 (cloud AI coach) |

## Other targets

### widget

| SCR | Name | Kind of surface | Families / presentations | Refresh | Tap opens | Trace |
|---|---|---|---|---|---|---|
| SCR-12 | Today widget | widget (one kind, all sizes) | systemSmall, systemMedium, accessoryCircular, accessoryRectangular, accessoryInline | after a check-in, at the reminder hour, and at the day change; content is a day-resolution reading, so no second-by-second updates | SCR-03 for the whole widget; the log control starts the check-in question (SCR-04) | F-06 |
| SCR-13 | Evening window | Live Activity | Lock Screen presentation, Dynamic Island compact, minimal, expanded | starts at the reminder hour (F-05), updates when the check-in is saved, ends when today has an entry or when the window closes | SCR-04 | F-06, F-05 |

### watch

| SCR | Name | Goal (glance) | Complications | Works without phone | Trace |
|---|---|---|---|---|---|
| SCR-14 | Watch check-in | Answer how today felt in a few seconds from the wrist | none (this screen is not a complication) | yes — writes locally and syncs later | F-09 |
| SCR-15 | Today glance | See whether today already has an entry, and the day's mark, without opening anything | circular, corner, rectangular, inline | yes — reads the shared store | F-09 |

### extension:intents

| SCR | Name | Host | Hand-off to app | Trace |
|---|---|---|---|---|
| SCR-16 | Log and answer | Siri, Shortcuts and the Control Center control (App Intents extension) | writes straight into the shared store; opens SCR-03 or SCR-04 only when an answer needs a second step | F-06 |

## Self-check

- ✅ Splash/onboarding settled, iPhone surface only, numbered before every main screen, ≤ 5 steps in total and skippable
- ✅ Launch screen and Returning users lines present
- ✅ Every Must/Should F has at least one SCR
- ✅ Screens grouped by user goal, not one per F
- ✅ Required system screens present (onboarding, permission step, settings, premium boundary) per NFR
- ✅ Screen count is sensible (8–15 iPhone screens for a small app) or explained
- ✅ Every SCR's Surface is a target declared in `01-prd` `targets:`; iPhone screens numbered before other surfaces
- ✅ Each optional target has ≥ 1 SCR with that Surface; every F with `Target: <t>` maps to a screen of surface `<t>`
- ✅ Other targets lists every non-iPhone surface

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
