---
spec: 01-prd
version: 0.1
status: approved
market: skipped
targets: iphone, widget
built_from: []
updated: 2026-10-19
---

# PRD · Moodtracker (working title)

## 1. Overview

- Idea: A mood tracker for people who have already quit a mood tracker. One tap on the Lock Screen records how the day feels; once a week the app answers, in one plain sentence, what moved the mood — with the days behind it.
- Problem: People aged 18–35 who want to understand their emotions start a tracker, turn it into homework (notes, tags, streaks), and stop within weeks. What they wanted was a moment of reflection, not a journaling project.
- Main user: PER-01
- Core differentiator: A check-in costs one tap and never asks for a note or a tag first; the paid value is interpretation (weekly Mood Letter and impact insights), not the act of recording. No account, no generative AI, and the free tier never charges for logging.
- Constraints: 1 developer, 4–6 months to MVP; freemium subscription (StoreKit 2); no backend (SwiftData + CloudKit private database); iOS 17+; English-only UI at launch; iPhone + widgets (including Live Activities).

Assumption: annual $34.99 with a 7-day trial and monthly $5.99 are acceptable to this audience; only the first 60 days of conversion data can confirm it.
Assumption: 1 developer, 4–6 months, no paid acquisition, no backend or account system.
Assumption: an English-only UI at launch is acceptable for a global audience.

## 2. Target platforms

### iPhone (base target)

- Job for the user: record a feeling in a moment of friction (after a meeting, on the bus, in bed), then see the week and read one plain-language interpretation.
- Features: F-01, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-11, F-12, F-13, F-14

### Widget (optional target)

- Job for the user: log a mood without opening the app, and see today's state and streak at a glance on the Home Screen and Lock Screen. In the evening, a Live Activity offers the same five moods when the day has no check-in yet.
- Features: F-02
- Platform limits that shape scope: interactive widgets write through an AppIntent, so a widget check-in must complete in well under a second with no network; widget timelines have a limited refresh budget, so today's state is refreshed on write and on a small number of scheduled reloads, never by polling; a Live Activity can stay active for up to 8 hours and remain on the Lock Screen for up to 12 hours, so it starts in the evening and ends at the first check-in; widgets cannot present a keyboard, so a quick entry records the mood only.

## 3. Personas

### PER-01 · The repeat quitter
Status: active

- Context: 27, designer in a mid-size city, lives alone, phone always within reach. Has installed Daylio, How We Feel and Finch in the past two years; each lasted two to three weeks.
- Goal: understand why some weeks collapse without turning her life into a data-entry project.
- Pain: every app became homework — required tags, notes, streaks that punished a missed day. She deleted the apps rather than face the guilt.
- Moment of use: 11 pm, in bed, phone face-up, feeling flat and unwilling to write a sentence. Wants to record it and close the phone.

### PER-02 · The pattern seeker
Status: active

- Context: 31, backend engineer, keeps a spreadsheet of sleep and workouts, reads the weekly review on Sunday morning with coffee.
- Goal: know which behaviours actually move his mood, not just how the line went up and down.
- Pain: charts show the shape of the week but not the cause; correlation screens in other apps either hide behind a paywall or present noise as insight.
- Moment of use: Sunday, 9 am, at the kitchen table, reviewing the previous week and deciding what to change.

### PER-03 · The privacy-first self-tracker
Status: active

- Context: 24, postgraduate student, shares a phone passcode with a partner, refuses to create accounts for wellbeing apps, distrusts AI features with personal data.
- Goal: keep an honest record that syncs to her own devices and survives a phone replacement, without a company holding her emotional history.
- Pain: local-only apps lose data when the phone changes; cloud apps demand an account and a privacy policy she does not trust.
- Moment of use: on the bus, phone locked in her hand, one quick tap before the next stop.

## 4. Features

