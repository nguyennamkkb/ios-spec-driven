# (Optional) A/B Testing & Feature Flags

Goal: launching a new experiment should be **"add one key, add one enum, write the variant UI"** — no plumbing per experiment. Firebase Remote Config + Firebase A/B Testing is the default backend, but features only see the `ExperimentProviding` protocol, so you can switch to Statsig, Optimizely, LaunchDarkly, or your own backend by writing one new source.

```
Core/Experiments/
├── RemoteKey.swift                 # RemoteValue protocol + RemoteKey<Value>
├── RemoteKeys.swift                # ★ Every flag & experiment, in one file
├── ExperimentService.swift         # ExperimentProviding + exposure + overrides
├── Sources/
│   ├── FirebaseRemoteConfigSource.swift
│   └── LocalOverrideStore.swift    # QA/debug forcing of variants
└── ExperimentDebugView.swift       # Internal menu to switch variants
```

The same system serves three purposes:

| Use | Example | Changes mid-session? |
|---|---|---|
| **A/B experiment** | Paywall layout control vs. carousel | No — fixed per session |
| **Feature flag / gradual rollout** | New checkout at 10% → 50% → 100% | No |
| **Kill switch / remote value** | Disable a broken feature, tweak a limit | Yes, via real-time updates |

## 1. Typed keys

```swift
// Core/Experiments/RemoteKey.swift
import Foundation

/// A value that can be decoded from a remote string.
protocol RemoteValue: Sendable {
    init?(remoteString: String)
    var remoteString: String { get }
}

extension Bool: RemoteValue {
    init?(remoteString: String) {
        switch remoteString.lowercased() {
        case "true", "1", "yes": self = true
        case "false", "0", "no": self = false
        default: return nil
        }
    }
    var remoteString: String { self ? "true" : "false" }
}
extension Int: RemoteValue {
    init?(remoteString: String) { self.init(remoteString) }
    var remoteString: String { String(self) }
}
extension Double: RemoteValue {
    init?(remoteString: String) { self.init(remoteString) }
    var remoteString: String { String(self) }
}
extension String: RemoteValue {
    init?(remoteString: String) { self = remoteString }
    var remoteString: String { self }
}
/// Any String-backed enum becomes a variant type by just conforming to RemoteValue.
extension RemoteValue where Self: RawRepresentable, RawValue == String {
    init?(remoteString: String) { self.init(rawValue: remoteString) }
    var remoteString: String { rawValue }
}

enum RemoteKeyKind: Sendable { case flag, experiment, value }

struct RemoteKey<Value: RemoteValue>: Sendable {
    let name: String          // must match the Remote Config parameter name
    let defaultValue: Value   // used offline, before first fetch, and when the key is missing
    let kind: RemoteKeyKind
}
```

```swift
// Core/Experiments/RemoteKeys.swift
// ★ The single place to declare flags & experiments. Review this file in every PR.

// MARK: Variant types
enum PaywallLayout: String, CaseIterable, RemoteValue { case control, carousel, singlePlan = "single_plan" }
enum OnboardingFlow: String, CaseIterable, RemoteValue { case control, short }

enum RemoteKeys {
    // MARK: Experiments  (prefix exp_, ≤ 35 chars, control = current behavior)
    /// Hypothesis: a carousel paywall raises trial starts. Primary metric: start_trial. Owner: @growth. Added 2026-10.
    static let paywallLayout = RemoteKey(name: "exp_paywall_layout", defaultValue: PaywallLayout.control, kind: .experiment)
    /// Hypothesis: a 3-step onboarding raises day-1 retention. Primary metric: onboarding_completed. Added 2026-10.
    static let onboardingFlow = RemoteKey(name: "exp_onboarding_flow", defaultValue: OnboardingFlow.control, kind: .experiment)

    // MARK: Feature flags  (prefix ff_)
    static let newCheckout = RemoteKey(name: "ff_new_checkout", defaultValue: false, kind: .flag)

    // MARK: Remote values / kill switches  (prefix rv_)
    static let maxCartItems = RemoteKey(name: "rv_max_cart_items", defaultValue: 50, kind: .value)
    static let reviewsEnabled = RemoteKey(name: "rv_reviews_enabled", defaultValue: true, kind: .value)

    /// Registry for the debug menu.
    static let allExperiments: [AnyExperimentKey] = [
        AnyExperimentKey(paywallLayout),
        AnyExperimentKey(onboardingFlow),
    ]
}

/// Type-erased experiment for listing in the debug menu.
struct AnyExperimentKey: Identifiable, Sendable {
    let name: String
    let variants: [String]
    let defaultVariant: String
    var id: String { name }

    init<V: RemoteValue & CaseIterable>(_ key: RemoteKey<V>) {
        name = key.name
        variants = V.allCases.map(\.remoteString)
        defaultVariant = key.defaultValue.remoteString
    }
}
```

