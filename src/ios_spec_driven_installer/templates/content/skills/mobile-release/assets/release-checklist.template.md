# Release checklist · <App> <version> (<build>)

Updated: YYYY-MM-DD · New app or update: <…> · Devices: <iPhone, iPad, Watch> · Ads: <yes/no> · Selling: <subscription / Lifetime / none>

Status: `todo` · `doing` · `done` (with proof) · `user` (waiting for the user) · `dropped` (with the user's reason)

| # | Item | Owner | Status | Proof |
|---|---|---|---|---|
| 1.1 | 12 languages in the app and every extension | agent | todo | `l10n` OK |
| 1.2 | Permission texts and App Shortcuts in 12 languages | agent | todo | `l10n` and `bundle` OK |
| 1.3 | Native reader for each language | user | user | names |
| 2.1 | Products, entitlement and current offering exist | user | user | console |
| 2.2 | Buy, cancel, pending, restore, refund, expiry, offline | agent | todo | tests |
| 2.3 | Sandbox pass on a device | user | user | date, device |
| 3.1 | Placements agreed; no ad for payers | agent | todo | change request, tests |
| 3.2 | Consent, tracking prompt, privacy choices row | agent | todo | device pass |
| 3.3 | Real ids in Release only; ad network list; `app-ads.txt` | agent | todo | `bundle` OK, URL opens |
| 4.1 | Event list agreed and wired | agent | todo | tests |
| 4.2 | Events seen in DebugView | user | user | date |
| 5.1 | Notification rules tested; delegate on the main actor | agent | todo | tests |
| 5.2 | Tap from a killed app opens the right screen | user | user | device |
| 6.1 | Manifest and App Privacy answers match the SDKs | agent | todo | privacy report |
| 6.2 | `NSPrivacyTracking` decided | user | user | decision |
| 6.3 | Privacy and terms pages live and linked in the app | user | user | both URLs |
| 7.1 | Store text in 12 locales | agent | todo | `listing` OK |
| 7.2 | Screenshots, header and search image in 12 locales | agent | todo | `images` OK |
| 7.3 | Every claim checked against the build | agent | todo | claim → file |
| 8.1 | Release archive | agent | todo | `bundle` OK |
| 8.2 | Update over the store version keeps data and purchases | agent | todo | steps, result |
| 8.3 | Products attached, review notes, contact, age rating | user | user | ASC |
| 8.4 | Submit | user | user | date |

## Warnings answered

| Warning | Answer | Decided by |
|---|---|---|

## Dropped

| Item | Reason | Decided by, date |
|---|---|---|
