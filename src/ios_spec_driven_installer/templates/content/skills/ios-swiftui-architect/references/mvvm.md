# MVVM with Observation (iOS 17+)

## Layer responsibilities

| Layer | Does | Does not |
|---|---|---|
| **View** | Render state, forward user intents to the ViewModel, animation, layout | Call APIs, do complex formatting, hold business logic |
| **ViewModel** | Own screen state, call services, map errors → messages, validate input, track business events | Import SwiftUI view types, know about a concrete navigation stack |
| **Service** | I/O: network, database, keychain. Returns plain models | Know about UI or screen state |
| **Model** | Plain `struct`, `Codable`, `Sendable`, `Identifiable`, `Hashable` | Perform network calls |

## Shared ViewState

```swift
// Core/Helpers/ViewState.swift
enum ViewState<Value> {
    case idle
    case loading
    case loaded(Value)
    case failed(String)

    var value: Value? {
        if case .loaded(let v) = self { return v }
        return nil
    }
    var isLoading: Bool {
        if case .loading = self { return true }
        return false
    }
}
```

## Standard ViewModel

```swift
// Features/ProductList/ProductListViewModel.swift
import Observation

@MainActor
@Observable
final class ProductListViewModel {
    // MARK: State (read by the View)
    private(set) var state: ViewState<[Product]> = .idle
    var searchText = ""

    // MARK: Derived
    var filtered: [Product] {
        guard let items = state.value else { return [] }
        guard !searchText.isEmpty else { return items }
        return items.filter { $0.name.localizedCaseInsensitiveContains(searchText) }
    }

    // MARK: Dependencies
    @ObservationIgnored private let service: ProductServiceProtocol

    init(service: ProductServiceProtocol) {
        self.service = service
    }

    // MARK: Intents (called by the View)
    func load() async {
        guard !state.isLoading else { return }
        state = .loading
        do {
            state = .loaded(try await service.fetchProducts())
        } catch {
            state = .failed(error.userMessage)
        }
    }

    func refresh() async {
        do { state = .loaded(try await service.fetchProducts()) }
        catch { state = .failed(error.userMessage) }
    }
}
```

Key points:
- `private(set)` on state → only the ViewModel mutates it.
- `@ObservationIgnored` on dependencies so they aren't tracked needlessly.
- Intents are `async` → the View uses `.task`/`.refreshable` directly, with automatic cancellation.
- Don't `import SwiftUI` in a ViewModel unless needed (easier to test and reuse).

## Standard View

```swift
// Features/ProductList/ProductListView.swift
import SwiftUI

struct ProductListView: View {
    @State private var viewModel: ProductListViewModel
    @Environment(AppRouter.self) private var router

    init(viewModel: ProductListViewModel) {
        _viewModel = State(initialValue: viewModel)
    }

    var body: some View {
        StateView(state: viewModel.state, retry: { await viewModel.load() }) { _ in
            List(viewModel.filtered) { product in
                Button { router.showProduct(product.id) } label: {
                    ProductRow(product: product)
                }
            }
            .refreshable { await viewModel.refresh() }
        }
        .searchable(text: $viewModel.searchText)
        .navigationTitle("Products")
        .task { await viewModel.load() }
    }
}

#Preview {
    NavigationStack {
        ProductListView(viewModel: .preview(.loaded(Product.samples)))
    }
    .environment(AppRouter())
}
```

`$viewModel.searchText` works because `@State` holding an `@Observable` yields bindings. In child views that receive the ViewModel as a parameter, use `@Bindable var viewModel`.

## Sharing state across screens

- State **of one screen** → that screen's ViewModel.
- **App-wide** state (signed-in user, cart, theme) → one `@Observable` "store" created in `AppContainer`, injected with `.environment(store)`, read with `@Environment(SessionStore.self)`.
- Don't pass a parent ViewModel more than one level down; pass the child exactly the data it needs, or a closure.

## Creating ViewModels from the container

```swift
// in the navigation destination
ProductListView(viewModel: container.productListFactory.makeViewModel())
```

Each feature owns a small `Dependencies` struct and a `Factory` in its own folder (`Features/ProductList/ProductListFactory.swift`); `AppContainer` keeps only shared services (`core-layer.md` §1). Adding a feature never edits `AppContainer.swift`.

**Previews don't touch the container.** Every ViewModel has a DEBUG `preview(...)` built from mock protocols; a View receives its ViewModel through `init` and never reads `AppContainer`. `#Preview { AppContainer.preview() }` is forbidden (allowed only in release-readiness tests): previews stay fast and a UI engineer needs no finished logic or storage.

## Forms & validation

```swift
@MainActor @Observable
final class LoginViewModel {
    var email = ""
    var password = ""
    private(set) var isSubmitting = false
    private(set) var errorMessage: String?

    var canSubmit: Bool { email.isValidEmail && password.count >= 8 && !isSubmitting }

    @ObservationIgnored private let auth: AuthServiceProtocol
    @ObservationIgnored var onSuccess: (() -> Void)?   // navigation is delegated to View/Router

    init(auth: AuthServiceProtocol) { self.auth = auth }

    func submit() async {
        isSubmitting = true; defer { isSubmitting = false }
        do { try await auth.login(email: email, password: password); onSuccess?() }
        catch { errorMessage = error.userMessage }
    }
}
```

## Proven conventions

Rules that held up across a shipped app's whole build; follow them unless the project's guide says otherwise.

- **Loading vs refreshing.** `.loading` shows only on the first read, while no snapshot exists; a refresh keeps the current `.loaded` value on screen and swaps it when the new one arrives.
- **Freshness.** Views never call `load()` from `onAppear`. They use `.task(id: container.dataRevision)`; a mutating ViewModel takes an `onChange` closure that the container wires to `dataRevision += 1`, so every screen reading that data reloads. Add a local tick for `scenePhase == .active` and day changes (`.NSCalendarDayChanged`) when the screen shows "today".
- **Auxiliary data stays outside `ViewState`.** Secondary data (`habits: [HabitDay]?`) is its own optional property; its read failure degrades to `nil` or "—" instead of failing the screen.
- **Intents vs loading.** User actions run in `Task { await viewModel.save() }`; `.task` is for loading only.
- **Pure calculators.** Aggregation, scoring and rules live in `nonisolated` case-less enums with static functions (`InsightCalculator.summary(entries:calendar:)`); the ViewModel is the only impure layer. Calendar, `now` and `UserDefaults` are injected so tests are deterministic.
- **Routes carry payloads.** Route cases hold what the destination needs (`.entryDetail(day:)`), not ids of nested models; no `pendingX` hand-off on the router (`navigation.md` §2).
- **Previews from the ViewModel.** Each ViewModel has a DEBUG `static func preview(_ state: …) -> Self` built on mock services seeded synchronously (a mock `init(stored:)`), never in an unstructured `Task`, which races the first load. `#Preview`s use only these factories and cover every row of the screen's `## States`.
- **One message queue.** Toasts go through one app-wide FIFO queue (one visible at a time, fixed durations, swipe to dismiss); tests assert the whole queue, because a follow-up toast changes it. An Undo rides on its toast: the pending delete commits when that toast stops being current, on background, on disappear, and before edit mode; durations are injectable so tests pass `.zero`.

## When you DON'T need a ViewModel

A screen that only displays data passed in, does no I/O, and has no complex state (About, static detail, components) → View + local `@State` is enough. Don't create an empty ViewModel just to look "proper".