**Defaults live in code**, so the app behaves correctly offline, on first launch, and if someone deletes the key in the console. The default is always the safe/current behavior (`control`, `false`).

## 2. Value sources

```swift
// Core/Experiments/Sources/RemoteValueSource.swift
protocol RemoteValueSource: Sendable {
    /// Raw string for a key, or nil if the backend has no value.
    func string(for key: String) -> String?
    /// Apply values fetched last session (instant, no network).
    func activateCached() async
    /// Fetch now and apply immediately (use only on first launch / splash).
    func fetchAndActivate(timeout: Duration) async
    /// Fetch in the background for the NEXT session (keeps the current session stable).
    func fetchForNextSession() async
}
```

```swift
// Core/Experiments/Sources/FirebaseRemoteConfigSource.swift
import FirebaseRemoteConfig

/// RemoteConfig is thread-safe internally; hence @unchecked Sendable.
final class FirebaseRemoteConfigSource: RemoteValueSource, @unchecked Sendable {
    private let remoteConfig = RemoteConfig.remoteConfig()

    init(minimumFetchInterval: TimeInterval) {
        let settings = RemoteConfigSettings()
        settings.minimumFetchInterval = minimumFetchInterval   // 0 in Debug, 3600+ in Release
        remoteConfig.configSettings = settings
    }

    func string(for key: String) -> String? {
        let value = remoteConfig.configValue(forKey: key)
        return value.source == .remote ? value.stringValue : nil   // fall back to code default otherwise
    }

    func activateCached() async { _ = try? await remoteConfig.activate() }

    func fetchAndActivate(timeout: Duration) async {
        await withTaskGroup(of: Void.self) { group in
            group.addTask { _ = try? await self.remoteConfig.fetchAndActivate() }
            group.addTask { try? await Task.sleep(for: timeout) }
            await group.next()          // whichever finishes first
            group.cancelAll()
        }
    }

    func fetchForNextSession() async { _ = try? await remoteConfig.fetch() }

    /// Real-time updates — only for kill switches / remote values, never for experiments.
    func listenForUpdates(onChange: @escaping @Sendable (Set<String>) -> Void) {
        remoteConfig.addOnConfigUpdateListener { [weak self] update, error in
            guard let self, let update, error == nil else { return }
            Task {
                _ = try? await self.remoteConfig.activate()
                onChange(update.updatedKeys)
            }
        }
    }
}
```

```swift
// Core/Experiments/Sources/LocalOverrideStore.swift
import Foundation

/// QA forcing of variants. Compiled into Debug/internal builds only.
struct LocalOverrideStore: Sendable {
    private let defaultsKey = "experiment_overrides"

    func value(for key: String) -> String? {
        #if DEBUG || INTERNAL
        (UserDefaults.standard.dictionary(forKey: defaultsKey) as? [String: String])?[key]
        #else
        nil
        #endif
    }

    func set(_ value: String?, for key: String) {
        var all = UserDefaults.standard.dictionary(forKey: defaultsKey) as? [String: String] ?? [:]
        all[key] = value
        UserDefaults.standard.set(all, forKey: defaultsKey)
    }

    func clearAll() { UserDefaults.standard.removeObject(forKey: defaultsKey) }
}
```

## 3. Experiment service (exposure built in)

