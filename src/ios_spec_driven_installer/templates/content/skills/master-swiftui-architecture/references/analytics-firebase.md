# (Optional) Analytics & Firebase Deep Tracking

Use this only when the project wants tracking. Which events a release needs: `mobile-release` skill, `references/tracking.md`. The design goal: **features never import Firebase**. They talk to one protocol, `AnalyticsTracking`; Firebase is just one provider plugged in at `AppContainer`. Removing or replacing Firebase (Mixpanel, Amplitude, your own backend) touches only `Core/Analytics/`.

```
Core/Analytics/
├── AnalyticsTracking.swift        # Protocol + AnalyticsService (fan-out, dedupe)
├── AnalyticsEvent.swift           # Typed events = the tracking plan
├── AnalyticsScreen.swift          # Screen names + user properties
├── Providers/
│   ├── FirebaseAnalyticsProvider.swift
│   ├── CrashlyticsBreadcrumbProvider.swift
│   └── ConsoleAnalyticsProvider.swift
└── SwiftUI/
    ├── TrackScreenModifier.swift  # .trackScreen(...)
    └── TrackedButton.swift
```

## 1. What to track, and where

| What | Where it's tracked | How |
|---|---|---|
| Screen views | View | `.trackScreen(.productDetail)` — custom `screen_name` + auto `screen_class` (see §5) |
| Business actions (add to cart, purchase, sign-up, search) | ViewModel intent, **after success** | `analytics.track(.addToCart(...))` |
| Pure UI taps with no ViewModel logic (banner, tab, share) | View | `TrackedButton` |
| Errors shown to users | ViewModel `catch` | `.appError(...)` + `analytics.record(error:)` |
| User identity & segments | `SessionStore` on login/logout | `setUserID`, `setUserProperty` |
| Experiment exposure | Experiment service (automatic) | see `experiments-ab-testing.md` |
| Sessions, first open, app updates, engagement time | Firebase automatically | nothing to do |

Rule of thumb: **track outcomes in the ViewModel, track presence in the View.** Logging "add_to_cart" on button tap (before the API succeeds) produces inflated numbers.

## 2. Protocol + service

```swift
// Core/Analytics/AnalyticsTracking.swift
import Foundation
import os

protocol AnalyticsTracking: Sendable {
    func track(_ event: AnalyticsEvent)
    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?)
    func setUserID(_ id: String?)
    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty)
    func setCollectionEnabled(_ enabled: Bool)
    func record(error: Error)
    func reset()
}

extension AnalyticsTracking {
    func record(error: Error) {}
    func reset() {}
}

/// Fans out to every provider and de-duplicates rapid repeated screen views
/// (SwiftUI can call onAppear more than once during a single transition).
final class AnalyticsService: AnalyticsTracking {
    private let providers: [any AnalyticsTracking]
    private let lastScreen = OSAllocatedUnfairLock<(AnalyticsScreen, Date)?>(initialState: nil)

    init(providers: [any AnalyticsTracking]) { self.providers = providers }

    func track(_ event: AnalyticsEvent) { providers.forEach { $0.track(event) } }

    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?) {
        let now = Date()
        let isDuplicate = lastScreen.withLock { last -> Bool in
            defer { last = (screen, now) }
            guard let last else { return false }
            return last.0 == screen && now.timeIntervalSince(last.1) < 1
        }
        guard !isDuplicate else { return }
        providers.forEach { $0.trackScreen(screen, screenClass: screenClass) }
    }

    func setUserID(_ id: String?) { providers.forEach { $0.setUserID(id) } }
    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty) {
        providers.forEach { $0.setUserProperty(value, for: property) }
    }
    func setCollectionEnabled(_ enabled: Bool) { providers.forEach { $0.setCollectionEnabled(enabled) } }
    func record(error: Error) { providers.forEach { $0.record(error: error) } }
    func reset() { providers.forEach { $0.reset() } }
}

/// Default for previews and when analytics is disabled.
struct NoopAnalytics: AnalyticsTracking {
    func track(_ event: AnalyticsEvent) {}
    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?) {}
    func setUserID(_ id: String?) {}
    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty) {}
    func setCollectionEnabled(_ enabled: Bool) {}
}
```

