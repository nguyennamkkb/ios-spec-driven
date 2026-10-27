---
spec: 01-prd
version: 0.6
status: review
market: researched
targets: iphone, watch, widget, extension:intents, extension:share
built_from:
  - 00-market@0.1
updated: 2026-10-23
---

# PRD · DUOMOOD

## 1. Overview

- Idea: A local-first mood and stress tracker that turns a five-second check-in into a weekly picture of what is draining the user, and offers one concrete action to bring stress down.
- Problem: Students and office workers notice they feel bad but cannot say when it started, what drives it, or what helps. Existing trackers either demand a long daily form or paywall the history that would answer the question (MKT-04, MKT-03).
- Main user: `PER-01` (student) and `PER-02` (office worker); `PER-03` is the lapsed tracker who returns.
- Core differentiator: One check-in records mood, energy and stress in three taps on the iPhone, the watch or the Lock Screen, and the same screen that shows the month also offers a short stress-relief action, with the user's own history never paywalled (MKT-01, MKT-05, MKT-03). Every insight is deterministic and computed from the user's own entries, with no generative analysis (MKT-07).
- Constraints: freemium with two plans — monthly (7-day trial) and a one-time unlock (CR-06); local-only storage with no account and no backend; minimum iOS 18; no delivery deadline agreed; badges reward behaviour and never punish a missed day (MKT-08).

## 2. Target platforms

### iPhone (base target)

- Job for the user: record a check-in, browse the month, compare metrics, read weekly insight, run a stress action, manage the subscription.
- Features: F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-11, F-12, F-13, F-14.

### Watch

- Job for the user: log mood, energy and stress in the moment without reaching for the phone, and run a one-minute breathing action after a tense check-in (MKT-01, MKT-05).
- Features: F-01, F-04.
- Platform limits that shape scope: the watch app is a companion, not a second product — it has no charts beyond a seven-day strip, and a check-in saved on the watch without the iPhone nearby is queued and merged by WatchConnectivity.

### Widget

- Job for the user: log from the Home Screen or Lock Screen in one tap, and see today's state without opening the app (MKT-01).
- Features: F-01, F-11, F-20.
- Platform limits that shape scope: widget timelines refresh on a system budget, so a widget shows the last saved entry rather than a live value; interactive check-in writes immediately through the shared store; Live Activity is limited to a running stress session.

### extension:intents

- Job for the user: start a check-in from Siri, the Action Button or a Shortcut, including automations such as a morning reminder (MKT-01).
- Features: F-10.
- Platform limits that shape scope: intents open the app for the tag step; a mood-only intent completes without launching the app.

### extension:share

- Job for the user: send a photo, link or text from another app into a journal entry with the current mood attached (MKT-04).
- Features: F-13.
- Platform limits that shape scope: the share extension has a tight memory budget, so it imports one item and one note, never a media library.

## 3. Personas

### PER-01 · Linh, 20, third-year student
Trace: MKT-10, MKT-04
Status: active

- Context: Studies for exams in blocks, lives in shared housing, checks her phone constantly but rarely opens a wellness app; owns an Apple Watch.
- Goal: Notice that a bad week is building before it costs her an exam, and have something to say to a counsellor other than "I feel awful".
- Pain: Tried Daylio and stopped because logging took too long and the useful charts were behind a paywall; the free tier of the apps she tried felt like a demo (MKT-04, MKT-03).
- Moment of use: 11 p.m. in bed after a study block, low energy and tense; and mid-afternoon in the library when a deadline spike hits, where a watch tap is the only realistic input (MKT-01).

### PER-02 · Duc, 31, office worker
Trace: MKT-11, MKT-01, MKT-05
Status: active

- Context: Hybrid desk job with recurring Monday deadlines; stress concentrates in the workday; wants evidence before a performance review, not a diary.
- Goal: See which workdays are consistently worst and have a two-minute action that lowers tension at his desk.
- Pain: Bearable-style trackers ask for dozens of fields twice a day and give no next step; he quits after a fortnight (MKT-04, MKT-05).
- Moment of use: 9:30 a.m. at the desk before a stand-up, and 6 p.m. on the commute home when he wants the day closed in one tap (MKT-11).

### PER-03 · Mai, 27, returning user
Trace: MKT-02, MKT-03, MKT-09
Status: active

