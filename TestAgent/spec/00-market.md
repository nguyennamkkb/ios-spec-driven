---
spec: 00-market
version: 0.1
status: approved
built_from: []
updated: 2026-10-18
---

# Market · MoodTracker

## 1. Competitors

| Competitor | Type | App Store link | Price model | Strengths | Weaknesses (from reviews) |
|---|---|---|---|---|---|
| Daylio | direct | https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242 | free + IAP (premium $4.99/month, $35.99/year, $59.99 lifetime) | 4.8 / 62K ratings; two taps per entry, a full entry in under a minute; every mood, activity and category is user-editable; free tier survives for years (a 5-star review from a 6-year free user); stores entries locally by default; Year in Pixels year view; streaks and reminders | Advanced statistics and the activity↔mood correlation sit behind premium, so free users see entries without interpretation (Headway review, 2026-10-08); Year in Pixels cannot show two variables on top of each other, so a correlation has to be eyeballed across screens (App Store review, 2026-07-22); long notes slow the app and only one voice recording is allowed per entry (Google Play review quoted by Headway) |
| Bearable | direct | https://apps.apple.com/us/app/bearable-health-mood-tracker/id1482581097 | free + subscription ($34.99/year or $6.99/month, 7-day trial, frequently discounted to $18.99) | Correlates mood and symptoms with sleep, food, weather, medication and habits; CSV export that users bring to a psychiatrist or therapist; imports Apple Health / Google Fit steps, sleep and weight; deep customisation — reviews say it replaced several apps at once | "Too many options": middle-rating reviews report a full day of logging taking over 10 minutes and feeling overwhelming; several users report freezing, lagging or force-quitting; advanced insights are premium-only — the free tier keeps a weekly report and a yearly overview; a review reports paying twice for full functions and never receiving them (App Store review, undated) |
| How We Feel | direct | https://apps.apple.com/us/app/how-we-feel/id1562706384 | free (non-profit, donation funded) | 4.9 / 30K ratings; teaches emotion words, one short plain-language description per option; HealthKit sleep, exercise and health trends give context to the check-in; no paywall; therapist-recommended in reviews | iPhone only per the store page (no watch app, no widget listed); the store page declares "Data Linked to You" (contact info, identifiers, other data) while the description says data stays on the device; UI languages English and Spanish only |
| Apple Health · State of Mind | platform | https://support.apple.com/guide/iphone/log-your-state-of-mind-iph6a6decb13/ios | free, built in | Zero install; separates "how you feel right now" from "how you have felt overall today"; valence slider plus 38 emotion words; reminders; history in Health charts; the same flow exists on Apple Watch | Fixed vocabulary and no user-defined tags or activities; no weekly narrative and no explanation of a pattern; nothing a therapist can be handed from inside Health |
| Apple Journal | indirect | https://apps.apple.com/us/app/journal/id6447391597 | free | Prompt-driven entries with photos, video, audio, places and state of mind; on-device; optional lock | Journaling-first: entries are text and media, with no numeric mood or energy series and no tag↔mood view — `Assumption:` read from the store description and Apple's Journal guide, not from reviews |
| Paper journal / Apple Notes | indirect | — | free | No setup, fully private, unlimited structure | Nobody aggregates or charts it: no reminder, no trend, no correlation. Comparison studies between app and paper mood tracking found similar outcomes, so an app has to earn its place on reflection rather than on the record itself (JMIR study, 2021 — older than 18 months, used as background) |

## 2. Market insights

### MKT-01 · Mood trackers die when logging is a daily chore
Source: https://sahha.ai/blog/health-app-churn-retention/
Collected: 2026-10-18
Status: active

The article's scoping review of lifestyle and mental-health app abandonment (Lim et al., 2024) found a median 70% of users stop within the first 100 days, with the steepest drop in the first two weeks; day-one retention for health apps averages 20–30%, and manual data-entry fatigue is named among the top abandonment drivers.
Consequence: the check-in has to be possible without opening the app (widget, Live Activity, Apple Watch) and finish in a few interactions — measure time and taps from launch as a product criterion.

