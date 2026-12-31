---
name: revenuecat-purchases
description: Integrate in-app subscriptions into an iOS SwiftUI app with RevenueCat behind a small EntitlementStore protocol, with a StoreKit 2 fallback, a paywall ViewModel, restore, trial handling, offline cache, expiry, UI-test mocks and unit tests. Use when adding or reviewing purchases, paywall, Plus/Pro gates, RevenueCat or StoreKit 2 in a SwiftUI app, or when the user says "tích hợp mua hàng", "revenuecat", "paywall", "subscription", "restore purchases".
---

# RevenueCat purchases for SwiftUI

Distilled from DuoMood (`Core/Services/RevenueCatEntitlementStore.swift`, `EntitlementStore.swift`, `RevenueCatMapping.swift`, `Features/Paywall/PaywallViewModel.swift`, `Features/StreakOffer/`). Read those files for a working reference.

## 1. Architecture in one picture

```
RevenueCat dashboard ──► Purchases SDK ──► EntitlementStore (protocol) ──► Entitlement (value)
 (products, entitlement,    (customerInfo      │ RevenueCatEntitlementStore (live)           │
  offering, packages)        stream, purchase)  │ StoreKitEntitlementStore  (fallback / no SDK)│
                                                │ MockEntitlementStore      (DEBUG, previews, UI tests)
                                                ▼
                         AppContainer (composition root) ──► ViewModels (Paywall, Today, Compare…)
                                                           └► gates: `isPlus`, `.plusLocked(...)`, router.present(.paywall(source))
```

Rules that make it portable:
- **The app never imports RevenueCat outside one file.** Everything else sees only `EntitlementStore`, `Entitlement`, `PlanOffer`, `PurchaseOutcome`.
- **Gates read one boolean**: `entitlements.entitlement.isPlus`. No view or ViewModel talks to the SDK.
- **The RevenueCat store file is wrapped in `#if canImport(RevenueCat)`** and the container falls back to the StoreKit store otherwise, so the app compiles before the package is linked.
- **The entitlement is mapped to the app's own value type** (`free | monthly | yearly`, `renewsOn`, `trialEndsOn`, `checkedAt`), via a pure function that is unit-tested without the SDK.

## 2. Dashboard and App Store Connect checklist (do first)

1. App Store Connect: create the subscription group and products (e.g. `<bundle>.plus.monthly`, `<bundle>.plus.yearly`), prices, introductory offer (free trial on the plan that should have it), localisations, review screenshot. Note Monthly and Yearly on different levels count as upgrade/downgrade; same level = crossgrade.
2. RevenueCat: project → add **App Store app** (public `appl_…` SDK key; a `test_…` Test Store key works only for testing and must be swapped before release) → import products → create **one entitlement** (e.g. `app_pro`) and attach every product to it → create an **offering** marked **current** with packages `$rc_monthly` and `$rc_annual` (standard package types are what the code reads: `offerings.current?.monthly / .annual`).
3. Link the RevenueCat package (`purchases-ios-spm`) to the app target **in Xcode**; never hand-edit `project.pbxproj`.
4. Add a local `*.storekit` file with the same product IDs for simulator tests and a scheme StoreKit configuration.
5. Privacy: linking the SDK changes the App Privacy label (Purchases, Identifiers) and the privacy manifest. Update them before submission.
6. Decide which products are sold in the UI. A customer holding the entitlement from any product (even one not shown, like lifetime) is Plus.

## 3. Domain types (no SDK imports)