- Context: Tracked her mood for two years, then lost her entries in an account migration and was charged for an annual plan she did not want.
- Goal: A record she owns, that survives a reinstall and does not require an account.
- Pain: Distrusts subscriptions and cloud accounts; will only commit after seeing a month of her own data (MKT-02, MKT-09).
- Moment of use: Sunday evening while reviewing the week, deciding whether the free tier is enough before paying.

## 4. Features

| ID | Feature | Priority | Release | Target | RICE |
|---|---|---|---|---|---|
| F-01 | Three-tap check-in | Must | MVP | iphone, watch, widget | 10.0 |
| F-02 | Month view and entry history | Must | MVP | iphone | 4.5 |
| F-03 | Compare charts | Must | MVP | iphone | 4.8 |
| F-04 | Stress-relief actions | Must | MVP | iphone, watch | 5.6 |
| F-05 | Weekly and monthly insight | Must | MVP | iphone | 3.2 |
| F-06 | Badges and milestones | Should | MVP | iphone | 3.2 |
| F-07 | Reminders | Must | MVP | iphone | 14.0 |
| F-08 | Premium subscription | Must | MVP | iphone | 3.2 |
| F-09 | Export and backup | Should | v1.1 | iphone | 1.6 |
| F-10 | Long-form journal entries | Should | v1.1 | iphone | 2.7 |
| F-11 | App Intents and Shortcuts | Should | v1.1 | iphone, extension:intents | 2.4 |
| F-12 | Live Activity for stress sessions | Should | v1.1 | iphone, widget | 2.0 |
| F-13 | HealthKit sleep and step context | Should | v1.1 | iphone | 2.7 |
| F-14 | Share extension import | Could | v1.2 | iphone, extension:share | 0.5 |
| F-15 | Correlation experiments | Could | v1.2 | iphone | 0.6 |
| F-16 | Day colour and Year in Pixels | Must | MVP | iphone | 7.2 |
| F-17 | What lifts you | Should | v1.1 | iphone | 6.4 |
| F-18 | Year in colour recap | Should | v1.1 | iphone | 4.3 |
| F-19 | Shareable colour card | Could | v1.1 | iphone | 1.3 |
| F-20 | Pixels widget | Should | v1.1 | iphone, widget | 4.8 |
| F-21 | Weekly check-in goal | Should | MVP | iphone | 5.6 |
| F-22 | Tiny care habits | Could | MVP | iphone | 1.3 |
| F-23 | Voice note | Could | MVP | iphone | 1.0 |

### F-01 · Three-tap check-in
Trace: MKT-01, MKT-04, MKT-09, PER-01, PER-02
Priority: Must
Release: MVP
Target: iphone, watch, widget
KPI: KPI-01, KPI-05
Status: active

- User value: Records mood, energy and stress (four levels each) plus optional tags and a short note, from the app, the watch or a widget, with a partial entry allowed.
- Difference from competitors: Daylio requires a mood plus activity selection and has no watch app; How We Feel forces an emotion-word search; Bearable asks for dozens of fields twice a day. DUOMOOD fixes the input to three four-level strips and tags, and saves from any surface in one flow (MKT-01, MKT-04).
- RICE: Reach 10 · Impact 3 · Confidence 100% · Effort 3 → 10.0

### F-02 · Month view and entry history
Trace: MKT-03, MKT-06, PER-03
Priority: Must
Release: MVP
Target: iphone
Status: active

- User value: Shows the whole month as a grid without scrolling, opens any entry, and never hides entries behind a payment.
- Difference from competitors: Bearable limits free history to 30 days; How We Feel moved the month behind scrolling in its redesign. DUOMOOD keeps the full month visible from the first launch and stores every entry locally (MKT-03, MKT-06).
- RICE: Reach 9 · Impact 2 · Confidence 100% · Effort 4 → 4.5

### F-03 · Compare charts
Trace: MKT-04, MKT-06, PER-02
Priority: Must
Release: MVP
Target: iphone
Status: active

