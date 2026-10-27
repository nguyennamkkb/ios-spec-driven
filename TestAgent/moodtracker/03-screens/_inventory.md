---
spec: 03-screens/_inventory
version: 1.1
status: review
built_from:
  - 01-prd@0.4
  - 02-design-direction@1.0
updated: 2026-10-27
---

# Screen inventory · DUOMOOD

## Splash and onboarding

- Promise: "Know why today felt heavy — in five seconds, from your phone, watch or Lock Screen."
- Believe / feel / do before Home: believe the check-in costs nothing (three taps and no account) / feel that the app is already reading their day, not selling them one / do the first real check-in once, with their own mood, energy and stress words.
- Aha moment: saving the first check-in on `SCR-04` and seeing it written back as their own reading on `SCR-05`.
- Will not: fake urgency, a required account, permissions at launch, a rating prompt, a paywall before the first check-in, invented statistics, or a progress bar that lies.
- Progress: the ten onboarding screens are 15 sub-steps (SCR-04 is four: mood · energy · stress · All set?; SCR-29 is sub-step 10 and SCR-30 sub-step 11; SCR-07 is three: pick · session · done, 12–14; SCR-08 is 15; CR-63). The top bar of every onboarding frame carries one continuous 188 × 4 pt track (CMP-R25 ProgressBar: cream `TOK-10` fill on the raised surface) filled to n/15 at sub-step n, with no segments and no number; the numeric footer "Question N of 3" belongs to SCR-04 alone.
- Splash: `SCR-00` (CR-05, CR-07 · D) — the wordmark and the promise over the retro poster (AST-224), shown only while the app starts; it is never held longer than start-up, so the time to the first check-in (NFR-05) is unchanged.
- Launch screen: resembles `SCR-01` for new users; resembles the restored screen (`SCR-09` on a normal launch) for returning users; the static launch screen itself carries no text and no logo; `SCR-00` follows it on a cold start.
- Returning users: onboarding is skipped after the `onboarding.completed` flag is set; state is restored to the last tab and the check-in sheet stays closed.
- Reopen onboarding/tutorial from: the replay route (no Settings entry since CR-64; replays the explanation steps only, never the questions; CR-10). The widgets and watch steps (`SCR-29`, `SCR-30`) are shown during the first run only and are not replayed (CR-63).

| SCR | Kind | Step | Archetype | Goal | Image need | Skippable | Trace |
|---|---|---|---|---|---|---|---|
| SCR-00 | splash | — | — | Show the wordmark and the promise while the app starts | hero (AST-224) | — (no input) | NFR-05 |
| SCR-01 | onboarding | 1/10 | A1 Welcome | Start the first run and state the five-second promise | hero | yes | NFR-05 |
| SCR-02 | onboarding | 2/10 | A2 Goal | Pick where the day usually gets heavy (Study · Work · Both) | none | yes (default Both) | F-05 |
| SCR-03 | onboarding | 3/10 | A3 Context | Pick up to four drains that become the starting tag set | none | yes (default first four) | F-01 |
| SCR-04 | onboarding | 4/10 | A8 First value | Complete one real check-in with mood, energy and stress | none — the UI is the hero | no (this is the value) | F-01 |
| SCR-05 | onboarding | 5/10 | A6 Personalised insight | See their own reading written back, and the month of colours it starts | illustration | yes | F-05, F-16 |
| SCR-06 | onboarding | 6/10 | A9 Permission priming | Choose a reminder time and open the notification alert once | spot | yes (default 21:00) | F-07 |
| SCR-29 | onboarding | 7/10 | Feature introduction (CR-63) | Learn that the check-in has Home Screen and Lock Screen widgets (one heading and one symbolic hero, CR-65) | hero (AST-282) | no skip — one action "Continue", no question | F-01, F-20 |
| SCR-30 | onboarding | 8/10 (only with a paired Apple Watch) | Feature introduction (CR-63) | Learn that DUOMOOD runs on the paired Apple Watch (one heading and one symbolic hero, CR-65) | hero (AST-283) | no skip — one action "Continue", no question | F-01, F-04 |
| SCR-07 | onboarding | 9/10 | A8 First value (second half) | Try a 30-second reset at an adjustable pace | none | yes | F-04 |
| SCR-08 | onboarding | 10/10 | A12 Soft paywall + handover | See the free and paid boundary, then enter Today with their data | none | yes (close → free tier) | F-08 |
| SCR-09 | home | — | — | Read today's state and check in again in one tap | none | — | F-01 |

