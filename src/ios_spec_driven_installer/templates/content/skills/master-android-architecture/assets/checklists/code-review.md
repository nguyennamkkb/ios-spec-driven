# Android Code Review Checklist

Severity marks: 🔴 blocks merge · 🟠 should fix before merge · 🟡 suggestion.

## Correct & safe (🔴)
- [ ] Logic matches the acceptance criteria; handles edge cases (empty, null, network errors, large data).
- [ ] No data loss: Room migrations are tested; forms survive process death.
- [ ] Does not swallow `CancellationException`; no `runBlocking` on main.
- [ ] No secrets in code; tokens are encrypted; no personal data logged.
- [ ] Permissions requested at the right time, refusal handled; components/PendingIntents declared safely.
- [ ] Non-idempotent operations (payments) are not auto-retried.
- [ ] Changing how stored data is interpreted → versioned + migration; existing projects/data display exactly as before.
- [ ] No existing feature removed or reduced outside the requested scope (diff against old behavior).
- [ ] Related tests pass on the reviewed sha; UI/nav changes were run on a device, and screens not verified are listed.

## Architecture (🟠)
- [ ] Correct layers: no API/DB calls from composables or Activities; data layer does not know about UI.
- [ ] Repository is the SSOT; UI observes Flows.
- [ ] ViewModel exposes one immutable `StateFlow<UiState>`; uses `update {}`.
- [ ] No feature → feature dependency; new dependencies are justified and in the version catalog.
- [ ] DTOs do not reach the UI.

## Lifecycle & concurrency (🟠)
- [ ] Flow collection is lifecycle-aware.
- [ ] Scope fits the work (viewModelScope / app scope / WorkManager).
- [ ] Dispatcher is injected.
- [ ] No Activity/View Context held in long-lived objects.

## Compose (🟠/🟡)
- [ ] Route/Screen separated; Screen has a Preview.
- [ ] `key` for lazy lists; no side effects in the composable body.
- [ ] Modifier is a parameter; colors/sizes come from the design system.
- [ ] Loading/empty/error states; large screens; dark mode; large font.
- [ ] Accessibility: contentDescription, 48dp touch targets.
- [ ] Navigation destination is the right kind (tab/push/cover/sheet per 15 §1); tab bar derived from the back stack; bottom buttons not covered by the tab bar/nav bar.
- [ ] Hand-written sheets pass checklist 15 §3 (measured height, nested scroll, predictive back, IME, TalkBack).
- [ ] Objects drawn on multiple surfaces share one geometry function; selection frame/hit-test use the same rect.
- [ ] Images: source classified by scheme; decoding is size-limited; heavy work off main; Transformations have a cacheKey.

## Tests (🟠)
- [ ] Unit tests for new ViewModel/Repository/logic, using fakes.
- [ ] Test names describe behavior; no tests of implementation details.
- [ ] Screenshot tests updated intentionally; new design system components (tab bar, sheet) have screenshot tests.
- [ ] Shared contracts (geometry, URL mapping, trim) have unit tests pinning the behavior.

## Maintenance (🟡)
- [ ] Names are clear; functions are short; no dead code, no TODO without a ticket.
- [ ] Strings in resources.
- [ ] Small PRs, description covers what/why, screenshots for UI changes.
