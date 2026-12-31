# Ads: AdMob with consent

The two shipped apps with ads use **AdKit** (`https://github.com/nguyennamkkb/mobile-ios-ads-lib`), a Swift package around Google Mobile Ads and Google's consent SDK (UMP). Keep the project's own ad layer when it has one. API names below are AdKit 1.0; read the package's sources when a call does not compile.

## Decide first, with the user

Ads change the product promise, the privacy answers and the store text. Settle these in the PRD, not after launch:

| Question | Default |
|---|---|
| Placements | At most two or three, at natural pauses. Never inside creating, writing or editing |
| App open ad | On a cold start; decide with the user whether the very first session has one. Default: no |
| Rewarded ad | The user chooses it, knowing what they get. If no ad loads, give the reward anyway |
| Native or banner on Home | Clearly marked as an ad, away from tap targets; closing removes it for the session |
| Order at launch | Splash (while consent and loading run) → app open ad → paywall if the product has a launch paywall → Home. Never two full-screen surfaces for a payer |
| Payers | No ad, no offer, no ad request, from the moment of purchase |

## Structure

```
Core/Ads/AdService.swift    the only type features see: start, show…, isPro closure
Core/Ads/AdsConfig.swift    placements and policy (or Resources/ads.json)
```

- Only this folder imports AdKit. Features call `AdService`; tests use a fake client.
- Start once, after the entitlement has been read from cache, so a payer never triggers a request.
- Every wait has a deadline: launch waits 4–5 seconds for an app open ad, then goes on. A missing ad never blocks the user. Consent and tracking prompts are paced by the user, so give the *start* call a long timeout (60 s) and the *ad* a short one.
- Call `AdKit.refreshPremiumStatus()` when the entitlement changes.
- No ads in UI tests and unit tests.

```swift
let options = AdKitOptions(
    configurationSources: [.bundle(fileName: "ads.json", bundle: .main)],
    environmentOverride: environmentOverride,
    requestTrackingAuthorization: true,
    startTimeout: .seconds(60),
    isPremiumUser: { isPro() }
)
_ = await AdKit.start(options)
_ = await AdKit.show("app_open_launch", waitForLoad: .seconds(4))
```

`environmentOverride` is `.test` in DEBUG and `nil` in Release.

`ads.json` holds `schemaVersion`, `environment`, `appId`, `policy` (cooldowns, maximum per session, timeouts) and `placements` (`format`, `ids`, `preload`, `cooldownSeconds`). Always set a cooldown between full-screen ads (30 s or more) and a maximum per session.

## Ids: test in Debug, real in Release

Put them in one place so nobody ships a test id or clicks a live ad:

```
ADMOB_APP_ID = ca-app-pub-3940256099942544~1458002511
ADMOB_APP_ID[config=Release] = <real app id>
```

`Info.plist` reads `$(ADMOB_APP_ID)`. With `ads.json` instead, use the environment override and let `release_check.py bundle` compare the built app. Google's test publisher is `ca-app-pub-3940256099942544`; it must not appear in a Release build. On a device in Debug always use test ids: tapping your own live ads can get the account suspended.

## Consent and ATT

1. Order: Google's consent form (where the law requires it) → iOS tracking prompt → first ad request.
2. Where GDPR applies and the user refused personalised ads (TCF purposes 1, 3, 4), do not show the tracking prompt: read `IABTCF_gdprApplies` and `IABTCF_PurposeConsents`. In that case pass `requestTrackingAuthorization: false` and ask yourself after consent.
3. The tracking prompt needs an active app; check `applicationState == .active`.
4. Refusing changes nothing in the app. Never reward acceptance or explain it in a way that pushes the user.
5. Settings shows a "Privacy choices" row when `AdKit.isPrivacyOptionsRequired` is true; it calls `AdKit.presentPrivacyOptions(from:)`.
6. `NSUserTrackingUsageDescription` says what it is for in one honest sentence, in 12 languages.

## Outside the code

- `Info.plist`: `GADApplicationIdentifier`, `NSUserTrackingUsageDescription`, and `SKAdNetworkItems` with Google's **current full list** (about 50 ids), not only Google's own.
- AdMob console: app linked to its App Store page, consent message published for the app, content rating and blocked categories that match the age rating.
- `app-ads.txt` at the root of the domain used as the store page's Marketing URL. Set that URL in **every** store locale.
- Age rating questionnaire: advertising = yes. App Privacy: see `privacy.md`.
- Store description says that the free version shows ads and what removes them.

## Device pass

Debug build, test ids, one row each: first launch with consent and tracking prompt · refuse both · cold start with an ad · airplane mode · rewarded ad finished, closed early, not available · purchase while an ad is on screen · relaunch as a payer · return from a link or notification (no app open ad over it).