```swift
// Core/Experiments/ExperimentService.swift
import os

protocol ExperimentProviding: Sendable {
    /// Returns the value and, for experiments, logs exposure once per session.
    func value<V: RemoteValue>(for key: RemoteKey<V>) -> V
    /// Same value without logging exposure (for pre-loading or logic that the user can't see).
    func peek<V: RemoteValue>(for key: RemoteKey<V>) -> V
}

final class ExperimentService: ExperimentProviding {
    private let source: RemoteValueSource
    private let overrides: LocalOverrideStore
    private let analytics: any AnalyticsTracking
    private let exposed = OSAllocatedUnfairLock<Set<String>>(initialState: [])

    init(source: RemoteValueSource, overrides: LocalOverrideStore = .init(),
         analytics: any AnalyticsTracking) {
        self.source = source
        self.overrides = overrides
        self.analytics = analytics
    }

    /// Call at launch: apply last session's values instantly, refresh for next session in background.
    func start(isFirstLaunch: Bool) async {
        if isFirstLaunch {
            await source.fetchAndActivate(timeout: .seconds(2))   // first-session experiments (onboarding)
        } else {
            await source.activateCached()
            Task.detached { [source] in await source.fetchForNextSession() }
        }
    }

    func peek<V: RemoteValue>(for key: RemoteKey<V>) -> V {
        let raw = overrides.value(for: key.name) ?? source.string(for: key.name)
        return raw.flatMap(V.init(remoteString:)) ?? key.defaultValue
    }

    func value<V: RemoteValue>(for key: RemoteKey<V>) -> V {
        let value = peek(for: key)
        if key.kind == .experiment {
            let isFirstExposure = exposed.withLock { $0.insert(key.name).inserted }
            if isFirstExposure {
                analytics.track(.experimentExposure(key: key.name, variant: value.remoteString))
            }
        }
        return value
    }
}

/// For previews & tests.
struct MockExperiments: ExperimentProviding {
    var values: [String: String] = [:]
    func value<V: RemoteValue>(for key: RemoteKey<V>) -> V { peek(for: key) }
    func peek<V: RemoteValue>(for key: RemoteKey<V>) -> V {
        values[key.name].flatMap(V.init(remoteString:)) ?? key.defaultValue
    }
}
```

Why exposure matters: users assigned to a variant who never reach the paywall dilute the results. Logging `exp_paywall_layout_seen` **at the moment the variant is shown**, and using it as the experiment's **activation event** in Firebase, means only users who actually saw the variant are counted.

## 4. Wiring

```swift
// AppContainer.live()
let analytics = AnalyticsService(providers: /* … */)
let source = FirebaseRemoteConfigSource(minimumFetchInterval: AppConfig.isProduction ? 3600 : 0)
let experiments = ExperimentService(source: source, analytics: analytics)
// previews and tests: pass MockExperiments() to the ViewModel preview(...) factory
```

```swift
// App/RootView.swift — gate the first frame on the (fast) activation step
.task {
    let isFirstLaunch = !UserDefaults.standard.bool(forKey: StorageKey.hasLaunched)
    await container.experiments.start(isFirstLaunch: isFirstLaunch)
    UserDefaults.standard.set(true, forKey: StorageKey.hasLaunched)
    isReady = true   // show splash until ready; activateCached is near-instant
}
```

Inject into ViewModels like any other dependency; optionally expose to Views via `@Entry var experiments: any ExperimentProviding = MockExperiments()`.

## 5. Implementing an experiment in a feature

```swift
// Features/Paywall/PaywallViewModel.swift
@MainActor @Observable
final class PaywallViewModel {
    let layout: PaywallLayout          // read once → stable for the screen's lifetime
    @ObservationIgnored private let analytics: any AnalyticsTracking

    init(experiments: any ExperimentProviding, analytics: any AnalyticsTracking) {
        self.layout = experiments.value(for: RemoteKeys.paywallLayout)   // logs exposure
        self.analytics = analytics
    }

    func startTrial() async {
        // … purchase logic …
        analytics.track(.custom(name: "start_trial", parameters: ["layout": .string(layout.rawValue)]))
    }
}
```

```swift
// Features/Paywall/PaywallView.swift
struct PaywallView: View {
    @State var viewModel: PaywallViewModel

    var body: some View {
        Group {
            switch viewModel.layout {
            case .control:    PaywallControlView(viewModel: viewModel)
            case .carousel:   PaywallCarouselView(viewModel: viewModel)
            case .singlePlan: PaywallSinglePlanView(viewModel: viewModel)
            }
        }
        .trackScreen(.paywall)
    }
}
```

Folder convention: variant views live in `Features/Paywall/Variants/`. The ViewModel is shared — variants differ in presentation, not business logic, so the metric is comparable.

Create the ViewModel when the screen is about to be shown (via the container factory), not at app launch — otherwise exposure is logged for users who never see the screen.