### Personalization map

| Screen | Archetype | Question / input | Options (PRD §8 words for scales) | Default when skipped | Changes later (screen · element · how) | Stored as |
|---|---|---|---|---|---|---|
| SCR-02 | A2 Goal | "Where does the day get heavy?" | Study · Work · Both | Both | SCR-09 first insight slot names study or work days; SCR-14 insight sentences use the chosen context; SCR-19 paywall headline names the chosen context | `profile.context` |
| SCR-03 | A3 Context | "What usually drains you?" (up to four) | Eight starting tags, in this order: Study, Work, Sleep, People, Exercise, Food, Health, Commute (CR-04) | First four: Study, Work, Sleep, People | SCR-10 tag row shows these first; SCR-14 ranks them in What lifts you; SCR-17 lists the day's tags | `profile.tags[]` |
| SCR-04 | A8 First value | Mood, energy and stress | Shown best-first, top to bottom (CR-07 · G): Light · Steady · Unsettled · Heavy / Charged · Steady · Low · Drained / Calm · Mild · Tense · Overloaded | Not skippable | SCR-09 opens on the saved reading; SCR-05 quotes it back word for word; SCR-12 gives its day its first colour | `entry.first` |
| SCR-06 | A9 Priming | Reminder time | 08:00 · 12:30 · 18:00 · 21:00 (declining = "Not now", CR-10) | 21:00 | SCR-18 reminder rows; notification schedule | `profile.reminder` |
| SCR-07 | A8 Second value | Preferred reset | Breathe · Ground · Reset walk · Reframe | Breathe | SCR-09 offers that reset first after a Tense or Overloaded save; SCR-15 lists it first | `profile.reset` |

## Screen inventory

- Navigation (CR-03, CR-07 · E): three tabs — **Today** (`SCR-09`) · **History** (`SCR-12`) · **Tools** (`SCR-15`). `SCR-10` opens as a sheet; `SCR-11`, `SCR-13`, `SCR-14`, `SCR-17` and `SCR-20` push from their tab; `SCR-18` Settings opens from the gear on Today `SCR-16` Badges opens from the avatar on Today (CR-08); `SCR-19` Paywall is presented full screen.

| SCR | Name | User goal | Type | Surface |
|---|---|---|---|---|
| SCR-09 | Today | See today's reading and check in again | main (home) | iphone |
| SCR-10 | Check-in | Record mood, energy, stress, tags and a note | main | iphone |
| SCR-11 | Journal editor | Write a longer entry with a prompt and one photo | main | iphone |
| SCR-12 | History | Read the month or the year as a field of day colours, keep the week's goal count and open any past day | main | iphone |
| SCR-13 | Compare | Compare mood, energy and stress across 7, 30 and 90 days (90 days and a year are Plus, CR-07 · C) | main | iphone |
| SCR-14 | Insight | Read the week or month in one score, one comparison and the tags that lift the user | main | iphone |
| SCR-15 | Stress tools | Start a reset matched to the current state (the Tools tab) | main (tab) | iphone |
| SCR-16 | Badges | See earned milestones and what is next | main | iphone |
| SCR-17 | Entry detail | Re-read or edit one entry, with that day's colour and habits beside it | secondary | iphone |
| SCR-18 | Settings | Manage reminders, the weekly goal, habits, export, privacy, data and the plan | main (pushed from the Today gear) | iphone |
| SCR-19 | Paywall | Choose the free or a paid plan and see the renewal date | system | iphone |
| SCR-20 | Recap | See the period's record as a short recap and share it | main | iphone |
| SCR-28 | Metric analysis | Read one metric across its week and its day, and what moved with it | main | iphone |

## First-visit tips (CR-12)

