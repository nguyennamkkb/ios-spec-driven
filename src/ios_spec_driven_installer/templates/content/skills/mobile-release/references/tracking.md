# Tracking with Firebase

Code patterns (protocol, providers, `.trackScreen`, DebugView, limits) are in the `master-swiftui-architecture` skill, `references/analytics-firebase.md`. This file says what a release needs and what to avoid.

## Smallest useful event list

Track what answers a decision. Map every event to a `KPI` or to a funnel stage in the PRD's `## 10. Monetization`; an event nobody will read is not added.

| Question | Event | Parameters |
|---|---|---|
| Do new users arrive and return? | Firebase `first_open` and `session_start`, collected automatically | — |
| Do they finish onboarding? | `onboarding_step`, `onboarding_completed` | step name |
| Do they reach the aha moment? | one event named after it (`export_saved`, `letter_sealed`) | plan |
| Does the core action fail? | `<action>_failed` | reason from a closed list |
| Where does the paywall open and convert? | `paywall_shown`, `purchase_started`, `trial_started`, `purchase_completed`, `purchase_failed` | `source`, `product` |
| Are notifications useful? | `notification_opened` | kind |
| Do ads work? | AdKit's `FirebaseAdEventSink`, passed in `eventSinks` | from the package |

Do not re-create events Firebase reserves (`first_open`, `session_start`, `in_app_purchase`, `ad_impression`). RevenueCat is the truth for revenue; Firebase explains behaviour.

## Rules

- An enum is the tracking plan. Names are `snake_case`, at most 40 characters; parameters are enums or counts, never what the user typed.
- Never send titles, notes, photos, moods, health values, names or email addresses.
- Outcomes are logged in the ViewModel after success; `purchase_*` in the store wrapper, once.
- `FirebaseApp.configure()` runs before the container is built, and only when `GoogleService-Info.plist` is in the bundle, so the app still runs without it.
- DEBUG logs to the console; Release uses Firebase; tests and previews use a no-op. Check that Release really has a provider.
- No advertising id wanted? Link `FirebaseAnalyticsCore`, which leaves it out. With ads, AdMob collects it under the tracking permission; Firebase does not need it too.
- Consent: where Google's consent form is shown, pass its result to Firebase (`FirebaseConsentMode.apply(canRequestAds:)` in AdKitFirebase, or `Analytics.setConsent`).
- Crashlytics is worth adding for a first public release. It needs the dSYM upload build phase, and Crash Data in the privacy answers.

An app that promises "no third-party analytics" keeps that promise: log the KPI list to a local file, or do not track. Adding Firebase there is a product decision with a change request, not a setup step.

## Proof

Launch with `-FIRDebugEnabled`, walk through the funnel once, and tick each event in DebugView. Mark the purchase and aha events as key events in the console (user).