- User value: Compares mood, energy and stress across week, month and 90 days, and shows which tags coincide with the worst stress, so energy earns its place in the check-in.
- Difference from competitors: Bearable offers correlation reports only in Premium; How We Feel offers fixed trend displays that users asked to make more flexible. DUOMOOD ships three fixed, comparable charts; week and 30-day ranges are free, the 90-day and year ranges are Plus (CR-07 · C) (MKT-06).
- RICE: Reach 9 · Impact 2 · Confidence 80% · Effort 3 → 4.8

### F-04 · Stress-relief actions
Trace: MKT-05, MKT-08, PER-02
Priority: Must
Release: MVP
KPI: KPI-03
Status: active

- User value: After a tense check-in or on demand, offers a one-to-three-minute action matched to the current state (paced breathing, grounding, a short reset walk prompt, a two-line reframe), with adjustable pace and no autoplay.
- Difference from competitors: Bearable users report no coping tools at all; How We Feel's strategies need a video; Finch's breathing animation is fixed and one review says the faster version increased anxiety. DUOMOOD makes pace adjustable and starts only on a tap (MKT-05).
- RICE: Reach 7 · Impact 3 · Confidence 80% · Effort 3 → 5.6

### F-05 · Weekly and monthly insight
Trace: MKT-06, MKT-07, PER-01, PER-02
Priority: Must
Release: MVP
Target: iphone
Status: active

- User value: A short weekly and monthly read of the user's own numbers: best and worst day, mood-versus-energy pattern, the tag most often present on high-stress days, and a comparison with the previous period.
- Difference from competitors: Every card is deterministic and traceable to the entries behind it; there is no generative interpretation and no AI prompt (MKT-07). How We Feel users split over its AI summaries; Bearable users got little interpretation without Premium.
- RICE: Reach 8 · Impact 2 · Confidence 80% · Effort 4 → 3.2

### F-06 · Badges and milestones
Trace: MKT-08, PER-01
Priority: Should
Release: MVP
Target: iphone
Status: active

- User value: Marks milestones — First check-in, First week (7 days with a check-in), First reset, 25 check-ins, Five light days, Ten resets, A full month (a check-in on every day of a month), 100 check-ins — and keeps every badge after a missed day (CR-07 · K).
- Difference from competitors: Finch ties rewards to a virtual pet that some users describe as a chore; Daylio streaks can be repaired but still read as loss. DUOMOOD awards behaviour milestones and never removes progress (MKT-08).
- RICE: Reach 8 · Impact 1 · Confidence 80% · Effort 2 → 3.2

### F-07 · Reminders
Trace: MKT-04, MKT-08, PER-01
Priority: Must
Release: MVP
Target: iphone
KPI: KPI-02
Status: active

- User value: One or two local reminders a day at times the user chooses, with a direct check-in action from the notification and a quiet mode during an exam or a focus block.
- Difference from competitors: Bearable users report inconsistent reminders; Daylio and Finch send review prompts users complain about. DUOMOOD uses local notifications only, caps them at two per day and never asks for an App Store review inside the app (MKT-08).
- RICE: Reach 7 · Impact 2 · Confidence 100% · Effort 1 → 14.0

### F-08 · Premium subscription
Trace: MKT-02, MKT-03, MKT-09, PER-03
Priority: Must
Release: MVP
Target: iphone
KPI: KPI-04
Status: active

- User value: Free, always: check-in on phone, watch and Lock Screen, the month of colours, week and 30-day comparisons, weekly and monthly insight, the four resets (Breathe, Ground, Reset walk and Reframe); no account, no ads. Plus adds the year of colours, sharing the month and the year as an image, comparisons over 90 days and a year, export & backup, and more reset tools (CR-07 · B, CR-70). Two plans: Monthly $3.99 with a 7-day trial, and a One-time unlock $49.99 with no renewal; Monthly is pre-selected and the renewal date is stated before purchase (CR-06, CR-64).
- Difference from competitors: Daylio and Bearable paywall history or core analysis; several competitors convert a one-week trial into an annual charge users call a trap. DUOMOOD never paywalls the user's own history, shows the renewal date, and offers a one-time unlock (MKT-02, MKT-03).
- RICE: Reach 6 · Impact 2 · Confidence 80% · Effort 3 → 3.2

### F-09 · Export and backup
Trace: MKT-03, MKT-09, PER-03
Priority: Should
Release: v1.1
Target: iphone
Status: active