## 3. Typed events = the tracking plan

The enum **is** the tracking plan: product, data, and engineering review this one file. Reuse Firebase's recommended event names (`login`, `sign_up`, `view_item`, `add_to_cart`, `begin_checkout`, `purchase`, `search`, `select_content`) so GA4's built-in reports (e-commerce, funnels, conversions) work without extra setup. The strings below equal the `AnalyticsEvent*` constants, so this file doesn't need to import Firebase.

```swift
// Core/Analytics/AnalyticsEvent.swift
import Foundation

enum AnalyticsValue: Sendable, Equatable {
    case string(String)
    case int(Int)
    case double(Double)
    case decimal(Decimal)
    case items([AnalyticsItem])
}

struct AnalyticsItem: Sendable, Equatable {
    var id: String
    var name: String
    var category: String?
    var price: Decimal?
    var quantity: Int?
}

enum AnalyticsEvent: Sendable, Equatable {
    // MARK: Auth
    case signUp(method: String)
    case login(method: String)
    case logout

    // MARK: Discovery
    case search(term: String, resultCount: Int)
    case selectContent(type: String, id: String)

    // MARK: Commerce (GA4 recommended)
    case viewItem(AnalyticsItem, currency: String)
    case addToCart(AnalyticsItem, currency: String)
    case beginCheckout(value: Decimal, currency: String, items: [AnalyticsItem])
    case purchase(transactionID: String, value: Decimal, currency: String, items: [AnalyticsItem])

    // MARK: UI / engagement
    case buttonTapped(name: String, screen: AnalyticsScreen)
    case featureUsed(name: String)
    case onboardingStep(index: Int, name: String)
    case onboardingCompleted

    // MARK: Experiments
    case experimentExposure(key: String, variant: String)

    // MARK: Errors
    case appError(domain: String, code: Int, screen: AnalyticsScreen?)

    // MARK: Escape hatch — prefer adding a case
    case custom(name: String, parameters: [String: AnalyticsValue] = [:])

    var name: String {
        switch self {
        case .signUp: "sign_up"
        case .login: "login"
        case .logout: "logout"
        case .search: "search"
        case .selectContent: "select_content"
        case .viewItem: "view_item"
        case .addToCart: "add_to_cart"
        case .beginCheckout: "begin_checkout"
        case .purchase: "purchase"
        case .buttonTapped: "button_tapped"
        case .featureUsed: "feature_used"
        case .onboardingStep: "onboarding_step"
        case .onboardingCompleted: "onboarding_completed"
        case .experimentExposure(let key, _): "\(key)_seen"      // e.g. exp_paywall_layout_seen
        case .appError: "app_error"
        case .custom(let name, _): name
        }
    }

    var parameters: [String: AnalyticsValue] {
        switch self {
        case .signUp(let m), .login(let m):
            ["method": .string(m)]
        case .logout, .onboardingCompleted:
            [:]
        case .search(let term, let count):
            ["search_term": .string(term), "result_count": .int(count)]
        case .selectContent(let type, let id):
            ["content_type": .string(type), "item_id": .string(id)]
        case .viewItem(let item, let currency), .addToCart(let item, let currency):
            ["currency": .string(currency), "value": .decimal(item.price ?? 0), "items": .items([item])]
        case .beginCheckout(let value, let currency, let items):
            ["currency": .string(currency), "value": .decimal(value), "items": .items(items)]
        case .purchase(let id, let value, let currency, let items):
            ["transaction_id": .string(id), "currency": .string(currency),
             "value": .decimal(value), "items": .items(items)]
        case .buttonTapped(let name, let screen):
            ["button_name": .string(name), "screen_name": .string(screen.rawValue)]
        case .featureUsed(let name):
            ["feature_name": .string(name)]
        case .onboardingStep(let index, let name):
            ["step_index": .int(index), "step_name": .string(name)]
        case .experimentExposure(let key, let variant):
            ["experiment_key": .string(key), "variant": .string(variant)]
        case .appError(let domain, let code, let screen):
            ["error_domain": .string(domain), "error_code": .int(code),
             "screen_name": .string(screen?.rawValue ?? "unknown")]
        case .custom(_, let params):
            params
        }
    }
}
```

