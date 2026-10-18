---
spec: 01-prd
version: 0.1
status: approved
market: researched
targets: iphone, widget, watch, extension:intents
built_from:
  - 00-market@0.1
updated: 2026-10-18
---

# PRD · MoodTracker

## 1. Overview

- Idea: MoodTracker is an iPhone mood and energy tracker where a check-in costs a few taps and the app answers the user's real question — what is pulling my mood down — from the user's own data, on the device.
- Problem: people who want to understand their emotional pattern stop logging because the entry is a daily chore (MKT-01), and the apps that keep the entry cheap hand back charts the user cannot read (MKT-02, MKT-05).
- Main user: two primary personas — `PER-01` (the daily logger) and `PER-02` (the stressed professional). Serving both equally was the user's decision of 2026-10-18, and the MVP does it with one check-in flow rather than two modes.
  `Assumption:` one shared flow can serve both without a mode switch; the first beta pass has to confirm it.
- Core differentiator: the interpretation is not the paywall. The free tier still answers — a weekly summary naming one likely driver in plain words (MKT-02, MKT-03) — while premium sells speed away from the phone (widget, Live Activity, Siri/Shortcuts, Apple Watch) and depth (full history, every driver, monthly report, exports) per the paid boundary approved in `00-market` §3.
- Constraints: no backend — CloudKit private database plus one App Group; the summary is computed by on-device statistics, with no cloud model and no AI API; freemium subscription at $29.99/year or $3.99/month (benchmarked in `00-market` §3 against MKT-03 and MKT-08); iPhone is the base target plus widget, Apple Watch (premium) and a Siri/Shortcuts extension; minimum iOS in NFR-01.

## 2. Target platforms

### iPhone (base target)

- Job for the user: record how the day felt and what it held in a few taps, then read back the last weeks and the one driver behind them.
- Features: F-01, F-02, F-03, F-04, F-05, F-07 (free tier), F-08, F-10, F-11, F-12.
- Limits that shape scope: with no server, history search runs against the local store; the weekly summary has to degrade honestly when there are only a few entries (F-03).

### Widget — Home Screen, Lock Screen, Live Activity

- Job for the user: check in without opening the app — a Lock Screen widget that records a mood, a Home Screen widget showing the last check-in and the energy still missing today, and a Live Activity during the evening reminder window that records with one tap.
- Features: F-06.
- Platform limits that shape scope: widget timelines are refresh-budgeted (no continuous updates), so every surface renders the last stored state and refreshes on app or background writes instead of polling; a widget tap has to complete inside the interactive-intent budget, which rules out free text and leaves picking from the existing tag list.
- Premium only, per the paid boundary in `00-market` §3.

### Apple Watch (premium)

- Job for the user: check in from the wrist when the phone is charging or in a bag; a complication and a Smart Stack entry show whether the day already has an entry.
- Features: F-09.
- Platform limits that shape scope: short sessions and no comfortable long-text entry, so the watch check-in covers mood, energy and existing tags only; the watch app runs standalone and syncs when the phone is back; entitlement is evaluated on the watch itself (NFR-09).

### App extension — intents (Siri, Shortcuts, Control Center)

- Job for the user: log a mood with one sentence or one Control Center control — "log my mood in MoodTracker" — without the app UI.
- Features: F-06.
- Platform limits that shape scope: the intent must finish inside the extension's memory and time budget without launching the app, so it exposes a fixed set of intents (log mood, log energy, read the last entry) and no browsing of history.

## 3. Personas

### PER-01 · Linh, 26 — the daily logger
Trace: MKT-01, MKT-02
Status: active

- Context: 26, lives alone in a city, desk job, has installed two mood apps before and dropped both inside a month; she wants a record of her feelings that does not feel like homework.
- Goal: see what moves her mood over weeks without writing an essay every day.
- Pain: logging asks for a decision and a paragraph; a week in, the charts show a line she cannot read; a broken streak reads as failure.
- Moment of use: on the sofa around 22:00, phone in one hand, the day still in her head — tired, slightly guilty about a low day; and a second, shorter moment in the metro in the morning — flat, wanting the morning mood on record too (MKT-05).

### PER-02 · Duc, 34 — the stressed professional
Trace: MKT-01, MKT-04
Status: active

