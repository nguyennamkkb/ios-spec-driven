# L3 — Standard

For: more than 5 files, touches shared areas (navigation, networking, persistence, auth), or another agent will implement it. Max 60 lines.
Save to `.plans/<yyyyMMdd>-<slug>.md`. In chat, show only Level, Goal, Decisions and the file path.

## Template

```
Level: L3 — <reason>

## Goal
<1–2 sentences>. Out of scope: <if any>

## Decisions
- <what is decided> — <reason, only if non-obvious>

## References
- <component kind>: same as `Path/Existing.swift`

## Signatures
// `Path/File.swift` (new | edit)
<declarations of new or changed types / protocols / public functions, no bodies>

## Order
- [ ] 1. `Path/File.swift`: <what to do> — build
- [ ] 2. ...

## Edge cases
- <specific case> → <handling; state signature impact: throws / Optional / error state>

## Constraints
- Follow the Order; build after each step and fix errors immediately.
- Do not change agreed signatures; do not edit files outside the plan. If needed → stop and ask.
- Do not touch: <forbidden files/modules>
- No new dependencies.
- When done: compare the diff against the plan and report deviations.

## Done criteria
- <specific, verifiable behavior; for important logic → write as unit tests first>
```

## Example (abridged)

```
Level: L3 — 7 files, touches networking and navigation

## Goal
Add an Order History screen loaded from `/orders` API, paginated 20 per page, opened from the Account tab.
Out of scope: cancelling orders, filtering by status.

## Decisions
- Paginate by `page` (API only supports page/size); load the next page when the last item appears.
- First-page error → error screen with retry; later-page error → keep list, show a "Retry" row at the end.
- Navigate via `Route.orderHistory` in the existing `AppRouter`.

## References
- Service: `Core/Network/ProductService.swift`
- Paginated ViewModel: `Features/Search/SearchViewModel.swift`

## Signatures
// `Core/Network/OrderService.swift` (new)
protocol OrderServicing { func fetchOrders(page: Int) async throws -> OrderPage }
// `Models/OrderPage.swift` (new)
struct OrderPage: Decodable { let items: [Order]; let hasMore: Bool }
// `Features/Orders/OrderHistoryViewModel.swift` (new)
@Observable @MainActor final class OrderHistoryViewModel
  private(set) var state: LoadState<[Order]>
  func loadFirstPage() async
  func loadNextPageIfNeeded(current: Order) async
// `App/AppRouter.swift` (edit): add case `orderHistory`

## Order
- [ ] 1. `OrderPage`, `Order` — build
- [ ] 2. `OrderService` + register in `DependencyContainer` — build
- [ ] 3. `OrderHistoryViewModel` + unit tests from Done criteria — tests pass
- [ ] 4. `OrderHistoryView`, `OrderRow` — build, check Preview
- [ ] 5. `AppRouter` + button in `AccountView` — run

## Edge cases
- Next page requested while one is loading → ignore (`isLoadingMore` flag).
- Empty list → empty state, never request page 2.

## Constraints
- (the 4 standard lines from the template)
- Do not touch `APIClient`, `LoadState`.

## Done criteria
- Page 1 returns `hasMore = false` → page 2 is never requested.
- Calling `loadNextPageIfNeeded` twice in a row → only 1 request.
- Page 2 error → existing `items` are kept.
```