- User value: Plus (CR-07 · B). Exports every entry to CSV and a readable PDF, and writes a local backup file the user can store in Files; a reinstall can restore from that file without an account.
- Difference from competitors: Bearable ties data to an account and lost a user's year of entries; Daylio's PDF export redesign drew complaints about unreadable layout. DUOMOOD keeps the store local and gives the user the file (MKT-03).
- RICE: Reach 3 · Impact 1 · Confidence 80% · Effort 2 → 1.2

### F-10 · Long-form journal entries
Trace: MKT-04, MKT-05, PER-01
Priority: Should
Release: v1.1
Target: iphone
Status: active

- User value: An optional longer entry with a prompt, a photo and formatting, attached to a check-in or standing alone.
- Difference from competitors: Daylio and How We Feel encourage long writing as the default; DUOMOOD keeps the check-in as the primary act and adds writing only when the user asks for it (MKT-04).
- RICE: Reach 5 · Impact 2 · Confidence 80% · Effort 3 → 2.7

### F-11 · App Intents and Shortcuts
Trace: MKT-01, PER-02
Priority: Should
Release: v1.1
Target: iphone, extension:intents
Status: active

- User value: Starts a mood-only check-in from Siri, the Action Button or a Shortcut, and exposes the latest state to automations such as a focus-mode transition.
- Difference from competitors: None of the four direct competitors expose a check-in intent; their widgets and watch apps are separate entry points. DUOMOOD makes the check-in a system capability (MKT-01).
- RICE: Reach 3 · Impact 2 · Confidence 80% · Effort 2 → 2.4

### F-12 · Live Activity for stress sessions
Trace: MKT-05, MKT-01
Priority: Should
Release: v1.1
Target: iphone, widget
Status: active

- User value: A running breathing or grounding session stays visible on the Lock Screen and in the Dynamic Island with a pause control, so the user can put the phone down.
- Difference from competitors: How We Feel and Finch keep exercises inside the app; a user who locks the screen loses the guide. DUOMOOD keeps the session on the Lock Screen (MKT-05).
- RICE: Reach 4 · Impact 2 · Confidence 50% · Effort 2 → 2.0

### F-13 · HealthKit sleep and step context
Trace: MKT-04, MKT-06, PER-02
Priority: Should
Release: v1.1
Target: iphone
Status: active

- User value: With permission, shows last night's sleep and yesterday's steps beside the week's mood and stress, and lets sleep appear as a comparison row in the charts.
- Difference from competitors: Daylio has no Health integration; Bearable reads Health but users report manual copying for missing metrics. DUOMOOD reads a fixed, small set — sleep and steps — and states plainly what it reads (MKT-04).
- RICE: Reach 5 · Impact 2 · Confidence 80% · Effort 3 → 2.7

### F-14 · Share extension import
Trace: MKT-04, PER-01
Priority: Could
Release: v1.2
Target: iphone, extension:share
Status: active

- User value: Sends one photo, link or piece of text from another app into a check-in note with the current mood attached.
- Difference from competitors: Daylio has no share extension; How We Feel accepts media only inside its editor. DUOMOOD captures the moment where it happens (MKT-04).
- RICE: Reach 2 · Impact 1 · Confidence 50% · Effort 2 → 0.5

### F-15 · Correlation experiments
Trace: MKT-06, PER-02
Priority: Could
Release: v1.2
Target: iphone
Status: active

- User value: Lets the user pick two signals (for example sleep and stress, or a tag and energy) and see whether they move together over 30 or 90 days, with a plain-language caveat that correlation is not cause.
- Difference from competitors: Bearable keeps correlation reports behind Premium and presents them without a caveat; the user has to interpret a dense chart. DUOMOOD keeps one experiment at a time and states the limit in the card (MKT-06).
- RICE: Reach 3 · Impact 2 · Confidence 50% · Effort 5 → 0.6

### F-16 · Day colour and Year in Pixels
Trace: MKT-06, MKT-03, PER-01, PER-03
Priority: Must
Release: MVP
Target: iphone
KPI: KPI-02
Status: active