| TIP | Screen | Target | Title | Body | Actions |
|---|---|---|---|---|---|
| TIP-01 | SCR-09 | state band | Your day at a glance | “Colour and word are the average of today’s check-ins. Tap ↗ to see each one.” | Got it · ✕ |
| TIP-02 | SCR-09 | Check in again | Check in any time | “Each check-in updates today’s colour — three taps, no typing.” | Got it · ✕ |
| TIP-03 | SCR-09 | week card | Your week, one face a day | “Tap the card to see what lifted your days.” | Got it · ✕ |
| TIP-04 | SCR-12 | a day in the field | Hold a day to peek | “See its word, value and check-ins without leaving the month.” | Got it · ✕ |
| TIP-05 | SCR-14 | What lifts you | Ranked from your own tags | “Tags that came with lighter days rise to the top — each needs 3 days.” | Got it · ✕ |
| TIP-06 | SCR-15 | pace control | Set your pace | “Slower stretches each breath out. We’ll remember your choice.” | Got it · ✕ |
| TIP-07 | SCR-10 | a level word | Hold a word for its meaning | “Not sure between two? Press and hold to read what each one means.” | Got it · ✕ |
| TIP-08 | SCR-10 | Not now | Skip what you don’t know | “Energy and stress are optional. Empty stays empty — it never counts as low.” | Got it · ✕ |
| TIP-09 | SCR-10 | tags | Tag what shaped the day | Tags feed “What lifts you”. Add your own any time. | Got it · ✕ |
| TIP-10 | SCR-10 | Save | Save after any step | “Mood alone is a full check-in. Energy, stress and a note can wait.” | Got it · ✕ |

Every tip shows until it is seen, never during onboarding, and never blocks a primary action; there is no display-count limit (CR-15 drops `MaxDisplayCount(1)`). A tip counts as seen only when it is dismissed through its action or when its target control is used; leaving the screen does not count. **Got it** and the **✕** both dismiss it and nothing else; on the check-in tips (TIP-07…TIP-10) the sheet stays open. "Open today" is removed (CR-33). The replay route (no Settings entry since CR-64) makes every tip unseen at once (a new tip generation, CR-62). A new tip on a tab's root screen (TIP-01…TIP-04) shows at most once an hour; TIP-05…TIP-10 sit inside a flow and show when their block appears. A tip waits until its target is fully on screen, and VoiceOver stays on the tip while it shows.

## States as columns (CR-13)

The Figma build draws each screen as one column per state, default first. A screen is therefore several state screens; the count below is the number of frames in the file for that screen (dark and light counted separately). The state-by-state table lives in each screen file under `## States drawn (columns, left→right)`.

| SCR | Columns | States (in file order) |
|---|---|---|
| SCR-00 | 2 | Splash (dark, light) |
| SCR-01 | 3 | Welcome (dark, light) · Largest text |
| SCR-02 | 4 | Goal (dark, light) · Nothing chosen · Largest text |
| SCR-03 | 4 | Context (dark, light) · Limit reached · Largest text |
| SCR-04 | 11 | First check-in (dark, light) · Energy · Stress · Save (All set?) · Save · Stress skipped · Largest text ×2 |
| SCR-05 | 4 | Insight receipt (dark, light) · Not saved · Largest text |
| SCR-06 | 5 | Reminder (dark, light) · Permission denied · Set (success) · Largest text |
| SCR-29 | 1 | Widgets (dark) |
| SCR-30 | 1 | Apple Watch (dark) |
| SCR-07 | 10 | Pick (dark, light) · First reset · Paused · Haptics off · Done · Largest text ×2 |
| SCR-08 | 3 | Free & paid (dark, light) · Largest text |
| SCR-09 | 7 | Default (dark, light) · Heavy day · Empty · Loading · Error · Largest text |
| SCR-10 | 12 | Mood (dark, light) · Empty · Loading · Energy · Stress · Tags & note · Save error · Largest text |
| SCR-11 | 7 | Editor (dark, light) · Empty · With photo · Photo access off · Save failed · Largest text |
| SCR-12 | 9 | Month (dark, light) · Year · Empty (fewer than 3 days) · Loading · Error · Share preview · Largest text |
| SCR-13 | 9 | Mood (dark, light) · Stress · Not enough days · Stress, days not recorded · Free (90 days locked) · Loading · Error · Largest text |
| SCR-14 | 8 | Week (dark, light) · Month · Not enough days · Health access off · Loading · Error · Largest text |
| SCR-15 | 11 | Stress tools (dark, light) · No stress reading · Session (dark, light) · Session paused · Lock Screen didn't start · Result (dark, light) · Stopped early · Largest text |
| SCR-16 | 5 | Badges (dark, light) · None yet · Error · Largest text |
| SCR-17 | 7 | Entry detail (dark, light) · Edit (past day) · Save failed · No entry · Photo missing · Largest text |
| SCR-18 | 5 | Settings (dark, light) · No entries yet · Exporting (Plus) · Largest text |
| SCR-19 | 7 | Monthly chosen (dark, light) · Nothing chosen · Purchase failed · Plus active · One-time chosen · Largest text |
| SCR-20 | 6 | Month (dark, light) · Year · Empty · Error · Largest text |
| SCR-28 | 12 | Week ×3 · Day ×3 · One entry · Free (Plus blur) · Empty week · Loading · Error · Largest text |
| SCR-21 | 1 | board: first launch, saved, stale, Always-On, disconnected, empty |
| SCR-22 | 1 | board: ready, stopped early, haptics off, Always-On |
| SCR-23 | 1 | board: reading, placeholder, couldn't save, first launch |
| SCR-24 | 1 | board: field, placeholder, couldn't load, 0 days |
| SCR-25 | 1 | board: Lock Screen, compact, expanded, paused |
| SCR-26 | 1 | board: asks, confirmation, ambiguous, couldn't save, hand-off |
| SCR-27 | 1 | board: loading, error, unsupported, photo |