```swift
// Core/Analytics/AnalyticsScreen.swift
enum AnalyticsScreen: String, Sendable {
    case home
    case productList = "product_list"
    case productDetail = "product_detail"
    case cart
    case checkout
    case login
    case settings
    case paywall
}

enum AnalyticsUserProperty: String, Sendable {
    case membershipTier = "membership_tier"
    case signupMethod = "signup_method"
    case appTheme = "app_theme"
    case notificationsEnabled = "notifications_enabled"
}
```

### Firebase limits (validate during review)

- Event names: ≤ 40 chars, letters/digits/underscore, start with a letter. Reserved prefixes: `firebase_`, `google_`, `ga_`.
- ≤ 25 parameters per event; parameter names ≤ 40 chars; string values ≤ 100 chars.
- ≤ 25 user properties; names ≤ 24 chars; values ≤ 36 chars.
- ≤ 500 distinct event names per app — another reason to use parameters (`button_tapped` + `button_name`) instead of one event per button.
- Custom parameters only appear in GA4 reports after you register them as **custom dimensions/metrics** in the console. Raw data is always available in the BigQuery export.

### Privacy rules

- Never send PII: emails, phone numbers, names, free-text input, precise location. `setUserID` takes your internal opaque ID only.
- Search terms can contain PII — truncate or hash them if your policy requires.

## 4. Providers

```swift
// Core/Analytics/Providers/FirebaseAnalyticsProvider.swift
import FirebaseAnalytics

struct FirebaseAnalyticsProvider: AnalyticsTracking {
    func track(_ event: AnalyticsEvent) {
        Analytics.logEvent(event.name, parameters: event.parameters.firebase)
    }

    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?) {
        Analytics.logEvent(AnalyticsEventScreenView, parameters: [
            AnalyticsParameterScreenName: screen.rawValue,
            AnalyticsParameterScreenClass: screenClass ?? screen.rawValue
        ])
    }

    func setUserID(_ id: String?) { Analytics.setUserID(id) }

    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty) {
        Analytics.setUserProperty(value.map { String($0.prefix(36)) }, forName: property.rawValue)
    }

    func setCollectionEnabled(_ enabled: Bool) { Analytics.setAnalyticsCollectionEnabled(enabled) }

    func reset() { Analytics.resetAnalyticsData() }
}

private extension Dictionary where Key == String, Value == AnalyticsValue {
    var firebase: [String: Any] { mapValues(\.firebaseValue) }
}

private extension AnalyticsValue {
    var firebaseValue: Any {
        switch self {
        case .string(let s): String(s.prefix(100))
        case .int(let i): NSNumber(value: i)
        case .double(let d): NSNumber(value: d)
        case .decimal(let d): NSDecimalNumber(decimal: d).doubleValue
        case .items(let items): items.map(\.firebase)
        }
    }
}

private extension AnalyticsItem {
    var firebase: [String: Any] {
        var dict: [String: Any] = [AnalyticsParameterItemID: id, AnalyticsParameterItemName: name]
        if let category { dict[AnalyticsParameterItemCategory] = category }
        if let price { dict[AnalyticsParameterPrice] = NSDecimalNumber(decimal: price).doubleValue }
        if let quantity { dict[AnalyticsParameterQuantity] = quantity }
        return dict
    }
}
```