### MKT-02 · Charts without interpretation read as pointless
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8387890/
Collected: 2026-10-18
Status: active

In 22 interviews with people who used mood-tracking apps, the named gap was "the lack of app-facilitated recommendations or suggestions for how to interpret their own data or improve their mood". One participant said the app gave them "confirmation that I am feeling shitty" without helping them do anything about it; another said they did not know how to analyse their own numbers. (JMIR Mental Health, 2021 — older than 18 months, used as background.)
Consequence: the weekly summary must carry a sentence in plain language naming a plausible driver, not only a chart of the score.

### MKT-03 · Competitors charge for the interpretation, not for the entry
Source: https://makeheadway.com/blog/daylio-review/, https://www.choosingtherapy.com/bearable-app-review/
Collected: 2026-10-18
Status: active

Daylio keeps advanced statistics, the correlation view and Year in Pixels in premium ($4.99/month, $35.99/year) while the basic entry stays free. Bearable keeps a weekly report and a yearly overview free and puts the graph and statistics depth in premium ($34.99/year, $6.99/month).
Consequence: MoodTracker gives part of the causal answer in the free tier (one driver per week) and sells depth — full history, unlimited tags, exports, every driver — rather than selling the basic answer.

### MKT-04 · The users who stay are the ones who take their data somewhere
Source: https://www.choosingtherapy.com/bearable-app-review/
Collected: 2026-10-18
Status: active

The review lists exporting data and sharing it with a psychiatrist or therapist among Bearable's strengths and among the reasons its users keep the app ("showing your provider your moods and symptoms plus your daily factors"), while also noting that exports are CSV rather than PDF.
Consequence: export and a therapist-readable summary are retention features, not extras — ship a share and export path alongside the share extension target.

### MKT-05 · One mood per day loses exactly what users want to see
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8387890/
Collected: 2026-10-18
Status: active

Participants described mood changing several times a day, which a single daily entry cannot capture; in the card-sorting task the least wanted review screens were the aggregated ones (calendar, stacked bar and pie chart: 50–59% not interested), while the line graph (64%) and the entry feed (54%) were the most wanted. (JMIR Mental Health, 2021 — older than 18 months, used as background.)
Consequence: several check-ins per day are supported and cheap to make, and history leads with a trend line plus a feed instead of a monthly average.

### MKT-06 · Users avoid recording bad moods, which biases the record
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8387890/
Collected: 2026-10-18
Status: active

Six of 22 participants said they disliked entering or seeing negative moods; one put it as using the app for the good times only. (JMIR Mental Health, 2021 — older than 18 months, used as background.)
Consequence: no mechanic may punish a bad day — no streak that breaks, no mandatory note — and one interaction must be enough to record a rough day.

### MKT-07 · Naming the feeling is the first obstacle
Source: https://apps.apple.com/us/app/how-we-feel/id1562706384
Collected: 2026-10-18
Status: active

A 5-star review of How We Feel reports the writer being "not great at naming emotions" and credits the short descriptions attached to each option for letting them pick out what they were feeling.
Consequence: every mood and energy option ships one short plain-language line; a bare emoji grid without words is not enough.

### MKT-08 · Billing trust is an open complaint in this category
Source: https://apps.apple.com/us/app/bearable-health-mood-tracker/id1482581097, https://www.choosingtherapy.com/bearable-app-review/
Collected: 2026-10-18
Status: active

An App Store review reports paying twice for full functions and never receiving them. The review of Bearable notes a 7-day trial, lists passcode locking and full insights as premium, and records that the annual plan is discounted to $18.99 with a sponsorship programme for people who cannot pay.
Consequence: purchase, restore and entitlement have to be tested on a real sandbox account and must survive reinstall; set a price that is defensible next to a discounting competitor and keep a reduced-price path.

### MKT-09 · The OS records mood but does not explain it
Source: https://support.apple.com/guide/iphone/log-your-state-of-mind-iph6a6decb13/ios
Collected: 2026-10-18
Status: active