- User value: Every mood level has its own colour, and each day takes the colour of its average mood — so a month and a whole year read at a glance as a field of colour, with a count of days per level ("Steady 11 · Light 6 · Unsettled 4 · Heavy 4") and the word of the nearest level beside every value.
- Difference from competitors: Daylio's Year in Pixels shows only the latest or a single mood per day and sits behind its yearly stats; How We Feel hides the month behind scrolling (MKT-06). DUOMOOD averages every check-in of the day into one colour, shows the full year free and offline, and never relies on colour alone (MKT-03).
- RICE: Reach 9 · Impact 3 · Confidence 80% · Effort 3 → 7.2

### F-17 · What lifts you
Trace: MKT-05, MKT-06, PER-02
Priority: Should
Release: v1.1
Target: iphone
KPI: KPI-03
Status: active

- User value: Ranks the user's own tags by the average mood of the days they appear on — "Exercise days average Light, Commute days average Unsettled" — with the number of days behind each line (ranked over the last 30 days in the week view and over the month in the month view), so the user learns what to repeat and what to soften.
- Difference from competitors: Bearable reserves correlation reports for Premium; Daylio's "often together" needs a yearly view. DUOMOOD computes a plain ranking on device from the tags the MVP already collects, with no AI and the day count shown (MKT-05, MKT-07).
- RICE: Reach 8 · Impact 2 · Confidence 80% · Effort 2 → 6.4

### F-18 · Year in colour recap
Trace: MKT-08, MKT-06, PER-01
Priority: Should
Release: v1.1
Target: iphone
KPI: KPI-02, KPI-03
Status: active

- User value: At the end of each month and year, a short recap of the user's own record: the dominant colour, the lightest day, the most-used tag on Light days, check-in count and the change against the previous period.
- Difference from competitors: Daylio's year stats are tables; Finch rewards a pet instead of the user's record. DUOMOOD turns the record itself into the reward — every recap figure links to the entries behind it (MKT-08).
- RICE: Reach 8 · Impact 2 · Confidence 80% · Effort 3 → 4.3

### F-19 · Shareable colour card
Trace: MKT-09, PER-01
Priority: Could
Release: v1.1
Target: iphone
Status: active

- User value: Exports the month or year colour field, or a recap, as an image the user can save or send through the system share sheet; notes and tags are left out unless the user turns them on.
- Difference from competitors: How We Feel and Daylio share through in-app social or screenshots that expose notes. DUOMOOD renders a privacy-safe image on device; nothing leaves the phone until the user taps Share, and there is no feed or account (MKT-09).
- RICE: Reach 5 · Impact 1 · Confidence 50% · Effort 2 → 1.3

### F-20 · Pixels widget
Trace: MKT-01, MKT-06, PER-02
Priority: Should
Release: v1.1
Target: iphone, widget
KPI: KPI-02
Status: active

- User value: A Home Screen and Lock Screen widget that shows the week, month or year as day colours with today's slot open, so the record stays visible without opening the app and one tap starts the check-in.
- Difference from competitors: Daylio's widgets show a single entry or a streak count; no studied competitor shows the month of colours on the Lock Screen. DUOMOOD reuses the F-16 day colours and the F-01 interactive check-in (MKT-01).
- RICE: Reach 6 · Impact 2 · Confidence 80% · Effort 2 → 4.8

### F-21 · Weekly check-in goal
Trace: MKT-08, MKT-04, PER-01
Priority: Should
Release: MVP
Target: iphone
KPI: KPI-02
Status: active

- User value: The user picks a weekly target of 3 to 7 check-in days; the week shows progress as filled days, and a missed day only lowers this week's count — nothing is lost and next week starts fresh.
- Difference from competitors: Daylio's streak breaks and must be repaired, which reviews read as loss; Finch's daily goals feed a pet. DUOMOOD counts days per week, never a streak (MKT-08).
- RICE: Reach 7 · Impact 1 · Confidence 80% · Effort 1 → 5.6

### F-22 · Tiny care habits
Trace: MKT-05, PER-02
Priority: Could
Release: MVP
Target: iphone
Status: active

- User value: Up to five small daily habits (for example water, a walk, stretching, screen-off by 23:00) ticked once a day outside the check-in, then shown beside the day colour so the user sees which habits travel with lighter days.
- Difference from competitors: Habit trackers count habits without mood; Daylio's activities are part of the entry and lengthen it. DUOMOOD keeps habits out of the five-second check-in and links them to mood only in the read view (MKT-04, MKT-05).
- RICE: Reach 5 · Impact 2 · Confidence 50% · Effort 4 → 1.3