| ID | Feature | Priority | Release | Target | RICE |
|---|---|---|---|---|---|
| F-01 | One-tap check-in | Must | MVP | iphone | 16.0 |
| F-02 | Lock Screen and Home Screen widgets + evening Live Activity | Must | MVP | widget | 5.3 |
| F-03 | Optional check-in detail | Must | MVP | iphone | 3.7 |
| F-04 | Today, 7-day timeline, gentle streak | Must | MVP | iphone | 7.2 |
| F-05 | Weekly Mood Letter | Must | MVP | iphone | 3.6 |
| F-06 | Private iCloud sync + Face ID lock | Must | MVP | iphone | 6.4 |
| F-07 | Premium subscription and paywall | Must | MVP | iphone | 5.0 |
| F-08 | Daily reminder | Must | MVP | iphone | 6.4 |
| F-09 | Year in Pixels | Should | v1.1 | iphone | 2.4 |
| F-10 | Apple Health integration | Should | v1.1 | iphone | 1.3 |
| F-11 | Export CSV / PDF | Should | v1.1 | iphone | 1.2 |
| F-12 | Siri and Action Button check-in | Could | v1.2 | iphone | 1.6 |
| F-13 | Themes and alternate app icons | Could | v1.2 | iphone | 0.5 |
| F-14 | Adaptive reminder time | Could | v1.2 | iphone | 0.8 |
| F-15 | AI insights or chat coach | Won't | none | iphone | 1.0 |
| F-16 | Social feed or friends | Won't | none | iphone | 0.5 |
| F-17 | Android app | Won't | none | iphone | 0.2 |
| F-18 | Ads | Won't | none | iphone | 2.5 |

### F-01 · One-tap check-in
Trace: PER-01, PER-03
Priority: Must
Release: MVP
Status: active

- User value: a mood is recorded the moment the user taps one of five values; the entry is saved before any note, activity or emotion is asked for. From app open to saved entry: one tap.
- Difference from competitors: Daylio's flow asks for a mood, then an activities screen, then save; How We Feel requires a "what's contributing" step. We commit the entry on the first tap and make everything else optional afterwards.
- RICE: Reach 10 · Impact 3 · Confidence 80% · Effort 1.5 person-weeks → 16.0

### F-02 · Lock Screen and Home Screen widgets + evening Live Activity
Trace: PER-01, PER-03
Priority: Must
Release: MVP
Target: widget
Status: active

- User value: the five moods sit on the Lock Screen; a tap writes the entry without launching the app. An evening Live Activity offers the same five moods when the day has no check-in yet, and disappears after the check-in.
- Difference from competitors: Daylio's October 2026 widget is a calendar and entry shortcut; ours puts the five mood values on the Lock Screen and writes in place. The Live Activity is a time-boxed prompt, not an always-on banner.
- RICE: Reach 10 · Impact 2 · Confidence 80% · Effort 3 person-weeks → 5.3

### F-03 · Optional check-in detail
Trace: PER-01, PER-02
Priority: Must
Release: MVP
Status: active

- User value: after a quick check-in the user may add a note, activity tags and a more precise emotion word; every field is optional and lives on one screen reachable from the entry.
- Difference from competitors: How We Feel requires the contributing factor; Bearable's depth arrives as a long form. Here detail is an offer after the entry already exists, never a gate in front of it.
- RICE: Reach 7 · Impact 1 · Confidence 80% · Effort 1.5 person-weeks → 3.7

### F-04 · Today, 7-day timeline, gentle streak
Trace: PER-01
Priority: Must
Release: MVP
Status: active

- User value: the home screen shows today's check-ins and the last seven days as one readable strip; a streak counts days with a check-in and tolerates up to two missed days per month without resetting.
- Difference from competitors: Moodnotes' free tier is a demo and Daylio caps free history and reminders; seven days of history and a forgiving streak are free here. A missed day never shows a broken chain.
- RICE: Reach 9 · Impact 2 · Confidence 80% · Effort 2 person-weeks → 7.2

### F-05 · Weekly Mood Letter
Trace: PER-02
Priority: Must
Release: MVP
Status: active