```swift
// Core/Analytics/Providers/CrashlyticsBreadcrumbProvider.swift
import FirebaseCrashlytics

/// Leaves a trail of screens/events in crash reports so each crash shows what the user did first.
struct CrashlyticsBreadcrumbProvider: AnalyticsTracking {
    private var crashlytics: Crashlytics { Crashlytics.crashlytics() }

    func track(_ event: AnalyticsEvent) { crashlytics.log("event: \(event.name)") }

    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?) {
        crashlytics.log("screen: \(screen.rawValue)")
        crashlytics.setCustomValue(screen.rawValue, forKey: "last_screen")
    }

    func setUserID(_ id: String?) { crashlytics.setUserID(id ?? "") }

    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty) {
        crashlytics.setCustomValue(value ?? "", forKey: property.rawValue)
    }

    func setCollectionEnabled(_ enabled: Bool) { crashlytics.setCrashlyticsCollectionEnabled(enabled) }

    func record(error: Error) { crashlytics.record(error: error) }   // non-fatal
}
```

```swift
// Core/Analytics/Providers/ConsoleAnalyticsProvider.swift
struct ConsoleAnalyticsProvider: AnalyticsTracking {
    func track(_ event: AnalyticsEvent) {
        AppLogger.analytics.debug("📊 \(event.name, privacy: .public) \(String(describing: event.parameters), privacy: .public)")
    }
    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?) {
        AppLogger.analytics.debug("📱 screen_view \(screen.rawValue, privacy: .public)")
    }
    func setUserID(_ id: String?) { AppLogger.analytics.debug("👤 user_id \(id ?? "nil", privacy: .public)") }
    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty) {
        AppLogger.analytics.debug("🏷 \(property.rawValue, privacy: .public)=\(value ?? "nil", privacy: .public)")
    }
    func setCollectionEnabled(_ enabled: Bool) {}
}
```

## 5. SwiftUI integration

```swift
// Core/Analytics/SwiftUI/TrackScreenModifier.swift
import SwiftUI

extension EnvironmentValues {
    @Entry var analytics: any AnalyticsTracking = NoopAnalytics()
}

private struct TrackScreenModifier: ViewModifier {
    let screen: AnalyticsScreen
    let screenClass: String?
    @Environment(\.analytics) private var analytics

    func body(content: Content) -> some View {
        content.onAppear { analytics.trackScreen(screen, screenClass: screenClass) }
    }
}

extension View {
    /// Logs `screen_view` each time the screen becomes visible (push, pop back, tab switch).
    /// - screen: stable business name → `screen_name`
    /// - screen_class: the calling file's type name, captured automatically via #fileID
    ///   ("MyApp/Features/Paywall/PaywallCarouselView.swift" → "PaywallCarouselView").
    func trackScreen(_ screen: AnalyticsScreen, fileID: String = #fileID) -> some View {
        let file = fileID.split(separator: "/").last.map(String.init) ?? fileID
        let screenClass = file.hasSuffix(".swift") ? String(file.dropLast(6)) : file
        return modifier(TrackScreenModifier(screen: screen, screenClass: screenClass))
    }
}
```

### Screen naming: custom name + automatic struct name

Both are sent, each for a different job:

| Firebase parameter | Source | Purpose |
|---|---|---|
| `screen_name` | `AnalyticsScreen` enum (custom, snake_case) | Reports, funnels, dashboards — what product & data teams read |
| `screen_class` | Struct/file name, automatic via `#fileID` | Engineering debugging: which exact view fired it |

Why `screen_name` must be custom rather than the struct name:
- **Stable over time:** renaming `ProductDetailView` → `ItemDetailView` during a refactor would split historical reports into two screens. The enum value never changes.
- **Several views, one screen:** A/B variants (`PaywallControlView`, `PaywallCarouselView`) and iPad/iPhone layouts all report as `paywall`, so results stay comparable.
- **Readable & controlled:** a reviewed list of names (`product_detail`), no generic/wrapper type noise like `ModifiedContent<…>`, within Firebase's limits.
- **Low cardinality:** never put IDs or dynamic values in the screen name (`product_detail_123`). Send them as event parameters (`view_item` with `item_id`).

