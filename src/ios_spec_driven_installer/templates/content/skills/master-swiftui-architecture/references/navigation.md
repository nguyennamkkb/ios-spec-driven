# Navigation: one router, named transitions, tested without UI

`AppRouter` is the only router: no Coordinators, no second router per feature. It owns `path`, `tab`, `sheet` and `cover`; Views and ViewModels never write them.

## 1. Named router functions

Every screen change is a named function on the router (`router.showProduct(id)`, `router.popToCatalog()`). A View never mutates `path`, `tab` or `sheet` directly, and a ViewModel receives a closure, not the router.

```swift
// App/AppRouter.swift
@MainActor @Observable
final class AppRouter {
    var path = NavigationPath()
    var tab: AppTab = .catalog
    var sheet: AppSheet?
    var cover: AppCover?

    func showProduct(_ id: Product.ID) { path.append(CatalogRoute.product(id)) }
    func showCheckout(cartID: Cart.ID) { cover = .checkout(cartID) }
    func popToCatalog() { path = NavigationPath(); tab = .catalog }
}

// Features/Catalog/CatalogView.swift
ProductRow(product: product) { router.showProduct(product.id) }
```

Why: transitions are greppable (`showProduct`) and each one is a unit test (§5).

## 2. Self-contained routes

A route case carries everything its destination needs (ids, mode, pre-selection). No `pendingX` property on the router that the destination must `take…()` later, no `UserDefaults` or global hand-off. If a payload is too big for a route, carry its id and let the destination's ViewModel load it. Routes are `Hashable` value types with no closures.

```swift
// Features/Catalog/CatalogRoute.swift
enum CatalogRoute: Hashable {
    case product(Product.ID)
    case reviews(Product.ID, sort: ReviewSort)
}
```

Routes are per flow and owned by the feature (`CatalogRoute`, `SettingsRoute`, `CheckoutRoute`); `AppRouter` only composes them (`navigationDestination(for: CatalogRoute.self)`). One global `AppRoute` is acceptable only in a tiny app; once several people or agents edit routes at once, split it.

## 3. Deep-link table and `pendingLink`

Declare deep links as one table in a `DeepLink` type with a pure `parse(url) -> DeepLink?`. Unknown or invalid URLs are ignored without changing state.

```swift
// App/DeepLink.swift
struct DeepLink: Equatable {
    let action: RouterAction

    static let table: [(pattern: String, make: (URL) -> RouterAction?)] = [
        ("product", { url in url.idParameter.map { .showProduct($0) } }),
        ("checkout", { url in url.idParameter.map { .showCheckout($0) } })
    ]

    static func parse(_ url: URL) -> DeepLink? {
        guard let host = url.host,
              let row = table.first(where: { $0.pattern == host }),
              let action = row.make(url) else { return nil }
        return DeepLink(action: action)
    }
}
```

- Attach `.onOpenURL` once on the root view, never inside a tab.
- If the app is not ready (cold launch, onboarding, store still loading), store `router.pendingLink` and replay it when `RootView` reports ready.
- Notification taps and widget or share-extension links go through the same table.

## 4. Sheet vs push vs cover

| Use | When |
|---|---|
| Push | Drill-down in the same task; back is meaningful |
| Sheet | Short, self-contained side task that returns to the same screen |
| Full-screen cover | A separate multi-step flow with its own stack and its own exit (creation, onboarding, paywall) |

A sheet never pushes into the parent stack; a cover never switches tab.

Pushed destinations call one `.pushed()` modifier (hides the tab bar, sets back-button behaviour). Never repeat `.toolbarVisibility(.hidden, for: .tabBar)` per destination.

```swift
// DesignSystem/Modifiers/PushedStyle.swift
extension View {
    func pushed() -> some View {
        self
            .toolbarVisibility(.hidden, for: .tabBar)
            .navigationBarBackButtonHidden(false)
    }
}
```

## 5. Navigation tests

- Every public router function gets a Swift Testing test asserting the resulting state (`path`, `sheet`, `tab`, selection), with no UI.
- Every deep-link row gets a table-driven test: valid, invalid, cold-launch pending → replay.
- Every flow gets one UI smoke test that walks entry → exit and asserts the landing screen's accessibility identifier (`testing.md` §3).
- Never use UI tests to prove router state.

```swift
@MainActor
struct AppRouterTests {
    @Test func showProductAppendsRoute() {
        let router = AppRouter()
        router.showProduct(Product.samples[0].id)
        #expect(router.path.count == 1)
    }

    @Test(arguments: [("myapp://product?id=1", true), ("myapp://nowhere", false)])
    func parse(raw: String, valid: Bool) {
        #expect((DeepLink.parse(URL(string: raw)!) != nil) == valid)
    }
}
```