### F-23 · Voice note
Trace: MKT-04, PER-01
Priority: Could
Release: MVP
Target: iphone
Status: active

- User value: Speak the note instead of typing it; the speech is transcribed on the device into the entry's note and the audio is always discarded (CR-07 · L).
- Difference from competitors: How We Feel and Daylio offer typed notes only in the check-in; tired students skip typing late at night (MKT-04). DUOMOOD transcribes on device with no server (NFR-10).
- RICE: Reach 4 · Impact 2 · Confidence 50% · Effort 4 → 1.0

## 5. Non-functional requirements

### NFR-01 · Minimum iOS 18 and watchOS 11
Trace: PER-01, PER-02
Status: active

iOS 18 is the floor because the product depends on interactive widgets, SwiftData and App Intents; watchOS 11 is the watch floor for the same reason. Older devices are out of scope for MVP.

### NFR-02 · Local-only storage with a shared App Group store
Trace: F-01, F-09, PER-03
Status: active

No account, no server, no sync. SwiftData writes to a store inside the App Group container shared by the app, the widget and the watch app. The store uses `NSFileProtectionCompleteUntilFirstUserAuthentication` so a Lock Screen widget check-in and a queued watch entry can be written while the device is locked; the journal note body uses `NSFileProtectionComplete` in a separate file so long text stays unreadable while locked. Consequences per surface: a Lock Screen widget can save mood/energy/stress but shows a placeholder for note text until first unlock; the watch writes through WatchConnectivity and the phone merges the queued entry on next launch.

### NFR-03 · Privacy and data protection
Trace: MKT-09, PER-03
Status: active

No third-party analytics SDK; usage events stay on device unless the user opts into sharing diagnostics through Apple. Journal text is never transmitted. The privacy manifest declares the store, HealthKit read access (v1.1) and the export feature. "Delete all data" removes the store, the App Group container files and the notification schedule in one action.

### NFR-04 · Accessibility
Trace: PER-01, PER-02
Status: active

Every four-level selector is one adjustable control with a spoken value, not four unlabeled shapes; mood, energy and stress are distinguishable without colour; Dynamic Type is supported to AX5 with the check-in still completing on one screen; Reduce Motion disables breathing animation and replaces it with a haptic and text pace cue; every touch target is at least 44 pt.

### NFR-05 · Performance
Trace: F-01, F-02, F-03
Status: active

Cold launch to an interactive check-in ≤ 1.5 s on iPhone 12; saving a check-in ≤ 100 ms including widget refresh request; month grid renders 365 entries in ≤ 300 ms; chart switch between ranges ≤ 200 ms; app download ≤ 60 MB.

### NFR-06 · Offline behaviour
Trace: F-01, F-04, PER-01
Status: active

The whole product works with no network. Nothing in the check-in, history, charts, insight, stress actions or export path may block on a network call. Subscription state is read from StoreKit's local receipt and refreshed when a connection exists.

### NFR-07 · Lock state and widget budget
Trace: F-01, F-12
Status: active

Widget timelines are budgeted: the Home Screen widget refreshes at most four times an hour by system policy, so it shows the last saved entry with its timestamp rather than a computed live value. The Lock Screen widget offers a write-only check-in that does not require unlocking. A Live Activity runs only while a stress session is active and ends when the session ends or after ten minutes.

### NFR-08 · Safety and crisis content
Trace: MKT-10, PER-01
Status: active

The app never diagnoses and never claims to treat a condition. When three consecutive entries record the lowest mood level, the insight card offers a region-appropriate crisis line and a link to professional help before any other card. Stress actions carry a one-line note that they are not a substitute for care.

### NFR-09 · Notification behaviour
Trace: F-07
Status: active

Reminders are local notifications only, at most two per day, silent by default during a scheduled focus window, and never ask for an App Store review. Missing a reminder changes nothing in the record or the badge set.

### NFR-10 · On-device voice and image rendering
Trace: F-19, F-23, MKT-09
Status: active