- Context: 34, team lead, two flights a month, sees a therapist twice a month; he tried Bearable for the depth and stopped because logging a full day took too long.
- Goal: find out whether sleep, workload and exercise move his mood, and bring something concrete to a session.
- Pain: check-ins die in busy weeks — exactly the weeks he needs the data — and the export he can hand over is a CSV nobody reads.
- Moment of use: between two meetings at his desk, tense, 20 seconds available, phone face-up; on Sunday evening reviewing the week; and on the morning of a therapy session, wanting a summary to show (MKT-04).

## 4. Features

| ID | Feature | Priority | Release | Target | RICE |
|---|---|---|---|---|---|
| F-01 | Mood and energy check-in in a few taps | Must | MVP | iphone | 15.0 |
| F-02 | Context tags and a short note | Must | MVP | iphone | 7.2 |
| F-03 | Weekly on-device insight naming one likely driver | Must | MVP | iphone | 6.4 |
| F-04 | Several check-ins a day: trend line and entry feed | Must | MVP | iphone | 8.0 |
| F-05 | Evening reminder and a one-tap rough day | Must | MVP | iphone | 9.6 |
| F-06 | Check in without opening the app (widget, Live Activity, Siri/Shortcuts) | Must | MVP | iphone, widget, extension:intents | 5.6 |
| F-07 | Premium upgrade, restore, and a free tier that still answers | Must | MVP | iphone | 10.0 |
| F-08 | HealthKit state-of-mind read and write | Should | v1.1 | iphone | 3.2 |
| F-09 | Apple Watch check-in with complication | Should | v1.1 | watch | 2.7 |
| F-10 | Export and a therapist-readable summary | Should | v1.1 | iphone | 3.2 |
| F-11 | Face ID app lock | Could | v1.2 | iphone | 4.0 |
| F-12 | Monthly report | Could | v1.2 | iphone | 2.4 |
| F-13 | Friends and mood sharing | Won't | none | iphone | — |
| F-14 | AI coach or chat | Won't | none | iphone | — |

### F-01 · Mood and energy check-in in a few taps
Trace: MKT-01, MKT-07, PER-01
Priority: Must
Release: MVP
KPI: KPI-01, KPI-02
Status: active

- User value: the whole day can be recorded on one screen — pick a mood, pick an energy level, save. Every mood option carries one short plain-language line so the user who cannot name the feeling still finds their word (MKT-07).
- Difference from competitors: Daylio takes two taps for mood only and leaves energy out of the entry (its free tier is mood plus activities); Bearable tracks energy but inside a long customisable list that reviews describe as overwhelming. MoodTracker puts mood and energy on one screen, saves in one action, and writes both into the same record the insight later reads.
- Tier: free.
- RICE: Reach 10 · Impact 3 · Confidence 100% · Effort 2 weeks → 15.0.

### F-02 · Context tags and a short note
Trace: MKT-02, PER-02
Priority: Must
Release: MVP
Status: active

- User value: a few taps of context — sleep, work, exercise, people, food — is what makes the weekly insight possible at all; the note stays optional so a check-in never depends on writing.
- Difference from competitors: Daylio's activity icons are a record, not an input to a stated cause; Bearable builds correlation but charges for the reports that read it. Here the tag set exists because F-03 names one tag as the driver, and the first ten tags are free.
- Tier: free up to ten tags; custom and unlimited tags are premium.
- RICE: Reach 9 · Impact 2 · Confidence 80% · Effort 2 weeks → 7.2.

### F-03 · Weekly on-device insight naming one likely driver
Trace: MKT-02, MKT-03
Priority: Must
Release: MVP
KPI: KPI-03
Status: active

- User value: one sentence per week, computed on the phone, that names the tag most associated with the user's better or worse check-ins, plus the count behind it ("your best days were the 4 days you logged sleep over 7h"). With too few entries it says so instead of inventing a pattern.
- Difference from competitors: Daylio and Bearable keep correlation inside premium (MKT-03) and leave the reading to the user; How We Feel explains emotion words but not the user's own pattern. MoodTracker states one cause in words, and the free tier gets it — only the number of drivers and the history depth are paid.
- `Assumption:` two weeks of entries are enough for the on-device statistics to name a driver at the confidence used here; if the beta disproves it, F-03 falls back to an explicit "not enough entries yet" state.
- Tier: free tier sees one driver per week; premium sees every driver and the full history.
- RICE: Reach 8 · Impact 3 · Confidence 80% · Effort 3 weeks → 6.4.