```swift
nonisolated enum PlusPlan: String, Codable, Sendable { case free, monthly, yearly }

nonisolated struct Entitlement: Equatable, Codable, Sendable {
    var plan: PlusPlan
    var renewsOn: Date?
    var trialEndsOn: Date?
    var checkedAt: Date?
    var isPlus: Bool { plan != .free }
    func hasLapsed(at date: Date) -> Bool {
        guard isPlus, let renewsOn else { return false }
        return renewsOn <= date
    }
    func lapsed(at date: Date) -> Entitlement {
        hasLapsed(at: date) ? Entitlement(plan: .free, renewsOn: nil, trialEndsOn: nil, checkedAt: date) : self
    }
    static let free = Entitlement(plan: .free, renewsOn: nil, trialEndsOn: nil, checkedAt: nil)
}

nonisolated struct PlanOffer: Identifiable, Equatable, Sendable {
    let plan: PlusPlan
    let productID: String
    let displayPrice: String
    let trialDays: Int?
    var price: Decimal? = nil
    var currencyCode: String? = nil
    var priceLocale: Locale? = nil
    var id: PlusPlan { plan }
}

nonisolated enum PurchaseOutcome: Equatable, Sendable { case purchased(Entitlement), cancelled, pending, failed }
nonisolated enum EntitlementError: Error, Equatable { case plansUnavailable }

nonisolated enum PaywallSource: String, Hashable, Sendable { case onboarding, settings, today /* one case per gate */ }
```

`PaywallSource` names the entry point that opened the paywall (use it for analytics and the router key). Add one case per gate.

Protocol:

```swift
protocol EntitlementStore: AnyObject {
    var entitlement: Entitlement { get }
    func start()
    func refresh() async
    func offers() async throws -> [PlanOffer]
    func purchase(_ plan: PlusPlan) async -> PurchaseOutcome
    func restore() async -> Entitlement
}
```

Purchase outcomes are a closed enum, not thrown errors. The UI never has to interpret SDK errors.

## 4. Pure mapping (unit-test this, it is where bugs hide)

```swift
nonisolated enum RevenueCatMapping {
    static func plan(forProductID productID: String) -> PlusPlan {
        let id = productID.lowercased()
        if id.contains("lifetime") { return .yearly }
        if id.contains("month") { return .monthly }
        return .yearly
    }

    static func entitlement(productID: String?, isActive: Bool, expirationDate: Date?,
                            isTrial: Bool, checkedAt: Date) -> Entitlement {
        guard isActive, let productID else {
            return Entitlement(plan: .free, renewsOn: nil, trialEndsOn: nil, checkedAt: checkedAt)
        }
        return Entitlement(plan: plan(forProductID: productID), renewsOn: expirationDate,
                           trialEndsOn: isTrial ? expirationDate : nil, checkedAt: checkedAt)
    }

    static func trialDays(value: Int, unit: Calendar.Component) -> Int? {
        let days: Int
        switch unit {
        case .day: days = value
        case .weekOfYear, .weekOfMonth: days = value * 7
        case .month: days = value * 30
        case .year: days = value * 365
        default: days = 0
        }
        return days > 0 ? days : nil
    }
}
```

Notes: lifetime has `expirationDate == nil` → Plus with no `renewsOn` (never lapses). Trial = `periodType == .trial`; its end date is both `renewsOn` and `trialEndsOn`.

## 5. The RevenueCat store (the only SDK file)

Key behaviours, copy these exactly:

| Concern | Behaviour |
|---|---|
| Init | Load cached `Entitlement` from `UserDefaults` (JSON), then `.lapsed(at: now())`, so a cold launch offline shows the right state instantly and never keeps an expired plan. |
| `start()` | Idempotent (`isStarted` guard). Set `Purchases.logLevel` (`.debug` in DEBUG, `.warn` otherwise), `Purchases.configure(withAPIKey:)`, spawn a Task iterating `Purchases.shared.customerInfoStream` → `apply(map(info))`, and a Task calling `refresh()`. Call it once from the composition root. |
| `refresh()` | `customerInfo(fetchPolicy:)`: `.fetchCurrent` when the cached entitlement has lapsed, else `.cachedOrFetched`. On failure `apply(entitlement.lapsed(at: now()))`, never grant Plus on error. Call it on every `scenePhase == .active`. |
| `offers()` | Guard `isStarted`; `Purchases.shared.offerings()`; read `current?.monthly` and `current?.annual`; map `package.storeProduct` to `PlanOffer` (`localizedPriceString`, `price`, `currencyCode`, `priceFormatter?.locale`, trial from `introductoryDiscount` only when `paymentMode == .freeTrial` **and** the user is eligible, section 12). Throw `plansUnavailable` on SDK error or when no plan resolved. |
| `purchase(_:)` | Fetch the package again from `offerings().current`, `Purchases.shared.purchase(package:)`; `result.userCancelled` → `.cancelled`; success → `apply(map(customerInfo))`, log `trialStarted` KPI if `trialEndsOn != nil`, return `.purchased`; catch `ErrorCode.paymentPendingError` → `.pending`; anything else → `.failed`. `.free` → `.failed`. |
| `restore()` | `Purchases.shared.restorePurchases()`; on error return the current entitlement; else `apply`. |
| `map(_ info:)` | `info.entitlements[entitlementID]` → `RevenueCatMapping.entitlement(productID:isActive:expirationDate:isTrial:checkedAt:)`. |
| `apply(_:)` | Set `entitlement`, reschedule expiry check, persist JSON to `UserDefaults`. |
| Expiry | `scheduleExpiryCheck`: cancel the previous Task, and if Plus with `renewsOn`, sleep until `renewsOn + 5 s grace` then `refresh(policy: .fetchCurrent)`, so Plus drops while the app is open without relying on a push. |

`@Observable` class with `@ObservationIgnored` on non-UI state (defaults, kpi, now, tasks). Inject `now: () -> Date` so tests control time.

Config constants live in one place:

```swift
nonisolated enum RevenueCatConfig {
    static let apiKey = "appl_…"
    static let entitlementID = "app_pro"
}
```

The public SDK key is safe to ship; never put the secret (`sk_…`) key in the app.

## 6. StoreKit 2 fallback store (same protocol)

Use when the package is not linked, or as the sole implementation if RevenueCat is not wanted.
- `start()`: Task over `Transaction.updates` (verify → `finish()` → `refresh()`), plus initial `refresh()`.
- `refresh()`: iterate `Transaction.currentEntitlements`, keep verified ones, build `EntitlementTransaction(productID, expirationDate, isRevoked, isIntroductory)`, then `select(from:checkedAt:)` (static, pure, tested): drop revoked/expired, prefer yearly over monthly.
- `offers()`: `Product.products(for:)`; trial days only if `subscription.isEligibleForIntroOffer`.
- `purchase`: `.success(.verified)` → `finish()` → `refresh()`; `.userCancelled`, `.pending`; unverified → `.failed`.
- `restore()`: `AppStore.sync()` then `refresh()`.
- Same cache, lapse and expiry-timer code as the RevenueCat store (they are duplicated in DuoMood; extract a shared helper in a new app if both stay).

## 7. Composition root

```swift
private static func liveEntitlements(kpi: KPILogger) -> EntitlementStore {
    #if DEBUG
    if ProcessInfo.processInfo.arguments.contains("-demoPlans") { return MockEntitlementStore(...) }
    #endif
    #if canImport(RevenueCat)
    return RevenueCatEntitlementStore(kpi: kpi)
    #else
    return StoreKitEntitlementStore(kpi: kpi)
    #endif
}
```

- Mock/UI-test branches first, DEBUG only.
- `container.entitlements.start()` once at launch.
- `RootView`: `.onChange(of: scenePhase)` → on `.active` call `Task { await container.entitlements.refresh() }`.
- ViewModels receive `store: EntitlementStore` (or a `isPlus: () -> Bool` closure for gate-only screens).

## 8. Paywall ViewModel (state machine)

`@Observable final class PaywallViewModel(source:, store:, now:, onClose:)`.