Voice notes use Apple's Speech framework with `requiresOnDeviceRecognition = true`; the microphone and speech permissions are requested only on the first tap of the voice button, never at launch, and the note can always be typed instead. Audio is deleted after transcription; no audio is ever kept (CR-07 · L). Share images (F-19) are rendered on device; by default they contain day colours and counts only — no note text, no tags — and nothing is written outside the app until the user confirms the system share sheet.

## 6. Release plan

| Release | Features | Targets | Exit criteria |
|---|---|---|---|
| MVP | F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-08, F-16, F-21, F-22, F-23 | iphone, watch, widget, extension:share | A tester can check in from iPhone, watch and Lock Screen in ≤ 5 s each; the month grid shows every entry with no paywall; a day with two check-ins shows the colour of their average and the word of the nearest level; the year view shows 365 day colours and the count per level for Plus, and is blurred behind a Plus lock on Free (CR-70); three charts switch range; a weekly insight cites its entries; a stress action runs at adjustable pace; reminders fire twice; the monthly plan (with trial) and the one-time unlock purchase and restore; no entry note is readable in plain text while the device is locked; a badge survives a skipped day and never reads as a loss; a weekly goal of 5 shows 4 of 5 after a missed day; five care habits tick outside the check-in and appear beside the day colour; a spoken note transcribes in airplane mode |
| v1.1 | F-09, F-10, F-11, F-12, F-13, F-17, F-18, F-19, F-20 | iphone, watch, widget, extension:intents | A badge survives a skipped day; a weekly goal of 5 shows 4 of 5 after a missed day with nothing removed; the tag ranking lists each tag with its day count; a month recap links every figure to its entries; a share image contains no note text by default; the Pixels widget shows the month on the Lock Screen and opens the check-in; export produces CSV and PDF and a restore from the backup file returns all entries; a check-in starts from Siri and a Shortcut; a stress session keeps running on the Lock Screen with a working pause; a long entry with one photo saves; sleep and steps appear beside the week with permission off and on handled |
| v1.2 | F-14, F-15 | iphone, extension:share | A link and a photo shared from Safari and Photos arrive as a check-in note; one experiment shows a 30-day comparison with its caveat; five habits tick outside the check-in and appear beside the day colour; a spoken note transcribes in airplane mode |

## 7. Out of scope

- Generative AI analysis or chat — reason: it splits the audience and cannot be defended as evidence (MKT-07).
- Cloud account, cross-device sync and social features (feeds, friends, likes) — reason: the local-only, no-account promise is the trust position (MKT-09). Sharing an image through the system share sheet (F-19) is not a social feature: there is no account, feed or audience inside the app.
- Clinical diagnosis, therapy booking or medical advice — reason: outside the product's competence and a regulatory risk (NFR-08).
- Android, iPad and web — reason: iPhone is the base target; iPad adds a layout system before retention is proven.
- Ads and third-party data sharing — reason: a privacy-first tracker cannot carry ad tech (MKT-09).
- Apple Health write-back of State of Mind — reason: held for v1.1 while the read path is validated; listed as an open question.
- Custom mood word libraries and emotion wheels — reason: four fixed levels keep the check-in fast (MKT-04).

## 8. Value vocabulary