Rules:
- Put `.trackScreen` on the **root of the screen** (the view pushed or shown in a tab), not on rows or components. `#fileID` relies on the one-type-per-file convention.
- Dismissing a sheet does not re-trigger `onAppear` on the presenting screen. If returning from a sheet must count as a screen view, call `trackScreen` in the sheet's `onDismiss`.
- Experiment keys used in `experimentExposure` must be ≤ 35 chars so `<key>_seen` stays within the 40-char event-name limit.

```swift
// Core/Analytics/SwiftUI/TrackedButton.swift
import SwiftUI

/// For pure-UI taps that have no ViewModel intent. Business actions are tracked in the ViewModel.
struct TrackedButton<Label: View>: View {
    let name: String
    let screen: AnalyticsScreen
    let action: () -> Void
    @ViewBuilder let label: () -> Label
    @Environment(\.analytics) private var analytics

    var body: some View {
        Button {
            analytics.track(.buttonTapped(name: name, screen: screen))
            action()
        } label: { label() }
    }
}
```

## 6. Tracking in a ViewModel

```swift
@MainActor @Observable
final class ProductDetailViewModel {
    private(set) var state: ViewState<Product> = .idle
    @ObservationIgnored private let id: Product.ID
    @ObservationIgnored private let service: ProductServiceProtocol
    @ObservationIgnored private let cart: CartServiceProtocol
    @ObservationIgnored private let analytics: any AnalyticsTracking

    init(id: Product.ID, service: ProductServiceProtocol, cart: CartServiceProtocol,
         analytics: any AnalyticsTracking) {
        self.id = id; self.service = service; self.cart = cart; self.analytics = analytics
    }

    func load() async {
        state = .loading
        do {
            let product = try await service.fetchProduct(id: id)
            state = .loaded(product)
            analytics.track(.viewItem(product.analyticsItem, currency: product.currency))
        } catch {
            state = .failed(error.userMessage)
            analytics.track(.appError(domain: "product", code: (error as NSError).code, screen: .productDetail))
            analytics.record(error: error)
        }
    }

    func addToCart() async {
        guard let product = state.value else { return }
        do {
            try await cart.add(product.id)
            analytics.track(.addToCart(product.analyticsItem, currency: product.currency))  // after success
        } catch {
            analytics.record(error: error)
        }
    }
}

extension Product {
    var analyticsItem: AnalyticsItem {
        AnalyticsItem(id: String(id), name: name, category: category, price: price, quantity: 1)
    }
}
```

Identity in the session store:

```swift
// login succeeded
analytics.setUserID(user.id)                    // internal opaque ID only
analytics.setUserProperty(user.tier.rawValue, for: .membershipTier)
analytics.track(.login(method: "email"))

// logout
analytics.track(.logout)
analytics.setUserID(nil)
```

## 7. Setup & wiring

**Packages (SPM):** `https://github.com/firebase/firebase-ios-sdk` → add only the products you use: `FirebaseAnalytics`, `FirebaseCrashlytics` (+ its dSYM upload run script), `FirebaseRemoteConfig` if doing A/B tests.

**Per-environment config:** keep `GoogleService-Info-Dev.plist` and `GoogleService-Info-Prod.plist` in `Resources/Firebase/`, so dev traffic never pollutes production data.

```swift
// Core/Analytics/FirebaseBootstrap.swift
import FirebaseCore

enum FirebaseBootstrap {
    static func configure() {
        let file = AppConfig.isProduction ? "GoogleService-Info-Prod" : "GoogleService-Info-Dev"
        guard let path = Bundle.main.path(forResource: file, ofType: "plist"),
              let options = FirebaseOptions(contentsOfFile: path) else {
            assertionFailure("Missing \(file).plist"); return
        }
        FirebaseApp.configure(options: options)
    }
}
```