State: `loadState (.loading/.loaded/.unavailable)`, `offers`, `selected: PlusPlan?`, `isPurchasing`, `failedAttempts`, `receipt (.confirmed(plan) / .failed)`, `isShowingManageSubscriptions`.

Flow:
1. `load()` → `store.offers()`; empty or throw → `.unavailable` (show a banner with Retry and a note, never a dead end). Preselect monthly (else yearly) when not already Plus.
2. `select(plan)` ignores `.free` and plans without an offer; clears the receipt.
3. `canCommit`: not purchasing, and either already Plus with nothing selected (button = **Manage subscription**) or loaded with a valid selection.
4. `commit()`: Plus + nothing selected → `isShowingManageSubscriptions = true` (view uses `.manageSubscriptionsSheet(isPresented:)`). Otherwise `isPurchasing = true` → `store.purchase(plan)` → `.purchased` sets `receipt = .confirmed(plan)`; `.failed` increments `failedAttempts` (drives a shake/haptic/alert); `.cancelled` and `.pending` do nothing visible.
5. `restore()` → `store.restore()`; if `isPlus`, show the confirmed receipt; otherwise stay silent (or show "nothing to restore" if the spec wants it).
6. `acknowledgeReceipt()` clears the receipt and calls `onClose()`; the paywall closes only after the user confirms.

Policy details worth keeping:
- **Honest terms line** derived from the selected offer: trial days + price, "from today" price when no trial, renewal date when already active. Never hard-code prices; use `displayPrice` (localised by the store).
- **Trial toggle** when monthly has a trial and yearly does not: toggle on = monthly, off = yearly.
- **Close button delayed** (about 2 s) and hidden from accessibility until visible; disabled while purchasing. **Restore** and **Terms/Privacy** links always visible (App Review requirement).
- **Receipt alert** (`PaywallReceiptAlert`) composes "trial started until <date>, then <price>" or the plain Plus confirmation.
- All copy through localisation keys, no literals.

## 9. Gates, offers and upsell hygiene

- **Locked content**: `.plusLocked(isLocked) { router.present(.paywall(.<source>)) }` view modifier blurs content, disables hit testing, hides it from accessibility and overlays a "Plus" pill button. Views never inspect plans.
- **Router**: `AppRouter.present(.paywall(source))` as sheet/full screen; the source feeds analytics.
- **Proactive upsells** (streak offer, banners) go through a gate: `UpsellGate.allowsProactiveUpsell(now:lastLowCheckInAt:isShowingSafety:)`, with a quiet period after a sensitive moment and never over a safety screen. Show once, persisted by a `UserDefaults` flag set **before** presenting, only when not Plus, no toast/sheet is on screen, and the monthly offer has a trial.
- **Streak offer VM**: `load()` fetches `offers()` → monthly; `accept()` → `purchase(.monthly)`; on `.purchased` log KPI, mark shown, close; `decline()` marks shown and closes.
- **KPI events**: `trialStarted` (inside the store, once, when a trial purchase succeeds), `streakOfferShown/Accepted`, paywall shown with `source`.

## 10. Testing

Unit tests (`Testing`, no SDK needed):
- `RevenueCatMappingTests`: product → plan, inactive → free, trial sets `trialEndsOn`, lifetime has no expiry, `trialDays` unit conversion, `Entitlement.hasLapsed/lapsed` boundaries (`renewsOn` exactly now = lapsed).
- `EntitlementStoreTests`: cached plan loads on a fresh instance, lapsed cache starts free, missing cache is free, expired/revoked transaction → free, yearly beats monthly (use a per-test `UserDefaults(suiteName: UUID)`).
- `PaywallViewModelTests` with `MockEntitlementStore(outcome:)`: monthly preselected, trial labels, `.unavailable` path, purchase → receipt, failed increments `failedAttempts`, cancelled/pending leave state alone, restore of an active plan shows receipt, acknowledge calls `onClose` once.