### F-04 · Several check-ins a day: trend line and entry feed
Trace: MKT-05, PER-01
Priority: Must
Release: MVP
Status: active

- User value: mood that moves during the day is captured, and the history view leads with a trend line and the feed of entries — the two review shapes the study participants actually wanted (MKT-05) — so an average never hides a bad week.
- Difference from competitors: Daylio's signature view is a year grid of one mood per day and it cannot stack two variables (a repeated user request in its reviews); the aggregated calendar and pie shapes were the ones the study participants rejected. MoodTracker shows the line plus the entries themselves.
- Tier: free shows the last 90 days; full history is premium.
- RICE: Reach 8 · Impact 2 · Confidence 100% · Effort 2 weeks → 8.0.

### F-05 · Evening reminder and a one-tap rough day
Trace: MKT-06, MKT-01
Priority: Must
Release: MVP
KPI: KPI-02
Status: active

- User value: one reminder at the user's own hour, with actions that record a mood straight from the notification, and a "rough day" action that needs no mood decision and no note at all — because six of the study's 22 participants avoided recording bad moods, which quietly corrupts the record (MKT-06).
- Difference from competitors: Daylio's streak is the reason people log and also the reason a bad day costs something; MoodTracker keeps continuity visible (days with an entry) without a counter that can break, and never asks for an explanation of a low entry.
- Tier: free.
- RICE: Reach 9 · Impact 2 · Confidence 80% · Effort 1.5 weeks → 9.6.

### F-06 · Check in without opening the app (widget, Live Activity, Siri/Shortcuts)
Trace: MKT-01, PER-02
Priority: Must
Release: MVP
Target: iphone, widget, extension:intents
KPI: KPI-02
Status: active

- User value: the check-in happens where the user already is — a Lock Screen widget, a Home Screen widget, an evening Live Activity, or one sentence to Siri / one Control Center control — which is the only way a busy week keeps its data (MKT-01, PER-02).
- Difference from competitors: Daylio and Bearable widgets open the app to a form; How We Feel ships no widget on its store page. Every surface here writes the entry in place, without presenting a form.
- Tier: premium; the free tier keeps the in-app check-in and the notification actions.
- RICE: Reach 7 · Impact 3 · Confidence 80% · Effort 3 weeks → 5.6.

### F-07 · Premium upgrade, restore, and a free tier that still answers
Trace: MKT-03, MKT-08
Priority: Must
Release: MVP
KPI: KPI-04, KPI-06
Status: active

- User value: one honest upgrade screen that says what stays free (check-ins, tags, the weekly driver, 90 days), with a trial, a working restore, and no dark pattern; a downgrade keeps the data and only limits the view.
- Difference from competitors: the category complaint is billing rather than the product (a Bearable review reports paying twice and never receiving the functions; the free tiers elsewhere show raw data without interpretation). Purchase, restore and cancellation paths are tested against a real sandbox account and the free tier keeps F-03.
- Tier: this feature defines the boundary between the two tiers.
- RICE: Reach 10 · Impact 2 · Confidence 100% · Effort 2 weeks → 10.0.

### F-08 · HealthKit state-of-mind read and write
Trace: MKT-09, PER-01
Priority: Should
Release: v1.1
Status: active

- User value: check-ins join the user's existing health record, and sleep and activity already in Health become available as context, so a person who logs state of mind in Health does not keep two separate diaries.
- Difference from competitors: How We Feel reads HealthKit for context but does not write mood into Health; State of Mind itself records valence without tags or activities. Writing state-of-mind samples with our tags attached is a gap neither fills.
- Tier: free.
- RICE: Reach 6 · Impact 1 · Confidence 80% · Effort 1.5 weeks → 3.2.

### F-09 · Apple Watch check-in with complication
Trace: MKT-01, PER-02
Priority: Should
Release: v1.1
Target: watch
Status: active