Light theme: 32 frames in section 13 — one per main iPhone state, `SCR-00`…`SCR-20` (CR-11 counted 31 before the splash was added). Watch, widget, Live Activity and Siri/Share boards are documented in dark only and follow the system appearance.

## Components (CR-13)

The build has 42 component sets and 6 single components; the catalogue with ids, properties and the spec token each one uses is `03-screens/_components.md`. Screens call a component by its `CMP` id, never by describing its anatomy twice.

Feedback surfaces drawn in section 12: `FBK-01` today check-in saved · `FBK-02` new badge · `FBK-03` entry deleted · `FBK-04` hold a word · `FBK-05` hold a day · `FBK-07` close a journal with text · `FBK-08` dictation failed · `FBK-09` delete everything · `FBK-10` reminders off + export failed · `FBK-11` purchase done · `FBK-12` plans can't load · `FBK-13` notification permission · `FBK-14` hold a tag · `FBK-15` rename a tag · `FBK-16` earned badge detail · `FBK-17` habit removed (`FBK-06` retired by CR-08).

### Feedback surfaces (section 12)

Sixteen feedback frames are drawn; each uses a component from `_components.md` and lives on the screen that triggers it. `FBK-06` (fifth-tag popover) was retired by `CR-08`.

| FBK | Surface | Host screen | Component |
|---|---|---|---|
| FBK-01 | check-in saved | SCR-09 | CMP-R20 Toast · Success |
| FBK-02 | new badge | SCR-09 | CMP-R20 Toast · Badge |
| FBK-03 | entry deleted | SCR-17 | CMP-R20 Toast · Undo |
| FBK-04 | hold a word to read its meaning | SCR-10 | CMP-R22 Popover · Word |
| FBK-05 | hold a day to peek | SCR-12 | CMP-R22 Popover · Day |
| FBK-07 | close a journal with text in it | SCR-11 | CMP-R21 Sheet dialog · KeepDiscard |
| FBK-08 | dictation failed | SCR-11 | CMP-R23 Inline banner · Dictation failed |
| FBK-09 | delete everything | SCR-18 | CMP-R21 Sheet dialog · Destructive |
| FBK-10 | reminders off, export failed | SCR-18 | CMP-R23 Inline banner · Notifications off + CMP-R20 Toast · Error |
| FBK-11 | purchase done | SCR-19 | CMP-R21 Sheet dialog · Confirm |
| FBK-12 | plans can't load | SCR-19 | CMP-R23 Inline banner · Plans unavailable |
| FBK-13 | notification permission | SCR-06 | iOS system alert |
| FBK-14 | hold a tag | SCR-10 | iOS context menu |
| FBK-15 | rename a tag | SCR-10 | iOS alert |
| FBK-16 | earned badge detail | SCR-16 | CMP-R21 Sheet dialog · Confirm |
| FBK-17 | habit removed | SCR-18 | CMP-R20 Toast · Undo |

## F → SCR matrix