- User value: once a week the app produces one plain-language letter: the strongest pattern in the week, one sentence of evidence, the three days behind it, and one small experiment for next week. The first letter is free; later letters are Premium.
- Difference from competitors: Daylio and Bearable show charts and correlation tables; MoodKit ranks activities. The letter is a narrative answer ("your best days followed a walk; your worst followed under six hours of sleep") with the days attached, and it refuses to make a claim below the minimum sample.
- RICE: Reach 9 · Impact 2 · Confidence 50% · Effort 2.5 person-weeks → 3.6

### F-06 · Private iCloud sync + Face ID lock
Trace: PER-03
Priority: Must
Release: MVP
Status: active

- User value: entries sync automatically through the user's private iCloud database, with no account and no company server; Face ID hides the app content from someone holding the unlocked phone.
- Difference from competitors: Daylio documents no automatic sync and charges for PIN lock on iOS; here sync is automatic and free, and Face ID is a UI gate rather than a data-ownership requirement.
- RICE: Reach 10 · Impact 2 · Confidence 80% · Effort 2.5 person-weeks → 6.4

### F-07 · Premium subscription and paywall
Trace: PER-01, PER-02
Priority: Must
Release: MVP
Status: active

- User value: the free tier keeps unlimited check-ins, one Home Screen widget and seven days of history; Premium ($34.99/yr with a 7-day trial, or $5.99/mo) adds full history, Lock Screen widgets, the weekly letter after the first one, impact insights and export.
- Difference from competitors: Moodnotes locks the usable product and Finch locks basic tasks; this paywall sells depth and never blocks the act of logging. No countdown timers, no fake discounts, prices shown with the renewal period.
- RICE: Reach 10 · Impact 1 · Confidence 100% · Effort 2 person-weeks → 5.0

### F-08 · Daily reminder
Trace: PER-01
Priority: Must
Release: MVP
Status: active

- User value: one daily reminder at a time the user chooses, free; tapping it opens the check-in sheet directly, and the notification offers a "Log now" action without a full app launch.
- Difference from competitors: Daylio caps reminders on the free tier; here the reminder that builds the habit is free.
- RICE: Reach 8 · Impact 1 · Confidence 80% · Effort 1 person-week → 6.4

### F-09 · Year in Pixels
Trace: PER-02
Priority: Should
Release: v1.1
Status: active

- User value: the year as a grid of 365 mood dots, exportable as an image.
- Difference from competitors: Daylio and MoodKit already ship this; it is parity for retention, not the pitch.
- RICE: Reach 6 · Impact 0.5 · Confidence 80% · Effort 1 person-week → 2.4

### F-10 · Apple Health integration
Trace: PER-02, PER-03
Priority: Should
Release: v1.1
Status: active

- User value: check-ins are written to Health as State of Mind entries, and sleep duration is read to give the weekly letter a second factor; both are opt-in.
- Difference from competitors: How We Feel and MoodKit already offer this; here it feeds the letter rather than a chart, and it stays off until the user turns it on.
- RICE: Reach 5 · Impact 0.5 · Confidence 80% · Effort 1.5 person-weeks → 1.3

### F-11 · Export CSV / PDF
Trace: PER-02
Priority: Should
Release: v1.1
Status: active

- User value: the full history leaves the app as a CSV or a printable PDF, for a therapist or a personal archive.
- Difference from competitors: Daylio charges for PDF export; export here is part of Premium but never a hostage — the free tier can export the seven days it can see.
- RICE: Reach 3 · Impact 0.5 · Confidence 80% · Effort 1 person-week → 1.2

### F-12 · Siri and Action Button check-in
Trace: PER-03
Priority: Could
Release: v1.2
Status: active

- User value: "Hey Siri, log a good mood" or a press of the Action Button opens the five moods.
- Difference from competitors: Daylio added Siri in 2026; parity for the lock-screen-first promise.
- RICE: Reach 4 · Impact 0.5 · Confidence 80% · Effort 1 person-week → 1.6

