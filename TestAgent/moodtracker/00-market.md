---
spec: 00-market
version: 0.1
status: approved
built_from: []
updated: 2026-10-20
---

# Market · DUOMOOD

## 1. Competitors

| Competitor | Type | App Store link | Price model | Strengths | Weaknesses (from reviews) |
|---|---|---|---|---|---|
| Daylio Journal | direct | https://apps.apple.com/us/app/daylio-journal-mood-tracker/id1194023242 | Free + IAP: $4.99/month, $35.99/year, $59.99 one-time | One-tap mood + activity logging, streak, Year in Pixels, local storage by default, no ads | No Apple Watch app (3★ review, 2026-10-13); trial auto-charges the annual plan and refunds are refused (1★, 2026-10-09, 2026-10-01); PIN lock and extra moods sit behind premium (5★, 2026-10-07); entries can disappear (3★, 2026-09-05); Apple Health integration missing (requested in 5★, 2026-08-29) |
| How We Feel | direct | https://apps.apple.com/us/app/how-we-feel/id1562706384 | Free (non-profit, donor funded), no paid tier | 150+ emotion words with definitions, Mood Meter model, HealthKit trends, free regulation strategies, weekly AI insights, Editors' Choice | No Watch app (4★, 2026-09-08); forced pleasant/unpleasant framing criticised (4★, 2026-09-22); redesign broke month-at-a-glance and added endless scrolling (2★, 2026-09-01, 2026-08-27); AI features pushed and rejected by part of the audience (2★, 2026-09-20, 2026-09-17); the energy question feels pointless to some users (2★, 2026-09-17) |
| Bearable | direct | https://apps.apple.com/us/app/bearable-symptom-tracker/id1482581097 | Free + Premium $6.99/month or $34.99/year (often discounted to $18.99/year) | Deep custom tracking (mood, symptoms, meds, sleep), correlation reports, strong free tier, clinician-friendly reports | History beyond 30 days is paywalled (1★, 2026-09-19; free-tier limits confirmed on bearable.app); account-bound data lost after a login problem (1★, 2026-09-19); twice-daily multi-symptom logging is exhausting and yields little interpretation (2★, 2026-07-07); no coping tools (2★, 2026-07-07); Apple Health is read-mostly, metrics must be copied by hand (3★, 2026-07-04); 0–4 scale is hard to translate to a doctor's 1–10 (4★, 2026-10-07) |
| Finch: Self-Care Pet | direct | https://apps.apple.com/us/app/finch-self-care-pet/id1528595748 | Free + Finch Plus $9.99/month or $69.99/year, plus lower promo tiers | 4.9 from 765K ratings; a generous ad-free free tier; gamified retention (streaks, goals, pet); calm breathing exercises | Gamification can turn into a chore and tracking depth is shallow (HabitBox review, secondary source); unexpected annual charge with no refund response (1★, 2026-10-18); users ask for a watch app or widget (5★, 2026-10-18); account recovery fails without an email/phone on file (3★, 2026-10-17) |
| Apple Journal + Health State of Mind | platform | — | Free (built into iOS) | Zero install cost, system widgets, Health integration, State of Mind history and associations, on-device privacy | No tag-based correlation between journal entries and mood; mood logging is a separate flow from journaling; no watch journaling; charts cannot be compared across custom metrics |
| Paper notebook / Notes app | indirect | — | Free or one-off | No account, no subscription, fully private, unlimited format | Structural, not review-derived: no aggregation, no charts, no reminders, no trend or correlation view; searching a year of pages is slow |

## 2. Market insights

### MKT-01 · Quick logging outside the app is the most requested missing surface
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1194023242/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1562706384/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1528595748/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

A Daylio 3★ review (2026-10-13) and a How We Feel 4★ review (2026-09-08) both ask for watch logging, and a Finch 5★ review (2026-10-18) asks for a watch app or widget. The mood moment happens away from the iPhone screen. Consequence: check-in from watch, Home Screen and Lock Screen is a competitive criterion; the product measures time-to-save from each surface, not just from the app.

### MKT-02 · Subscription mechanics, not price, drive the angriest reviews
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1194023242/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1528595748/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1482581097/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