`MockEntitlementStore` (DEBUG): settable `entitlement`, `offersResult`, `outcome`; `purchase` applies a `.purchased` entitlement; `PlanOffer.samples` for previews.

UI tests drive the mock through launch arguments (`UITestLaunch`): `-uiTestPurchase purchased|pending|failed|cancelled`, `-uiTestOffersUnavailable`, a scenario that starts Plus, `-demoPlans` for demos. Test each gate (locked → paywall opens), each outcome, unavailable-plans retry, and the quiet gate. Real sandbox purchases are a manual device pass: sandbox Apple ID, buy, restore on a second install, let the trial lapse, check expiry.

## 11. Integration steps for a new app

1. Do the dashboard checklist (section 2) and note product IDs, entitlement ID, API key.
2. Add the domain types and protocol (section 3), `AppConfig` constants, a `StorageKey.entitlement`.
3. Add `RevenueCatMapping` + tests; add `StoreKitEntitlementStore`, `MockEntitlementStore`.
4. Add `RevenueCatEntitlementStore` inside `#if canImport(RevenueCat)`; wire `liveEntitlements` and `start()`; refresh on `.active`.
5. Ask the user to link the package in Xcode, then build again so the RevenueCat path compiles (report if it could not be verified).
6. Build `PaywallViewModel` + view, banner for unavailable plans, receipt alert, manage-subscriptions sheet, restore, terms/privacy links.
7. Add `plusLocked`, router source cases, gates, and the upsell gate.
8. Add UI-test launch arguments and the tests in section 10.
9. Submission: products attached to the version, review screenshot, privacy label, paywall shows price, trial, renewal and cancel terms, Restore present.

## 12. Pitfalls

- Granting Plus when `customerInfo` fails: always fall back to the cached, lapsed-checked value, never optimistic.
- Reading `offerings().current` as non-nil: the dashboard offering may not be current or products may be missing in a region; handle empty with the unavailable state.
- Trial label for ineligible users: `introductoryDiscount` describes the product, not the person, so it is there even for someone who already used the trial. Ask `Purchases.shared.checkTrialOrIntroDiscountEligibility(productIdentifiers:)` and keep `trialDays` only when the status is `.eligible` (StoreKit store: `isEligibleForIntroOffer`).
- Showing a trial price you did not read from the store: always take `displayPrice` and `trialDays` from the offer.
- Calling `Purchases.shared` before `configure`: guard on `isStarted` in every method.
- Forgetting the expiry timer: Plus stays on until next launch.
- Using a `test_` Test Store key in a release build.
- Closing the paywall right after a purchase without a confirmation, or leaving the user without Restore and a way out.
- Editing `project.pbxproj` by hand to add the package.

## 13. Checks: available plans and app entry

What DuoMood does today, and what to add in a new app.

| When | Check | DuoMood today | Recommended |
|---|---|---|---|
| App launch (composition root) | `store.start()` once: configure SDK, subscribe to `customerInfoStream`, first `refresh()` | yes | keep |
| Before the first frame | Cached `Entitlement` loaded and `.lapsed(at: now())` | yes | keep, so gates are right offline |
| Every `scenePhase == .active` | `refresh()` (policy `.fetchCurrent` if the cache has lapsed, else `.cachedOrFetched`) | yes | keep; catches renewals, refunds, cancellations made in Settings |
| Plan expiry while open | timer to `renewsOn + 5 s` then `.fetchCurrent` | yes | keep |
| Customer info changes | `customerInfoStream` | yes | keep; covers purchases on another device or Family Sharing |
| Plans available | `offers()` runs only when the paywall (or streak offer / upsell check) opens | lazy | prefetch once after `start()` in a background Task when not Plus, keep the last result in memory, so the paywall opens with prices and the trial line already known; still re-call `offers()` on open (retry path) |
| Plans unavailable | paywall shows banner + Retry (`loadState == .unavailable`) | yes | log a KPI/diagnostic event with the failure reason |
| Upsell eligibility | `UpsellGate` + `offers()` monthly `trialDays` before showing the streak offer | yes | reuse the prefetched offers instead of a second network call |