- User value: mood, energy and existing tags can be logged from the wrist in seconds, and the complication answers "does today already have an entry" at a glance.
- Difference from competitors: Daylio and How We Feel ship no watch check-in on their store pages; State of Mind on the watch records valence only. Ours carries the tags, which is what the insight needs.
- Tier: premium.
- RICE: Reach 5 · Impact 2 · Confidence 80% · Effort 3 weeks → 2.7.

### F-10 · Export and a therapist-readable summary
Trace: MKT-04, PER-02
Priority: Should
Release: v1.1
KPI: KPI-05
Status: active

- User value: a two-page summary of the period — trend, the drivers, the notes — that a person can hand to a therapist, plus a plain CSV for anyone who wants the raw rows (Bearable's reviews praise the export but note it is CSV only, MKT-04).
- Difference from competitors: the export here is the same summary the user reads in the app, so nothing has to be interpreted twice.
- Tier: premium.
- RICE: Reach 4 · Impact 2 · Confidence 80% · Effort 2 weeks → 3.2.

### F-11 · Face ID app lock
Trace: MKT-09, PER-01
Priority: Could
Release: v1.2
Status: active

- User value: opening the app asks for Face ID, so a mood entry is not readable over a shoulder.
- Difference from competitors: Bearable keeps passcode locking in premium; here it is a plain privacy control on local health data rather than an upsell.
- Tier: premium.
- RICE: Reach 5 · Impact 1 · Confidence 80% · Effort 1 week → 4.0.

### F-12 · Monthly report
Trace: MKT-03, PER-02
Priority: Could
Release: v1.2
Status: active

- User value: the same summary as F-03 over a month, with the number of entries behind it, for the person who wants the longer arc.
- Difference from competitors: the depth competitors sell as premium statistics arrives here as sentences, not as more charts.
- Tier: premium.
- RICE: Reach 6 · Impact 1 · Confidence 80% · Effort 2 weeks → 2.4.

### F-13 · Friends and mood sharing
Trace: PER-01
Priority: Won't
Release: none
Status: active

- Why not: How We Feel already owns the shared-check-in niche, and sharing mood pushes the product towards a social feed that the privacy positioning (MKT-09) and the support budget cannot carry in this version.

### F-14 · AI coach or chat
Trace: PER-02, MKT-02
Priority: Won't
Release: none
Status: active

- Why not: the insight is computed on device with no cloud model and no AI API (project constraint), and a coached conversation implies clinical claims the product does not make.

## 5. Non-functional requirements

### NFR-01 · Minimum iOS version
Trace: PER-01, F-06
Status: active

iOS 18.0. Interactive widgets need iOS 17 or later and the Control Center control for the intent target needs iOS 18; iOS 18 also covers SwiftData with CloudKit. `Assumption:` the personas' devices move to a two-version-back floor within the first year.

### NFR-02 · Local-first storage and sync
Trace: F-01, PER-01
Status: active

The whole dataset lives in a local SwiftData store inside the App Group container; sync uses the user's CloudKit private database only. No application server, no third-party analytics or crash SDK with network access, no data leaving the private database.

### NFR-03 · Protection of mood and journal data
Trace: MKT-09, F-01
Status: active

Mood entries, notes and tags are health data (MKT-09). The store is written with the complete data-protection class, the app lock (F-11) gates the UI, HealthKit access (F-08) is read-write scoped to state of mind, sleep and activity, and deletion is available in-app and mirrors to CloudKit. Analytics are first-party events with no cross-app tracking and a visible opt-out switch.

### NFR-04 · Accessibility
Trace: PER-01, PER-02
Status: active

Every screen stays usable at the largest Dynamic Type sizes without clipping the check-in controls; each mood and energy control has a VoiceOver label and value; a mood is never encoded by colour alone (label plus shape); Reduce Motion is honoured; text and controls meet the WCAG AA contrast requirement.

### NFR-05 · Performance
Trace: F-01, MKT-01
Status: active

Cold launch ≤ 1.5 s on an iPhone 12; saving a check-in ≤ 300 ms; widget and complication render ≤ 2 s after a data change; the weekly insight computes in ≤ 1 s for three years of entries in the background; download size ≤ 80 MB.

### NFR-06 · Offline behaviour
Trace: F-01, PER-02
Status: active

A check-in never depends on the network: it is written locally and synced later. Entry-level conflicts resolve last-writer-wins, and the app states when sync is pending instead of blocking the entry.

### NFR-07 · Shared container between app, widget and extension
Trace: F-06
Status: active

One App Group holds the store the app, the widget, the Live Activity and the intents extension all read and write, so a check-in recorded from a widget or from Siri is the same entry the app shows, with no duplicate user-visible record.

### NFR-08 · Budget for the intents extension
Trace: F-06
Status: active

Logging from Siri or a Control Center control completes inside the extension's memory and time budget without launching the app UI, and on failure it offers to open the app rather than losing the entry; the extension never reads more than the tag list and the current day.

### NFR-09 · Apple Watch app
Trace: F-09, PER-02
Status: active

Minimum watchOS 11. The watch app works standalone with no iPhone nearby (check-in offline, sync later), keeps the same App Group model through CloudKit, and evaluates the premium entitlement on the watch so a paying user is not pushed back to the phone.

### NFR-10 · Purchase, restore and entitlement integrity
Trace: F-07, MKT-08
Status: active

StoreKit 2 with the entitlement cached in the App Group and the CloudKit private database; restore is a first-class action in settings and on the upgrade screen; the free tier limits (90-day history, ten tags, one driver per week, in-app entry only) are enforced in one place so a lapsed subscription never deletes data; no ads and no third-party tracking.

## 6. Release plan

| Release | Features | Targets | Exit criteria |
|---|---|---|---|
| MVP | F-01, F-02, F-03, F-04, F-05, F-06, F-07 | iphone, widget, extension:intents | On a fresh install a tester records mood, energy and two tags in five interactions and finds the entry in the feed; the Lock Screen widget records a mood with one tap and shows it in the app; a Siri sentence logs a mood without opening the app; with ten days of seeded entries the weekly insight names one driver and the free tier shows only that one; purchase, delete and reinstall followed by restore returns the premium surfaces, and a cancelled subscription keeps every entry readable. |
| v1.1 | F-08, F-09, F-10 | iphone, watch | A check-in appears in the Health app as a state-of-mind sample and Health sleep appears as context; the watch logs mood, energy and tags with the phone off and syncs afterwards, and the complication shows whether today has an entry; the exported summary opens as one document a tester would hand to a therapist. |
| v1.2 | F-11, F-12 | iphone | The app asks for Face ID on entry and falls back to the passcode; the monthly report reads as sentences and states the number of entries behind it. |

## 7. Out of scope

- No account, email or password — iCloud identity through CloudKit only. Reason: no backend and the privacy positioning in MKT-09.
- No cloud AI, no chat coach, no generative summary (F-14). Reason: the summary is on-device statistics by decision of 2026-10-18, and a coaching conversation implies clinical claims.
- No social feed or friend mood sharing (F-13). Reason: How We Feel already serves that need, and it is orthogonal to the insight the product is built on.
- No diagnosis, no clinical scale, no medical claim. Reason: the category's own reviews criticise apps that blur journaling with clinical care; this stays a self-tracking tool.
- No dedicated iPad layout, no Android, no web dashboard. Reason: iPhone-first scope with one shared store; iPad runs the iPhone layout.
- No ads and no third-party ad or tracking SDK. Reason: mood data is health data (MKT-09).

## Open questions

- If KPI-02 (≥ 45% of new users with five check-ins in week 1) misses in the beta, should the Lock Screen widget move into the free tier? The paid boundary is currently the one approved in `00-market` §3.
- Both personas are primary, so one onboarding path has to work for a first-timer (PER-01) and for a therapy-goer (PER-02); confirm after the first usability pass.
- If F-08 (HealthKit) proves the stronger differentiator, may the watch (F-09) slip from v1.1 to v1.2?

## Self-check

- ✅ `targets:` starts with `iphone`; each optional target has a subsection, a feature and an NFR
- ✅ `market:` matches whether `00-market.md` exists
- ✅ Every `PER` and `F` has a valid `Trace:`
- ✅ Every `F` has `Priority:`, `Release:` and a concrete difference; every Must ships in `MVP`
- ✅ At most 8 `Must`, or the user agreed to more
- ✅ NFRs cover minimum iOS, storage, privacy, accessibility
- ✅ The release plan lists every non-Won't feature exactly once
- ✅ Every assumption is an `Assumption:` line (at most 3)
- ✅ No vague words without evidence

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-18 | First draft | — |