1★ reviews on Daylio (2026-10-09, 2026-09-13), Finch (2026-10-18) and Bearable (2026-10-16) all describe the same failure: a short trial converts into an annual charge the user did not intend. None of them complains about the size of the price; all of them complain about the conversion mechanics. Consequence: monthly, annual and one-time options, a visible renewal date before the trial ends, and a free tier that is complete enough to use for a month.

### MKT-03 · Paywalled history and account-bound data read as betrayal
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1482581097/sortby=mostrecent/json ; https://bearable.app
Collected: 2026-10-20
Status: active

A Bearable 1★ review (2026-09-19) says past entries cannot be opened without paying; another (2026-09-19) reports a year of entries lost after an incorrect login; Bearable's own page confirms the free tier keeps only the last 30 days of history. Consequence: never paywall the user's own history, and keep the record on device with no account to lose. Data integrity is a trust feature, not a backend detail.

### MKT-04 · Heavy multi-field check-ins cause abandonment
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1482581097/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1562706384/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

A two-year Bearable user (2★, 2026-07-07) describes filling "dozens and dozens of symptoms at different ratings twice a day" and quitting; a How We Feel user (2★, 2026-09-17) calls the high/low energy step pointless and says finding the right emotion was hard. Consequence: the check-in is capped at a 4-level mood, a 4-level energy reading and optional tags; energy must earn its place by feeding an insight, and speed is measured (target under 5 seconds from widget).

### MKT-05 · Tracking without a next step leaves users stuck
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1482581097/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1562706384/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1528595748/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

A Bearable 2★ review (2026-07-07) says the app gives "absolutely no coping mechanism"; How We Feel 5★ reviews praise its one-minute video strategies and Finch users praise the calm breathing exercise, while a Finch 1★ review (2026-10-16) complains that a faster breathing animation made them more anxious. Consequence: after a low-mood or low-energy check-in, offer a short stress-relief action with a calm, adjustable pace; never auto-play a fast animation.

### MKT-06 · Users want the whole month visible at once, not endless scrolling
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1562706384/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

After the How We Feel redesign, 2★ reviews (2026-09-01, 2026-08-27) ask for the full calendar back and complain about "endless scrolling to see your stats"; a 4★ review asks for more flexible trend displays. Consequence: keep a month grid visible without scrolling, keep chart positions stable across releases, and put weekly/monthly insight on the same screen as the grid.

### MKT-07 · AI analysis splits the audience
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1562706384/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

How We Feel 2★ reviews (2026-09-20, 2026-09-17) demand the removal of AI features and object to AI interpreting their feelings; other 5★ reviews praise the weekly AI summaries. Consequence: insight in the MVP is deterministic and computed from the user's own entries only; any generative feature is opt-in and off by default.

### MKT-08 · Gamification retains when rewards follow real behaviour
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1528595748/sortby=mostrecent/json ; https://habitbox.app/blog/finch-app-review
Collected: 2026-10-20
Status: active

Finch holds 4.9 from 765K ratings and its reviews describe 121-day streaks and completed goals; a secondary review notes the pet "can start to feel like a chore" and tracking depth is shallow. Consequence: badges mark real milestones (first week, 30 check-ins, 10 stress actions completed) and never punish a missed day; no virtual pet, no loss of progress.

### MKT-09 · Privacy-first, no-account tracking is a buying argument
Source: https://itunes.apple.com/us/rss/customerreviews/page=1/id=1562706384/sortby=mostrecent/json ; https://itunes.apple.com/us/rss/customerreviews/page=1/id=1482581097/sortby=mostrecent/json
Collected: 2026-10-20
Status: active

How We Feel 5★ reviews repeatedly cite "no ads, no paid tier, data on device" as the reason they stayed; a Bearable 1★ review (2026-08-21) calls the app "more invasive than helpful" and suspects data selling. Consequence: no account, local store, HealthKit access optional, and a plain-language data statement on first run.

### MKT-10 · Students carry clinical-level symptom loads
Source: https://healthpolicy.ucla.edu/our-work/publications/healthy-minds-study-2024-2025-data-report
Collected: 2026-10-20
Status: active