### Plans-available checklist (run when wiring or debugging)

1. `Purchases.shared.offerings()` succeeds and `current` is non-nil (dashboard offering marked **current**).
2. `current.monthly` and `current.annual` exist (package types `$rc_monthly`, `$rc_annual`), each with a `storeProduct`.
3. Every product is attached to the entitlement and is **Ready to Submit** or approved in App Store Connect; the product IDs match RevenueCat.
4. Prices come back localised (`localizedPriceString`), trial shows only when `introductoryDiscount.paymentMode == .freeTrial` and the user is eligible.
5. `offers()` throws `plansUnavailable` when nothing resolved; the paywall must show the Retry banner, never a blank screen or an enabled Continue.
6. Test it: simulator with the `.storekit` file (products load), device with sandbox Apple ID, and the `-uiTestOffersUnavailable` launch argument (failure path).

### Launch-time checklist

1. `start()` is called exactly once, before any view reads `entitlement`.
2. First paint uses the cached entitlement; a fresh install is `.free`.
3. A failed or offline `customerInfo` call never upgrades to Plus and never downgrades a still-valid cached plan before `renewsOn`.
4. Widget, watch and other targets read the same entitlement through the shared App Group `UserDefaults` if they gate features (DuoMood caches in `.standard`, so move the cache key to the App Group suite if extensions need it).
5. Deep links and notifications that open a gated screen go through the same `isPlus` check and, when locked, present the paywall with a `PaywallSource`.

Optional prefetch sketch (inside the store after `start()`, or in the container):

```swift
Task {
    guard !entitlement.isPlus else { return }
    cachedOffers = try? await offers()
}
```

Add `cachedOffers: [PlanOffer]?` to the store (not to the protocol if only the paywall needs it); invalidate it on locale or storefront change and when a purchase succeeds.

## 14. Lifetime purchases and apps already on the store

Distilled from a letter app that sells one non-consumable and moved to RevenueCat in an update.

- **Product**: non-consumable, attached to the entitlement, in the current offering as the Lifetime package (`$rc_lifetime`, `offerings.current?.lifetime`). Check that the package's product id is the expected one; fall back to `Purchases.shared.products([id])`.
- **No expiry**: `expirationDate == nil`, no renewal copy, no "manage subscription". Refunds still revoke it, so keep listening to `customerInfoStream`.
- **Existing buyers**: on the first launch with RevenueCat call `Purchases.shared.syncPurchases()` once (a `UserDefaults` flag, set after success). It hands over old purchases without a sign-in prompt; `restorePurchases()` may show one.
- **Two sources, either one unlocks**: owned = StoreKit `Transaction.currentEntitlements` **or** the RevenueCat entitlement. Someone who paid keeps access offline, without a key, or when RevenueCat is down. The same value hides ads.
- **One finisher**: when RevenueCat is active it finishes transactions; the local StoreKit listener only triggers a re-check.
- **What the old version sold or gave stays theirs.** List it before changing the gates.
- **Key per configuration**: `Info.plist` reads `RevenueCatAPIKey = $(REVENUECAT_PUBLIC_API_KEY)` from an `.xcconfig`; an empty key means StoreKit only. Release uses the `appl_` key.
- **Less data**: `Configuration.Builder(withAPIKey:).with(deviceIdentifierCollectionMode: .manualOnly)` stops the SDK sending the vendor identifier.
- **Tests on a simulator**: right after a reinstall the first purchase test can reach the real sandbox and hang at the Apple sign-in; set a time limit per test and run the purchase tests once first.

The release side (product localisations, review screenshot, App Privacy, `.storekit` file kept out of the app) is in the `mobile-release` skill.
