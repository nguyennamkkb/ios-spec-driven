# Helper Classes

A helper is a utility **without screen state**, placed in `Core/Helpers/` or `Core/Storage/`. Helpers you need to replace in tests (Keychain, permissions) get a protocol; pure helpers (formatting, logging) are fine as static `enum`s.

## 1. Logger (os.Logger)

```swift
// Core/Helpers/AppLogger.swift
import OSLog

enum AppLogger {
    private static let subsystem = Bundle.main.bundleIdentifier ?? "app"
    static let app       = Logger(subsystem: subsystem, category: "app")
    static let network   = Logger(subsystem: subsystem, category: "network")
    static let ui        = Logger(subsystem: subsystem, category: "ui")
    static let storage   = Logger(subsystem: subsystem, category: "storage")
    static let analytics = Logger(subsystem: subsystem, category: "analytics")
}
// AppLogger.network.debug("GET \(url, privacy: .public)")
```

No `print` in production code. `Logger` strips debug logs from Release builds and is viewable in Console.app.

## 2. Haptics

```swift
// Core/Helpers/Haptics.swift
import UIKit

@MainActor
enum Haptics {
    static func success() { UINotificationFeedbackGenerator().notificationOccurred(.success) }
    static func error()   { UINotificationFeedbackGenerator().notificationOccurred(.error) }
    static func tap()     { UIImpactFeedbackGenerator(style: .light).impactOccurred() }
    static func select()  { UISelectionFeedbackGenerator().selectionChanged() }
}
```

In Views prefer the declarative modifier: `.sensoryFeedback(.success, trigger: viewModel.didSave)` (iOS 17).

## 3. Keychain

```swift
// Core/Storage/KeychainStore.swift
import Foundation
import Security

protocol KeychainStoring: Sendable {
    func set(_ value: String, for key: String) throws
    func get(_ key: String) -> String?
    func remove(_ key: String)
}

struct KeychainStore: KeychainStoring {
    var service = Bundle.main.bundleIdentifier ?? "app"

    func set(_ value: String, for key: String) throws {
        remove(key)
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: key,
            kSecValueData as String: Data(value.utf8),
            kSecAttrAccessible as String: kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly
        ]
        let status = SecItemAdd(query as CFDictionary, nil)
        guard status == errSecSuccess else { throw NSError(domain: NSOSStatusErrorDomain, code: Int(status)) }
    }

    func get(_ key: String) -> String? {
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: key,
            kSecReturnData as String: true,
            kSecMatchLimit as String: kSecMatchLimitOne
        ]
        var item: CFTypeRef?
        guard SecItemCopyMatching(query as CFDictionary, &item) == errSecSuccess,
              let data = item as? Data else { return nil }
        return String(data: data, encoding: .utf8)
    }

    func remove(_ key: String) {
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: key
        ]
        SecItemDelete(query as CFDictionary)
    }
}
```

## 4. UserDefaults keys

```swift
// Core/Storage/StorageKey.swift
enum StorageKey {
    static let hasOnboarded = "hasOnboarded"
    static let appTheme     = "appTheme"
}
// @AppStorage(StorageKey.hasOnboarded) private var hasOnboarded = false
```

## 5. Debouncing search (no Combine needed)

Simplest: `.task(id:)` — it cancels the previous task whenever the value changes.

```swift
.task(id: viewModel.searchText) {
    try? await Task.sleep(for: .milliseconds(400))
    guard !Task.isCancelled else { return }
    await viewModel.search()
}
```

When debouncing inside a ViewModel, inject the clock so tests run without waiting (`sleep: { _ in }`):

```swift
// Core/Helpers/Debouncer.swift
@MainActor
final class Debouncer {
    private var task: Task<Void, Never>?
    private let delay: Duration
    private let sleep: (Duration) async throws -> Void
    init(delay: Duration = .milliseconds(400),
         sleep: @escaping (Duration) async throws -> Void = { try await Task.sleep(for: $0) }) {
        self.delay = delay
        self.sleep = sleep
    }

    func run(_ action: @escaping @MainActor () async -> Void) {
        task?.cancel()
        task = Task {
            try? await sleep(delay)
            guard !Task.isCancelled else { return }
            await action()
        }
    }
}
```

## 6. Network monitor

```swift
// Core/Helpers/NetworkMonitor.swift
import Network
import Observation

@MainActor
@Observable
final class NetworkMonitor {
    private(set) var isConnected = true
    @ObservationIgnored private let monitor = NWPathMonitor()

    init() {
        monitor.pathUpdateHandler = { [weak self] path in
            Task { @MainActor in self?.isConnected = path.status == .satisfied }
        }
        monitor.start(queue: DispatchQueue(label: "NetworkMonitor"))
    }
    deinit { monitor.cancel() }
}
```

## 7. Lightweight image caching

`AsyncImage` has no persistent cache. For image-heavy apps, set `URLCache.shared = URLCache(memoryCapacity: 50_000_000, diskCapacity: 200_000_000)` in `App.init` — enough for most apps before reaching for Kingfisher/Nuke.

## 8. Other commonly needed helpers

| Helper | Suggestion |
|---|---|
| `AppInfo` | version, build, bundle ID from `Bundle.main` |
| `DeepLinkParser` | URL → `[AppRoute]` |
| `Validator` | Groups form rules, returns an optional error `String` |
| `PermissionManager` | Camera, photos, notifications — async `request()` returning `Bool` |
| `ToastCenter` | `@Observable` short app-wide messages |
| `FeatureFlags` / `Experiments` | Typed flags & A/B variants — see `experiments-ab-testing.md` |
