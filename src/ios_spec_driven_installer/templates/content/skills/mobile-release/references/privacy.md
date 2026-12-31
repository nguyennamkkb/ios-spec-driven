# Privacy, manifest and legal pages

Four texts must agree: what the code does, `PrivacyInfo.xcprivacy`, the App Privacy answers in App Store Connect, and the policy page. Start from the code and the linked packages.

## What each SDK adds

Starting point from the shipped apps. SDK makers change these: open the manifest inside the installed SDK version and the maker's page before answering.

| Data type | Comes from | Purpose | Linked | Used for tracking |
|---|---|---|---|---|
| Device ID | AdMob | Third-party ads, developer ads, analytics | Yes | **Yes** |
| Coarse Location (from the IP address) | AdMob | Third-party ads, developer ads, analytics | Yes | No |
| Product Interaction | AdMob; Firebase Analytics | Ads; analytics | AdMob yes, Firebase without a user id no | No |
| Advertising Data | AdMob | Third-party ads, developer ads, analytics | Yes | No |
| Crash, Performance, Other Diagnostic Data | AdMob; Crashlytics | Analytics, ads | No | No |
| Purchase History | RevenueCat | App functionality, analytics | No with anonymous ids | No |

- Sources: https://developers.google.com/admob/ios/privacy/data-disclosure and https://www.revenuecat.com/docs/platform-resources/apple-platform-resources/apple-app-privacy
- "Data Not Collected" is false as soon as RevenueCat, AdMob or Firebase is linked.
- Data that stays on the device (photos, notes, Health readings) is not "collected".
- When sources disagree, choose the more cautious answer and tell the user.

## Manifest

- One `PrivacyInfo.xcprivacy` in the app, and one in each extension that uses a required-reason API. `UserDefaults` is `CA92.1`; add `1C8F.1` when it is shared through an App Group.
- `NSPrivacyTracking` with ads is a real decision. `true` requires a list of tracking domains, and iOS blocks those domains until the user allows tracking. The shipped apps left it `false` and that was never settled. Generate Xcode's privacy report from the archive, read Apple's TN3181, and let the user decide.

## Permission texts

Each `NS…UsageDescription` says what the app does with the access, for this app, in 12 languages. Declare only what the build uses. App Store Connect may demand a key that a linked framework needs (HealthKit's update text, for example): write a true sentence for it.

## Legal pages

- A privacy page and a terms page per app on the user's site, linked from the paywall, Settings and the store description, and set as Privacy Policy URL.
- Write them from the audit: what is stored where, which SDKs receive what, how to delete it, contact, date. Remove promises that nobody verified ("GDPR compliant") and any leftover template token.
- Never claim more than the code gives: encryption, deletion and "never leaves your device" are checked in code first.
- The pages go live **before** the build is submitted. Open both links from the built app.
- Tell the user which sentences need a lawyer: children, personalised ads in California and the EEA, refunds.