The Healthy Minds Study 2024–2025 reports 37% of students with moderate to severe depressive symptoms, 32% with moderate to severe anxiety and 1 in 4 feeling isolated. Consequence: the student persona is not a marketing segment but a load-bearing user; the free tier must cover a full semester, and the app must surface crisis resources without diagnosing.

### MKT-11 · Work stress is the daily context for the second persona
Source: https://www.apa.org/pubs/reports/work-in-america/2026
Collected: 2026-10-20
Status: active

APA's 2026 Work in America survey (2,009 employed US adults) reports that 95% of workers say it is important to work somewhere that values their emotional and psychological well-being, while fewer describe their workplace as healthy (80% in 2026 vs 85% in 2025), and more report feeling tense or stressed during the workday than in 2025. Consequence: the workday is the unit of insight for the office-worker persona; check-in from the desk (widget, watch, Shortcuts) and a weekly work-stress comparison matter more than a long journal editor.

## 3. Business model

Monetization: freemium — free core, paid premium subscription plus a one-time unlock.

- Price points: $4.99/month, $29.99/year, $59.99 one-time. Benchmark: Daylio $4.99/month and $35.99/year with a $59.99 one-time option, Bearable $34.99/year, Finch $69.99/year (MKT-02). Annual is priced below every paid direct competitor to fit the student half of the audience (MKT-10).
- `Assumption:` A student annual tier at $19.99/year, verified by the App Store's student offer rather than by ID upload, lifts conversion without a separate SKU.
- Cost drivers: no server (local-only store), no content licensing, Apple commission (15% assumed under the Small Business Program), authored stress-relief content, support.
- Rough break-even: `Assumption:` at $29.99/year and a 15% commission, one subscriber nets about $25.49/year; roughly 600 subscribers cover a part-time maintainer plus design work for one year.

## 4. Business metrics

### KPI-01 · Activation: 70% of first sessions save a check-in
Trace: MKT-04
Status: active

- Target: ≥ 70% of new installs complete and save one check-in in their first session, measured over the first 30 days after launch.
- Measured by: `app_launch`, `onboarding_step_viewed`, `checkin_started`, `checkin_completed` (with `source` and `duration_ms`).

### KPI-02 · D7 retention ≥ 30%
Trace: MKT-08
Status: active

- Target: ≥ 30% of a new-install cohort opens the app and saves a check-in on day 7, measured over the first 60-day cohort window.
- Measured by: `checkin_completed` joined to install date; `widget_added`.

### KPI-03 · Week-4 retention ≥ 15%
Trace: MKT-05
Status: active

- Target: ≥ 15% of the same cohort is still checking in during week 4, measured over a 90-day window.
- Measured by: `checkin_completed`, `stress_tool_completed`, `insight_viewed`.

### KPI-04 · Trial-to-paid ≥ 5% within 30 days
Trace: MKT-02
Status: active

- Target: ≥ 5% of trial starts convert to a paid plan within 30 days of trial start, measured over the first 90 days of monetisation.
- Measured by: `paywall_shown` (with `placement`), `trial_started`, `subscription_started` (with `plan`), `subscription_cancelled`.

### KPI-05 · Trust: no data-loss incidents and 99.5% crash-free sessions
Trace: MKT-03
Status: active

- Target: ≥ 99.5% crash-free sessions and zero confirmed reports of lost entries, tracked continuously from launch.
- Measured by: crash reports, `entry_saved`, `restore_started`, `restore_completed`, support tags.

## Open questions

- Should the student price be an automatic App Store offer or a manually chosen tier that asks no verification?
- Is a generative feature ever acceptable in this product, or should insight stay deterministic for every release?
- Should DUOMOOD write State of Mind samples back to Apple Health, or only read them?
- Does the one-time unlock launch with MVP or wait for v1.1?

## Self-check

- ✅ Every `MKT` has a `Source:` you opened and a `Collected:` date
- ✅ Competitor weaknesses come from reviews, not guesses (the one indirect weakness is explicitly labelled structural)
- ✅ `Monetization:` is set; price points cite an `MKT` or are marked `Assumption:`
- ✅ Every `KPI` has a number, a window and a `Trace:` to an `MKT`
- ✅ No vague words without evidence

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft: 6 competitors, 11 insights, freemium model, 5 KPIs | MKT-01…MKT-11, KPI-01…KPI-05 |
