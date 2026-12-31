---
name: mobile-release
description: Take an iOS app from "the features work" to "ready to submit" — 12 interface languages, AdMob ads with consent and ATT, purchases through RevenueCat, Firebase tracking, local notifications, privacy manifest and App Privacy answers, legal pages, and the full App Store listing (ASO text, screenshots, header and search-results images) in 12 locales. Audits what the project already has, plans the gaps, and proves each part with a script. Use before a release or an App Store submission, when adding ads, languages, tracking, notifications or store images to a finished app, or when the user says "chuẩn bị release", "nộp App Store", "tích hợp quảng cáo", "dịch 12 ngôn ngữ", "làm ASO", "ảnh App Store", "kiểm tra trước khi release", or calls /mobile-release.
---

# mobile-release — From working app to submitted build

Distilled from three shipped apps: a photo editor (subscription, ads, Firebase), a mood tracker (subscription, watch, adaptive notifications) and a letter app (Lifetime purchase, ads, an update over an older store version). iOS only; for Android use `master-android-architecture`.

This skill does not own a spec file. When it changes behaviour or copy that the spec describes, record a change request in `spec/00-change-requests.md` and continue only after the user accepts it.

## The release bar

A release is ready when every row is met, or the user has explicitly dropped it.

| # | Part | Minimum | Read | Proof |
|---|---|---|---|---|
| 1 | Languages | The 12 below, in the app, every extension and the permission texts | `references/localization.md` | `release_check.py l10n` |
| 2 | Purchases | Buy, restore, pending, refund, expiry, offline; Terms and Privacy links open | `revenuecat-purchases` skill | its tests + sandbox pass |
| 3 | Ads (only when the product has them) | Consent before the first request, no ad for payers, real ids only in Release | `references/ads.md` | `release_check.py bundle` + device pass |
| 4 | Tracking | A small typed event list covering the funnel, Firebase behind a protocol | `references/tracking.md` | events seen in DebugView |
| 5 | Local notifications | Permission in context, rescheduled from data, a tap opens the right screen | `references/notifications.md` | planner tests + tap from a killed app |
| 6 | Privacy and legal | Manifest, App Privacy answers and policy page say the same thing as the code | `references/privacy.md` | Xcode privacy report |
| 7 | Store listing | Text + screenshots + header + search image in all 12 locales | `references/store-listing.md` | `release_check.py listing` and `images` |
| 8 | Submission | Release archive checked, products attached, review notes true | `references/submission.md` | `release_check.py bundle` |

**The 12 languages** (app code → store locale): `en`→`en-US`, `vi`→`vi`, `ja`→`ja`, `ko`→`ko`, `zh-Hans`→`zh-Hans`, `zh-Hant`→`zh-Hant`, `de`→`de-DE`, `fr`→`fr-FR`, `es`→`es-ES`, `it`→`it`, `pt-BR`→`pt-BR`, `nl`→`nl-NL`. It is a floor, not a target: the user may add more. Shipping fewer is the user's decision, recorded in the checklist.

## Process

`SKILL_DIR` is the folder holding this file. Run commands from the project root.

1. **Audit before touching anything.** Read `## Project facts`, `spec/01-prd.md` (monetization, NFR), the `Info.plist` files, `PrivacyInfo.xcprivacy`, the package list, the notification and purchase code, and `store-listing/` (every app has one; create it when missing, layout in `references/store-listing.md`). Run the checks that apply. For each of the 8 parts write: present, partial or missing, with a file path as evidence. Code wins over documents: listings and READMEs go stale.
2. **Ask once, in one message**, only what the code cannot answer (at most 6): does the product have ads and where; what is free and what is paid; which devices ship; new app or update; which console items already exist; which parts to drop.
3. **Write `store-listing/release-checklist.md`** from `SKILL_DIR/assets/release-checklist.template.md`: one row per gap, its owner (agent or user) and its proof. Stop for the user's agreement.
4. **Do the work in this order**, one `/q-plan` slice per part: purchases → ads → tracking → notifications → privacy → languages → store listing → submission. Languages come after every feature that adds strings; store images come after languages, because they show the translated app.
5. **Verify each part** with its proof before starting the next. Build and test with `xcodebuild-runner`.
6. **Report** the checklist: done with evidence, waiting for the user, dropped.

## What only the user can do

Prepare the exact values, then hand over; never claim these are done:

- creating targets and linking packages in Xcode;
- App Store Connect, RevenueCat, AdMob and Firebase console changes, unless the user asks you to operate them;
- deploying the legal pages, uploading a build, pressing Submit;
- native-speaker review of machine translation, and legal review of the policy.

Before publishing or submitting anything, name the action and its target and wait for a yes.

## Checks

```bash
python3 SKILL_DIR/scripts/release_check.py l10n .
python3 SKILL_DIR/scripts/release_check.py listing store-listing/localizations.json
python3 SKILL_DIR/scripts/release_check.py images store-listing/screenshots --devices iphone,ipad
python3 SKILL_DIR/scripts/release_check.py bundle <path to the Release .app or the one inside the .xcarchive>
```

`[FAIL]` blocks the release. `[WARN]` needs a written answer in the checklist. The script reads files only: it cannot tell whether a translation is good, a purchase works or a claim is true.

## Traps seen in the shipped apps

- **"12 languages" that are 11.** The app had Vietnamese, but the store listing and images stopped at English plus ten. Count locales by script, not by memory.
- **Notification tap crashes the app.** `nonisolated … async` delegate methods let the system's completion handler run off the main thread; iOS 27 aborts. See `notifications.md`.
- **Permission texts left in English** while every screen was translated: the keys were missing from `InfoPlist.strings`.
- **The `.storekit` test file shipped inside the app.** Remove its target membership; the scheme can still use it.
- **Store text describing an older product**: ads added later while the listing still said "no ads, no tracking"; paid benefits that had become free. Re-read every claim against the build.
- **SDK linked, manifest unchanged.** Adding RevenueCat, AdMob or Firebase changes the App Privacy answers on the same day.
- **A logging service that logs nowhere.** An `AnalyticsService` with a TODO instead of a provider looks like tracking in a code search.