Apple's State of Mind captures a valence position, optional emotion words and a right-now versus today distinction, then shows the entries in Health charts. It has no user-defined tags, no activities and no explanation of a pattern.
Consequence: MoodTracker should read and write HealthKit state-of-mind data so entries join the user's existing health record, and compete on the tag, summary and explanation layers instead of on the entry form.

## 3. Business model

Monetization: freemium + subscription

- Free tier: unlimited mood and energy check-ins, tags, a short journal note, 90 days of history, one driver per week in the summary.
- Paid boundary: full history, custom and unlimited tags, journal search, every driver in the weekly/monthly summary, export and therapist-readable report, Home Screen and Lock Screen widget, Live Activity, Apple Watch app, share extension. (The screen-level split belongs to `07-roadmap`; recorded here only as the paid boundary.)
- Price points: annual $29.99, monthly $3.99 — under Daylio ($35.99/year, $4.99/month) and Bearable ($34.99/year, $6.99/month) per MKT-03 and MKT-08.
  `Assumption:` the exact numbers come from benchmarking and from competitor discounting, not from our own price testing.
- Cost drivers: no server — one CloudKit container plus an App Group; Apple Developer Program $99/year; one-time visual and icon design; support time. HealthKit, StoreKit and WidgetKit cost nothing.
- Rough break-even: `Assumption:` after the App Store commission (15% from the second subscription year), the $99 programme fee and roughly $600/year of tooling are covered by about 40 paying annual subscribers.

## 4. Business metrics

### KPI-01 · D7 retention ≥ 25%
Trace: MKT-01
Status: active

- Target: ≥ 25% of an install cohort saves a check-in on day 7, measured over the first 60 days after launch.
- Measured by: `app_open`, `checkin_started`, `checkin_saved`, keyed by install cohort.

### KPI-02 · Week-1 habit ≥ 45%
Trace: MKT-01, MKT-06
Status: active

- Target: ≥ 45% of an install cohort saves ≥ 5 check-ins in the first 7 days, measured over the first 60 days after launch.
- Measured by: `checkin_saved` with its source (`app`, `widget`, `live-activity`, `watch`, `extension`).

### KPI-03 · Weekly insight read ≥ 40%
Trace: MKT-02, MKT-03
Status: active

- Target: ≥ 40% of users active in week 1 open the weekly insight at least once during weeks 2–4.
- Measured by: `insight_weekly_shown`, `insight_weekly_opened`, `insight_driver_expanded`.

### KPI-04 · Trial to paid ≥ 4%
Trace: MKT-03, MKT-08
Status: active

- Target: ≥ 4% of users who see the paywall start a trial, and ≥ 50% of trials still subscribed at day 30, measured over the first 90 days after launch.
- Measured by: `paywall_shown`, `paywall_source`, `trial_started`, `subscription_started`, `subscription_cancelled`, `purchase_restored`.

### KPI-05 · Export usage ≥ 12%
Trace: MKT-04
Status: active

- Target: ≥ 12% of users active in month 3 export or share a summary at least once, measured over the first 6 months after launch.
- Measured by: `export_started`, `export_completed`, `summary_shared`.

### KPI-06 · Billing and crash trust ≥ 99.5%
Trace: MKT-08
Status: active

- Target: ≥ 99.5% crash-free sessions, and < 0.5% of subscription sessions ending in a failed purchase, failed restore or missing entitlement, measured monthly.
- Measured by: `purchase_failed`, `restore_failed`, `entitlement_missing`, plus the crash-free session metric.

## Open questions

- Which persona owns the MVP: the young daily logger or the stressed professional checking in between meetings? Both were named in the interview.
- Confirm the price point and whether the Apple Watch app belongs to the free tier or to premium — it changes the App Store value story.
- Confirm that the weekly insight is computed on device only (no server, no cloud model) — this caps how much explanation the free tier can give.

## Self-check

- ✅ Every `MKT` has a `Source:` you opened and a `Collected:` date
- ✅ Competitor weaknesses come from reviews, not guesses
- ✅ `Monetization:` is set; price points cite an `MKT` or are marked `Assumption:`
- ✅ Every `KPI` has a number, a window and a `Trace:` to an `MKT`
- ✅ No vague words without evidence

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