| F | Priority | Target | SCR |
|---|---|---|---|
| F-01 | Must | iphone, watch, widget | SCR-04, SCR-09, SCR-10, SCR-21, SCR-23, SCR-29, SCR-30 |
| F-02 | Must | iphone | SCR-12, SCR-17 |
| F-03 | Must | iphone | SCR-13 |
| F-04 | Must | iphone, watch | SCR-07, SCR-15, SCR-22, SCR-30 |
| F-05 | Must | iphone | SCR-05, SCR-14 |
| F-06 | Should | iphone | SCR-16 |
| F-07 | Must | iphone | SCR-06, SCR-18 |
| F-08 | Must | iphone | SCR-08, SCR-19 |
| F-09 | Should | iphone | SCR-18 |
| F-10 | Should | iphone | SCR-11 |
| F-11 | Should | iphone, extension:intents | SCR-26 |
| F-12 | Should | iphone, widget | SCR-25 |
| F-13 | Should | iphone | SCR-14, SCR-18 |
| F-14 | Could | iphone, extension:share | SCR-27 |
| F-16 | Must | iphone | SCR-12, SCR-20, SCR-24 |
| F-17 | Should | iphone | SCR-14 |
| F-18 | Should | iphone | SCR-20 |
| F-19 | Could | iphone | SCR-12, SCR-20 |
| F-20 | Should | iphone, widget | SCR-24, SCR-29 |
| F-21 | Should | iphone | SCR-12, SCR-18 |
| F-22 | Could | iphone | SCR-09, SCR-17, SCR-18 |
| F-23 | Could | iphone | SCR-10, SCR-11 |

## Features without screens

| F | Priority | Reason |
|---|---|---|
| F-15 | Could | A v1.2 experiment surface is delivered inside SCR-13 when it ships; a screen now would describe behaviour the PRD has not approved for release |

## Other targets

### widget

| SCR | Name | Kind of surface | Families / presentations | Refresh | Tap opens | Trace |
|---|---|---|---|---|---|---|
| SCR-23 | Check-in widget | widget | systemSmall, systemMedium, accessoryCircular, accessoryRectangular, accessoryInline | after a save, a watch merge, or a midnight rollover; never on a timer | SCR-10 with the sheet open | F-01 |
| SCR-24 | Pixels widget | widget | systemSmall, systemMedium, systemLarge, accessoryRectangular, accessoryInline | after a save, a watch merge, or a midnight rollover; never on a timer | SCR-10 with the sheet open; the day readout opens SCR-17 | F-20 |
| SCR-25 | Reset session activity | Live Activity | Lock Screen banner, Dynamic Island compact/minimal/expanded | on session start, pause, resume and end; ends with the session or after ten minutes | SCR-15 | F-12 |

### watch

| SCR | Name | Goal (glance) | Complications | Works without phone | Trace |
|---|---|---|---|---|---|
| SCR-21 | Watch check-in | Save mood, energy and stress in ≤ 5 seconds after a wrist raise | circular and rectangular: today's stress level with its word | partly — a queued entry merges on reconnect | F-01 |
| SCR-22 | Watch breathe | Run a paced reset with a haptic tick and a stop control | rectangular: session active for 60 s | yes — no network or phone needed | F-04 |

### extension:intents

| SCR | Name | Host | Hand-off to app | Trace |
|---|---|---|---|---|
| SCR-26 | Check-in intent | Siri, Shortcuts, Action Button | mood-only completion stays in the system; a full check-in opens SCR-10 | F-11 |

### extension:share

| SCR | Name | Host | Hand-off to app | Trace |
|---|---|---|---|---|
| SCR-27 | Share to journal | share sheet inside another app | saves a note to today's entry in the shared store and opens SCR-17 | F-14 |

## Notes

- The month and the year are mood-only colour fields (F-16: each day takes the colour of its average mood); energy and stress stay on the day, read on `SCR-17` and compared on `SCR-13`.
- F-19 has no screen of its own: sharing is one action on the field (`SCR-12`) and on the recap (`SCR-20`), with the same privacy gate in both.
- F-15, F-22 and F-23 ship after MVP; their screens and blocks exist in this inventory so the wireframe can place them, and they are built in their release.

## Self-check