### F-13 · Themes and alternate app icons
Trace: PER-01
Priority: Could
Release: v1.2
Status: active

- User value: a small set of palettes and icons that make the app feel personal.
- Difference from competitors: Daylio and Finch monetise customisation heavily; here it is a light retention extra, not a revenue pillar.
- RICE: Reach 4 · Impact 0.25 · Confidence 50% · Effort 1 person-week → 0.5

### F-14 · Adaptive reminder time
Trace: PER-01
Priority: Could
Release: v1.2
Status: active

- User value: after seven days the reminder time shifts toward the hour the user usually checks in.
- Difference from competitors: most competitors keep a fixed user-set reminder; this is a small, explainable convenience.
- RICE: Reach 5 · Impact 0.5 · Confidence 50% · Effort 1.5 person-weeks → 0.8

### F-15 · AI insights or chat coach
Trace: PER-02
Priority: Won't
Release: none
Status: active

- User value: none in this version.
- Difference from competitors: Finch and others add AI; users in this category explicitly ask apps not to process emotional data with AI. The weekly letter is deterministic and auditable instead.
- RICE: Reach 6 · Impact 2 · Confidence 50% · Effort 6 person-weeks → 1.0

### F-16 · Social feed or friends
Trace: PER-01
Priority: Won't
Release: none
Status: active

- User value: none in this version.
- Difference from competitors: How We Feel has a friends feature; a social layer contradicts the private-by-default promise and adds moderation cost.
- RICE: Reach 6 · Impact 1 · Confidence 50% · Effort 6 person-weeks → 0.5

### F-17 · Android app
Trace: PER-01
Priority: Won't
Release: none
Status: active

- User value: none in this version.
- Difference from competitors: Daylio, Bearable and Finch are cross-platform; one developer cannot ship and support two platforms within six months.
- RICE: Reach 5 · Impact 1 · Confidence 50% · Effort 12 person-weeks → 0.2

### F-18 · Ads
Trace: PER-03
Priority: Won't
Release: none
Status: active

- User value: none.
- Difference from competitors: ads would require an ad SDK with access to app context, contradicting the no-third-party-data NFR; subscription revenue is the only model.
- RICE: Reach 10 · Impact 0.5 · Confidence 50% · Effort 1 person-week → 2.5

## 5. Non-functional requirements

### NFR-01 · Minimum iOS version
Trace: PER-01, F-02
Status: active

iOS 17.0. Interactive widgets (AppIntent), Live Activities on the Lock Screen and SwiftData all require iOS 17; going lower would remove the widget check-in, which is the core interaction.

### NFR-02 · Storage and sync
Trace: F-06, F-02
Status: active

SwiftData store in an App Group container shared with the widget extension; CloudKit private database for sync, no account and no server operated by the developer. Each entry carries `updatedAt`; conflicts resolve last-write-wins per entry. The app is offline-first: a check-in saves locally and syncs when the network returns.

### NFR-03 · Lock-state data protection
Trace: F-02, F-06
Status: active

The shared App Group store uses `.completeUntilFirstUserAuthentication`, so after the first unlock of the day the widget can read and write while the device is locked. While locked: Home Screen and Lock Screen widgets can display today's mood value and streak count and can write one mood-only check-in; the Live Activity can write one mood-only check-in; neither can read or display note text, activity tags or the weekly letter. Notes and letter text are only rendered inside the main app. Face ID is a UI gate on app content, not the encryption boundary of the store.

### NFR-04 · Privacy of mood data
Trace: PER-03, F-06
Status: active

No account, no developer server, no third-party analytics SDK. Mood, notes and activity tags never leave the device except through the user's own private CloudKit database. App Store privacy label: Data Not Collected. Crash reporting is opt-in and strips entry content. The weekly letter is computed on device; no mood data is sent to an AI service.

### NFR-05 · Accessibility
Trace: PER-01
Status: active

