# L4 — Full

For: large or unclear features that need vertical slicing, or when a weaker model will implement complex logic.
Consists of one overview + max 60 lines per slice + skeleton code in the project.
Save to `.plans/<yyyyMMdd>-<slug>.md` (one file, each slice is a `#` section).

## Template

```
Level: L4 — <reason>

# Overview

## Goal
<2–3 sentences>. Out of scope: <...>

## Decisions (whole feature)
- <...>

## Slices
| # | Slice | Runnable result | Depends on |
|---|---|---|---|
| 1 | <name> | <what can be seen/verified> | — |
| 2 | <name> | <...> | 1 |

## Shared constraints
- One slice at a time; start the next only when the previous meets its Done criteria.
- Build after each step; do not change signatures; do not edit files outside the plan. If needed → stop and ask.
- Only fill in bodies; remove the step comments together with `fatalError("TODO q-plan")`. No other comments.
- No new dependencies. Do not touch: <...>
- After each slice: compare the diff against the plan, report deviations.

---

# Slice 1 — <name>

## References
- <...>: same as `Path/Existing.swift`

## Skeleton created
- `Path/File.swift` (new | edit) — functions to fill: `a()`, `b()`

## Order
- [ ] 1. Fill `a()` — build
- [ ] 2. ...

## Edge cases
- <slice-specific case> → <handling>

## Done criteria
- <verifiable; for logic → unit tests written first>

# Slice 2 — ...
```

Do not copy skeleton code into the plan; the plan only points to the file and the functions to fill.

## Skeleton example

```swift
@Observable @MainActor
final class CheckoutViewModel {
    private(set) var state: CheckoutState = .idle
    private let paymentService: PaymentServicing
    private let cartStore: CartStore

    init(paymentService: PaymentServicing, cartStore: CartStore) {
        self.paymentService = paymentService
        self.cartStore = cartStore
    }

    func placeOrder() async {
        // 1. If already .processing → return (prevent double tap)
        // 2. Empty cart → state = .failed(.emptyCart), return
        // 3. state = .processing
        // 4. Call paymentService.charge with the cart total
        // 5. Success → cartStore.clear(), state = .success(orderID)
        // 6. Failure → state = .failed(mapped CheckoutError), keep the cart
        fatalError("TODO q-plan")
    }

    var canPlaceOrder: Bool {
        fatalError("TODO q-plan")
    }
}
```

Notes:
- `canPlaceOrder` is obvious → TODO only, no step comments.
- Comments say **what** to do, not near-code; max 6 steps per function.
- Signatures, properties and init are written for real; only bodies are TODO.
- The build must pass after the skeleton is created.