- ✅ Order splash (SCR-00, CR-05) → 10 onboarding screens (SCR-29 and SCR-30 added by CR-63) → one home → inner screens; iPhone surface only
- ✅ Onboarding philosophy, aha moment and research written; every onboarding screen has an archetype, an image need and a personalization-map row or a stated non-question job (SCR-01 NFR-05, SCR-05 F-05 + F-16, SCR-08 F-08)
- ✅ First value precedes permissions and the paywall; the paywall is soft and after value; the flow is skippable
- ✅ Launch screen and Returning users lines present
- ✅ Every Must/Should F has at least one SCR (F-16 → SCR-12, SCR-20, SCR-24 · F-17 → SCR-14 · F-18 → SCR-20 · F-20 → SCR-24 · F-21 → SCR-12, SCR-18)
- ✅ Screens grouped by user goal, not one per F (F-16 lives on History, F-17 inside Insight, F-19 inside History and Recap, F-21 across History and Settings, F-22 across Today, Entry detail and Settings)
- ✅ Required system screens present (onboarding, settings, paywall, permissions)
- ✅ Screen count explained: 23 iPhone screens = 1 splash (`SCR-00`) + 10 onboarding + 12 main screens; the main set is inside the 8–15 guidance
- ✅ Every SCR's Surface is a target declared in `01-prd` `targets:`; iPhone screens numbered before other surfaces
- ✅ Each optional target has ≥ 1 SCR with that Surface; every F with `Target: <t>` maps to a screen of surface `<t>`
- ✅ Other targets lists every non-iPhone surface

## Changelog

| Version | Date | Change | Affected IDs |
|---|---|---|---|
| 0.1 | 2026-10-20 | First draft: 8 onboarding, 11 iPhone screens, 6 other surfaces | SCR-01…SCR-25 |
| 0.2 | 2026-10-20 | Rebuilt from PRD 0.2 and DD 0.5: F-16 turns SCR-12 into the month-and-year colour field; F-17 becomes a block of SCR-14; F-18 and F-19 get SCR-20 Recap; F-21 spreads across SCR-12 and SCR-18; F-22 across SCR-09, SCR-17, SCR-18; F-23 across SCR-10 and SCR-11; F-20 adds SCR-24 Pixels widget; SCR-05 names the month of colours; other surfaces renumbered behind SCR-20 | F-16…F-23, SCR-05, SCR-09…SCR-20, SCR-21…SCR-27 |
| 0.3 | 2026-10-20 | CR-02 applied: the four mood levels gain their faces (TOK-66) beside the PRD §8 words; the screen list itself is unchanged | DD-06, TOK-66 |
| 0.4 | 2026-10-23 | Figma as source of truth (CR-03, CR-04, CR-05, CR-07): SCR-00 Splash added; three tabs Today · History · Tools; tag order Study, Work, Sleep, People first; level lists best-first; 90-day comparison is Plus | SCR-00, SCR-03, SCR-04, SCR-13, SCR-15 |
| 0.5 | 2026-10-23 | CR-13: states recorded as columns per screen (172 frames, 32 of them light), component catalogue and the 16 feedback surfaces listed, research repointed to the Figma batch | SCR-00…SCR-27, FBK-01…FBK-17 |
| 0.5 | 2026-10-23 | CR-13 review pass 2: tip titles, bodies and both actions quoted from the file; the “STY-03” pointer dropped | TIP-01…TIP-10 |
| 0.6 | 2026-10-23 | CR-15: tip seen rule (no `MaxDisplayCount(1)`; seen on dismiss or on using the target; “Open today” only dismisses on check-in tips) | TIP-01…TIP-10 |
| 0.7 | 2026-10-25 | CR-33: tips offer “Got it” and ✕; “Open today” removed | TIP-01…TIP-10 |
| 0.8 | 2026-10-27 | CR-62: Replay at once, hourly pacing for tab-root tips, target on screen, VoiceOver modal | TIP-01…TIP-10 |
| 0.9 | 2026-10-27 | CR-63: SCR-29 Widgets and SCR-30 Apple Watch join onboarding after the reminder; ten screens, 15 sub-steps, the track fills n/15 | SCR-29, SCR-30, SCR-01…SCR-08 |
| 1.1 | 2026-10-27 | CR-65: SCR-29 and SCR-30 become one heading and one symbolic hero; the how-to steps are removed | SCR-29, SCR-30 |
