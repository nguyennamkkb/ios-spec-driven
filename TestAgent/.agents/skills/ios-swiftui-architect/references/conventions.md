# Conventions, Testing, Code Review

## Naming

| Kind | Convention | Example |
|---|---|---|
| Screen view | `<Feature>View` | `ProductListView` |
| ViewModel | `<Feature>ViewModel` | `ProductListViewModel` |
| Component | Descriptive noun | `ProductRow`, `AvatarView` |
| Service | `<Domain>Service` + `<Domain>ServiceProtocol` | `AuthService` |
| Mock | `Mock<Name>` | `MockAuthService` |
| App-wide store | `<Name>Store` | `SessionStore`, `CartStore` |
| ViewModel intent | verb | `load()`, `submit()`, `toggleFavorite(_:)` |
| Bool | `is/has/can/should` | `isLoading`, `canSubmit` |
| Analytics event | `snake_case`, object_action | `product_viewed`, `checkout_started` |
| Experiment key | `snake_case`, `exp_` prefix | `exp_paywall_layout` |

## Order inside a file

```swift
struct XView: View {
    // 1. Environment
    // 2. State / Binding / ViewModel
    // 3. Stored input properties
    // 4. init (if needed)
    // 5. body
    // 6. Private subviews (// MARK: - Subviews)
    // 7. Private functions
}
// 8. #Preview
```

## Short rules

- `private` by default; widen only when needed.
- `final class` for every class not designed for inheritance.
- `struct` for models; case-less `enum` for namespaces (`AppSpacing`).
- User-facing strings go through a String Catalog (`Localizable.xcstrings`); `Text("key")` localizes automatically.
- Don't comment what the code already says; comment *why*.
- Share one SwiftLint/SwiftFormat config when the team has more than one person.

## Testing with Swift Testing

```swift
// MyAppTests/Features/ProductListViewModelTests.swift
import Testing
@testable import MyApp

@MainActor
struct ProductListViewModelTests {
    @Test func loadSuccess() async {
        let vm = ProductListViewModel(service: MockProductService(products: Product.samples))
        await vm.load()
        #expect(vm.state.value?.count == Product.samples.count)
    }

    @Test func loadFailureShowsMessage() async {
        let vm = ProductListViewModel(service: MockProductService(error: APIError.noConnection))
        await vm.load()
        guard case .failed(let msg) = vm.state else { Issue.record("Expected failure"); return }
        #expect(msg == APIError.noConnection.errorDescription)
    }

    @Test(arguments: ["", "iph"])
    func filter(text: String) async {
        let vm = ProductListViewModel(service: MockProductService())
        await vm.load()
        vm.searchText = text
        #expect(vm.filtered.allSatisfy { text.isEmpty || $0.name.localizedCaseInsensitiveContains(text) })
    }
}
```

Testing priority: ViewModels (logic + error mapping + tracked events) > Services (decoding against sample JSON) > UI tests for critical flows (sign-in, checkout).

## SwiftUI code review checklist

**Architecture**
- [ ] Views never call services/APIs directly
- [ ] ViewModels are `@MainActor @Observable`, deps injected via init, `@ObservationIgnored` on deps
- [ ] No `.shared` singletons inside ViewModels
- [ ] Files live in the right feature folder; shared components in DesignSystem

**UI**
- [ ] No hard-coded numbers/colors — tokens only
- [ ] Lean `body`, sensible subviews; no `AnyView`
- [ ] Loading/empty/error states handled
- [ ] Dark mode, Dynamic Type, VoiceOver labels on icon buttons
- [ ] Tap targets ≥ 44 pt
- [ ] Has `#Preview`

**Concurrency & performance**
- [ ] `.task` instead of `onAppear { Task {} }`
- [ ] No `DispatchQueue.main` in new code
- [ ] Large lists use `List`/`LazyVStack` with stable IDs
- [ ] No formatters created inside `body`
- [ ] No Swift 6 concurrency warnings

**Versions**
- [ ] iOS 18/26 APIs go through `Compat.swift` wrappers

**Analytics & experiments (if enabled)**
- [ ] Screens use `.trackScreen(...)`; no direct Firebase calls in features
- [ ] Events are typed `AnalyticsEvent` cases; no PII in parameters
- [ ] Experiment variants read via `ExperimentProviding`; exposure logged once; local default defined
