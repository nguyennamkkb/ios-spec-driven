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
                Button { router.push(.productDetail(product.id)) } label: {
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
        ProductListView(viewModel: .init(service: MockProductService()))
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
// in the AppRouter destination or RootView
ProductListView(viewModel: container.makeProductListViewModel())
```

`AppContainer` exposes `makeXViewModel()` factories → all construction lives in one file; switching mock/real implementations is a one-line change.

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

## When you DON'T need a ViewModel

A screen that only displays data passed in, does no I/O, and has no complex state (About, static detail, components) → View + local `@State` is enough. Don't create an empty ViewModel just to look "proper".
