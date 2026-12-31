# Submission

## Build

1. Version and build number raised in **all** targets; an extension or watch app left behind shows an older version than its host.
2. Archive in Release. Test switches off: forced Pro, demo data, test keys, release flags that hide or show unfinished parts. Previews and mocks compile only in DEBUG.
3. `release_check.py bundle` on the app inside the archive.
4. `ITSAppUsesNonExemptEncryption` is set after the user confirms the answer. Only HTTPS and the system's own encryption usually means `NO`.
5. App icon 1024 × 1024 without alpha.
6. TestFlight on a real device: first launch, core action, purchase and restore in sandbox, notification tap, offline start.

**Updating an app already on the store:** install the store version, make data, install the new build over it. Check old data, old purchases, pending notifications, and rights the old version sold or gave. Never change the shape of a released SwiftData schema; freeze it and add a new version with a migration.

## Products

- Same product ids in App Store Connect, RevenueCat and code. Each product: price, 12 localisations, review screenshot of the real paywall (iPhone size, no alpha), review note.
- Subscription group: a public name (`<App> Pro`), localised too. Monthly and yearly with the same content belong on one level, so a switch is not an "upgrade".
- The first subscription or purchase is submitted **together with a version**: select it on the version page.
- Paid Apps agreement, bank and tax are active, or no product loads.
- Paywall: price and period, trial length and what follows, Restore, Terms, Privacy, a way to close. The description repeats the renewal terms and both links (3.1.2).

## Review notes

Write what a stranger needs, in English, true for this build:

- no account, or a working demo account;
- how to reach the paywall, and what is free;
- where ads appear, and that refusing tracking blocks nothing;
- why each permission is asked;
- anything unusual: file types, a waiting period, a watch app, a date that is only an example in a screenshot.

Contact name, phone and email go into App Store Connect, never into the repository.

## Other fields

Category (check which category the similar apps chart in; both categories are searchable), age rating (ads and user content answered truthfully), copyright, support URL, Marketing URL in every locale, countries, Mac and Vision Pro availability off unless tested, manual release for a first version.

## After release

Answer 1–3★ reviews. Ask for a rating with `RequestReviewAction` after a second success, never after an ad, an error or the paywall. Leave the page alone for 2–4 weeks before testing another first screenshot.