```swift
// App/MyApp.swift
@main
struct MyApp: App {
    @State private var container: AppContainer

    init() {
        FirebaseBootstrap.configure()            // must run before anything touches Firebase
        _container = State(initialValue: .live())
    }

    var body: some Scene {
        WindowGroup {
            RootView()
                .environment(container)
                .environment(container.router)
                .environment(\.analytics, container.analytics)
        }
    }
}
```

```swift
// AppContainer.live()
var providers: [any AnalyticsTracking] = [FirebaseAnalyticsProvider(), CrashlyticsBreadcrumbProvider()]
#if DEBUG
providers.append(ConsoleAnalyticsProvider())
#endif
let analytics = AnalyticsService(providers: providers)
// previews and tests: pass NoopAnalytics() to the ViewModel preview(...) factory
```

**Info.plist keys:**

| Key | Value | Why |
|---|---|---|
| `FirebaseAutomaticScreenReportingEnabled` | `NO` | Auto screen tracking reports UIKit hosting controllers, not your SwiftUI screens; we log `screen_view` manually |
| `FIREBASE_ANALYTICS_COLLECTION_ENABLED` | `NO` (only if consent is required) | Start disabled; call `analytics.setCollectionEnabled(true)` after the user consents |

**Consent (GDPR/EEA):** use Firebase consent mode alongside your consent UI:

```swift
Analytics.setConsent([
    .analyticsStorage: granted ? .granted : .denied,
    .adStorage: .denied, .adUserData: .denied, .adPersonalization: .denied
])
```

Firebase Analytics does not need the App Tracking Transparency prompt unless you also collect the IDFA (i.e. link AdSupport/ads SDKs). Keep the App Store privacy label and privacy manifest consistent with what you collect.

## 8. Debugging & QA

- Add launch argument `-FIRDebugEnabled` to the Debug scheme → events appear within seconds in **Firebase Console → DebugView**. Use `-FIRDebugDisabled` to turn it off.
- `ConsoleAnalyticsProvider` prints every event in the Xcode console.
- QA checklist per release: each new screen fires `screen_view` once; each business event fires only after success; parameters within limits; no PII.

## 9. Testing tracked events

```swift
final class MockAnalytics: AnalyticsTracking, @unchecked Sendable {
    private(set) var events: [AnalyticsEvent] = []
    private(set) var screens: [AnalyticsScreen] = []
    func track(_ event: AnalyticsEvent) { events.append(event) }
    func trackScreen(_ screen: AnalyticsScreen, screenClass: String?) { screens.append(screen) }
    func setUserID(_ id: String?) {}
    func setUserProperty(_ value: String?, for property: AnalyticsUserProperty) {}
    func setCollectionEnabled(_ enabled: Bool) {}
}

@Test @MainActor func addToCartTracksAfterSuccess() async {
    let analytics = MockAnalytics()
    let vm = ProductDetailViewModel(id: 1, service: MockProductService(),
                                    cart: MockCartService(), analytics: analytics)
    await vm.load()
    await vm.addToCart()
    #expect(analytics.events.contains { $0.name == "add_to_cart" })
}
```

## 10. Going deeper (optional)

- **Funnels:** design events as ordered steps (`view_item → add_to_cart → begin_checkout → purchase`, or `onboarding_step` with `step_index`) and build Funnel explorations in GA4.
- **Conversions / key events:** mark `purchase`, `sign_up`, `onboarding_completed` as key events in GA4.
- **BigQuery export:** enable for raw event-level analysis (retention cohorts, custom attribution).
- **Performance Monitoring:** `FirebasePerformance` traces for slow screens or API calls, wrapped the same way behind a protocol.
- **Default parameters:** `Analytics.setDefaultEventParameters(["app_env": "prod"])` to tag every event.