Full Dynamic Type support through AX5 without truncating the five mood labels; VoiceOver labels state the value and position ("Log mood: Good, 4 of 5"); the five moods are distinguishable by shape/emoji and label, never by colour alone; contrast at least 4.5:1 for text; Reduce Motion respected for the Letter and timeline transitions; interactive widget targets at least 44×44 pt.

### NFR-06 · Performance and reliability
Trace: PER-01, F-01
Status: active

Cold launch ≤1.5 s on iPhone 12; mood save ≤100 ms from tap to persisted entry; widget write ≤50 ms; core check-in works with no network; crash-free sessions ≥99.5%; a restore test (backup, erase, reinstall, sync) passes before every release.

## 6. Release plan

| Release | Features | Targets | Exit criteria |
|---|---|---|---|
| MVP | F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-08 | iphone, widget | Fresh install to saved first check-in in ≤10 s and one tap; a Lock Screen widget writes a check-in while the device is locked; airplane-mode check-in survives and syncs later; both SKUs load with correct local prices and a 7-day trial; restore on a second device reproduces the entries; VoiceOver completes a check-in; the first Mood Letter renders with a sample-size guard |
| v1.1 | F-09, F-10, F-11 | iphone, widget | Year in Pixels exports as an image; Health write and sleep read are opt-in and reversible; CSV opens in Numbers and PDF prints without clipped text |
| v1.2 | F-12, F-13, F-14 | iphone, widget | Siri logs a mood with the app closed; an alternate icon switches without losing state; the adaptive reminder stays within the user's chosen window |

## 7. Out of scope

- Generative AI insights or a chat coach — cost, health-claim risk, and users in this category explicitly distrust AI with emotional data (F-15).
- Social feed, friends, shared journals — contradicts private-by-default and adds moderation cost (F-16).
- Therapy marketplace, professional accounts or clinical reports — regulatory surface a solo developer cannot support.
- Android, web and an account system — one developer, six months, and accounts would break the no-server promise.
- Ads — requires third-party SDK access to app context (F-18).
- Medical screening, diagnosis or crisis intervention — the app links to professional resources but makes no clinical claim.

## 8. Value vocabulary

| Scale | Used by | Values in order (word — one plain line) | Stored value | No value / skipped | Count |
|---|---|---|---|---|---|
| Mood | F-01, F-02, F-03, F-04, F-05 | Rough — "heavy and tight; everything costs effort" · Low — "flat and dim; nothing lifts me" · Even — "nothing pulled me either way" · Good — "steady and light; the day went okay" · Bright — "open and energised; glad to be here" | 1 · 2 · 3 · 4 · 5 | No entry is stored when the user skips; the day shows "No check-in", is excluded from averages and never breaks the streak. A quick widget tap always records a mood and stores `source=widget`, `note=null`, `activities=[]`; it is shown as a normal entry with no marker. | 5 |

## Open questions

- App name and App Store name: "Moodtracker" is a working title; the brand is still open.
- Should the first Mood Letter be free forever, or only the first one?
- Does the user want Vietnamese in the MVP, or is English-only acceptable at launch?

## Self-check

- ✅ `targets:` starts with `iphone`; each optional target has a subsection, a feature and an NFR
- ✅ `market:` matches whether `00-market.md` exists
- ✅ Every `PER` and `F` has a valid `Trace:`
- ✅ Every `F` has `Priority:`, `Release:` and a concrete difference; every Must ships in `MVP`
- ✅ At most 8 `Must`, or the user agreed to more
- ✅ NFRs cover minimum iOS, storage, privacy, accessibility; lock-state data protection stated per surface when widget/extension/watch targets exist
- ✅ `## 8. Value vocabulary` defines every scale once; every example uses data the same release collects
- ✅ The release plan lists every non-Won't feature exactly once
- ✅ Every assumption is an `Assumption:` line (at most 3)
- ✅ No vague words without evidence

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-19 | First draft: 3 personas, 18 features (8 Must), 6 NFRs, 3 releases, mood vocabulary | — |