| Scale | Used by | Values in order (word — one plain line) | Stored value | No value / skipped | Count |
|---|---|---|---|---|---|
| Mood | F-01, F-02, F-03, F-05, F-06, F-16, F-17, F-18, F-20 | Heavy — pulled down and flat · Unsettled — mixed, on edge, not level · Steady — level, able to meet the day · Light — open and at ease. Each level has its own colour (design direction). On screen every level list runs best-first, top to bottom: Light, Steady, Unsettled, Heavy (CR-07 · G); the same applies to Energy (Charged → Drained) and Stress (Calm → Overloaded) | 1 · 2 · 3 · 4 | A quick entry saves mood only; energy and stress stay empty and are excluded from averages | 4 |
| Day mood | F-16, F-17, F-18, F-19, F-20 | Not a fifth word: the mean of the day's mood entries, shown as the word of the nearest level (ties round up) and a colour placed between the two neighbouring level colours by the decimal part — 2.6 sits 60 % of the way from Unsettled to Steady and reads "Steady" | Mean 1.0–4.0, one decimal, computed, never stored as an entry | A day with no mood entry has no colour and is shown as an empty slot, never as Heavy | — |
| Weekly goal | F-21 | Target days per week, 3 · 4 · 5 · 6 · 7 | Integer 3–7; progress = days with ≥ 1 check-in, Monday to Sunday | No goal set means no goal shown; a missed day lowers only the current week's count | 5 |
| Habit | F-22 | Not a scale: done or not done for today, one tick per habit per day | Boolean per habit per day | An unticked habit is "not done", never "failed" | — |
| Energy | F-01, F-03, F-05 | Drained — running on empty · Low — enough for the basics only · Steady — enough for a full day · Charged — surplus to spend | 1 · 2 · 3 · 4 | Saved as empty; shown as "Not recorded" and left out of averages | 4 |
| Stress | F-01, F-03, F-04, F-05 | Calm — settled in body and mind · Mild — a little tension, still manageable · Tense — tight and hard to settle · Overloaded — too much, close to my limit | 1 · 2 · 3 · 4 (higher means more stress) | Saved as empty; a stress action can still be started without a reading | 4 |
| Tag | F-01, F-03, F-05 | Not a scale: a free-text label from a starting set (Study, Work, Sleep, People, Exercise, Food, Health, Commute — the first four on by default, CR-07 · F) that the user can rename or add to | Label text, many per entry | No tags is valid and means "nothing noted" | — |
| Badge | F-06, F-21 | Not a scale: a named milestone with its own words — the set is listed in F-06, for example "First week" or "Ten resets" | Badge identifier plus earned date | Unearned badges are shown locked, never as a loss | — |

## Open questions

- Should DUOMOOD write State of Mind samples back to Apple Health in v1.1, or stay read-only? (blocks F-13 scope)
- Resolved on 2026-10-23 by applying the file (CR-13): F-06, F-21, F-22 and F-23 are drawn on the MVP screens and built in Figma, so their `Release:` is `MVP`. The version numbers behind the product name stay as they were.

## Self-check

- ✅ `targets:` starts with `iphone`; each optional target has a subsection, a feature and an NFR
- ✅ `market:` matches whether `00-market.md` exists
- ✅ Every `PER` and `F` has a valid `Trace:`
- ✅ Every `F` has `Priority:`, `Release:` and a concrete difference; every Must ships in `MVP`
- ✅ At most 8 `Must`, or the user agreed to more — exactly 8 Must, all in MVP; export moved to v1.1 to keep the MVP inside the limit
- ✅ NFRs cover minimum iOS, storage, privacy, accessibility; lock-state data protection stated per surface when widget/extension/watch targets exist
- ✅ `## 8. Value vocabulary` defines every scale once; every example uses data the same release collects
- ✅ The release plan lists every non-Won't feature exactly once
- ✅ Every assumption is an `Assumption:` line (at most 3)
- ✅ No vague words without evidence

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft: 3 personas, 15 features, 9 NFRs, 4 releases | PER-01…PER-03, F-01…F-15, NFR-01…NFR-09 |
| 0.2 | 2026-10-20 | User request: features learned from the research images — F-16 Day colour and Year in Pixels (Must, MVP), F-17 What lifts you, F-18 Year in colour recap, F-19 Shareable colour card, F-20 Pixels widget, F-21 Weekly check-in goal (v1.1), F-22 Tiny care habits, F-23 Voice note (v1.2); F-06 Badges moves to Should/v1.1 to keep 8 Musts (user's choice); NFR-10 on-device voice and share rendering; §8 adds Day mood, Weekly goal and Habit; social out-of-scope line clarified | F-06, F-16…F-23, NFR-10 |
| 0.3 | 2026-10-23 | Figma made the source of truth (CR-06, CR-07): two plans, Plus list (90-day/year comparisons, export, extra resets), badge set, on-screen level order, tag order, audio always discarded; two pricing questions closed; F-17 ranking window stated (last 30 days / the month) | F-03, F-06, F-08, F-09, F-17, F-23, §8 |
| 0.4 | 2026-10-23 | CR-13: the build closes the five-second note question (Save on every step, a mood-only entry is complete, CR-07 · H) and moves F-06, F-21, F-22 and F-23 to MVP with their exit criteria | F-01, F-06, F-21, F-22, F-23, §6 |
| 0.6 | 2026-10-27 | CR-70: the year of colours and sharing move to Plus; Free keeps check-in and the month | F-08 |