Feature flags read the same way, without exposure:

```swift
if experiments.value(for: RemoteKeys.newCheckout) { NewCheckoutView(...) } else { CheckoutView(...) }
```

## 6. QA debug menu

```swift
// Core/Experiments/ExperimentDebugView.swift  (#if DEBUG || INTERNAL)
import SwiftUI
import FirebaseInstallations

struct ExperimentDebugView: View {
    @State private var overrides = LocalOverrideStore()
    @State private var refresh = 0
    @State private var installationID = "…"

    var body: some View {
        List {
            Section("Test device") {
                Text(installationID).textSelection(.enabled).font(.footnote.monospaced())
            }
            ForEach(RemoteKeys.allExperiments) { exp in
                Section(exp.name) {
                    Picker("Variant", selection: binding(for: exp)) {
                        Text("Remote (no override)").tag(String?.none)
                        ForEach(exp.variants, id: \.self) { Text($0).tag(String?.some($0)) }
                    }
                }
            }
            Button("Clear all overrides", role: .destructive) { overrides.clearAll(); refresh += 1 }
        }
        .id(refresh)
        .navigationTitle("Experiments")
        .task { installationID = (try? await Installations.installations().installationID()) ?? "n/a" }
    }

    private func binding(for exp: AnyExperimentKey) -> Binding<String?> {
        Binding(get: { overrides.value(for: exp.name) },
                set: { overrides.set($0, for: exp.name); refresh += 1 })
    }
}
```

Open it from a hidden gesture or the Settings screen in internal builds. Overrides apply on the next screen creation; relaunch for launch-time experiments. The installation ID lets QA register the device as a **test device** in the Firebase A/B Testing console to receive a specific variant on a real build.

## 7. Experiment lifecycle (team playbook)

1. **Define** — hypothesis, primary metric (an event from `AnalyticsEvent`), guardrail metrics (crash-free users, retention), owner. Write it as the doc comment on the key.
2. **Build** — add the variant enum + `RemoteKey` in `RemoteKeys.swift`; control = current behavior; implement variants; log exposure at the point of visibility; add a ViewModel test per variant.
3. **QA** — force each variant via the debug menu; check `<key>_seen` and the metric event in DebugView.
4. **Ship** — release the app version containing the code. Experiments must target **app version ≥ that release**, otherwise older apps fall back to defaults and skew data.
5. **Launch in Firebase A/B Testing** — Remote Config experiment; parameter = key name; variants = enum raw values; targeting & percentage; goal = primary metric; activation event = `<key>_seen`.
6. **Run** — at least 1–2 full weeks (weekday/weekend cycles) and until Firebase reports a clear leader; don't stop early on a lucky day.
7. **Roll out** — apply the winner as the Remote Config default (100%).
8. **Clean up (mandatory)** — next release: delete the key, losing variant views, the enum; make the winner the only code path. Add a calendar reminder when launching; stale experiments are the main source of tech debt here.

## 8. Testing

```swift
@Test(arguments: PaywallLayout.allCases)
@MainActor func paywallUsesAssignedLayout(layout: PaywallLayout) {
    let experiments = MockExperiments(values: ["exp_paywall_layout": layout.rawValue])
    let vm = PaywallViewModel(experiments: experiments, analytics: MockAnalytics())
    #expect(vm.layout == layout)
}

// StubSource: a RemoteValueSource returning a fixed dictionary; no-op fetch/activate.
@Test func exposureLoggedOnce() {
    let analytics = MockAnalytics()
    let service = ExperimentService(source: StubSource(), analytics: analytics)
    _ = service.value(for: RemoteKeys.paywallLayout)
    _ = service.value(for: RemoteKeys.paywallLayout)
    #expect(analytics.events.filter { $0.name == "exp_paywall_layout_seen" }.count == 1)
}
```

## 9. Rules to keep it simple

- One `RemoteKeys.swift` file; no per-feature key files.
- Never read Remote Config directly from features; always `ExperimentProviding`.
- Experiments are fixed per session; only `rv_` keys may update in real time.
- Every key has a safe code default; the app must work with Remote Config disabled.
- Variants differ in UI/copy/order; keep shared business logic in one ViewModel.
- Avoid overlapping experiments on the same screen unless the backend runs them as mutually exclusive.
- Remove concluded experiments within one release cycle.
