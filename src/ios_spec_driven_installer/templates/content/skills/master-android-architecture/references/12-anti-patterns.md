# 12 — Common Mistakes & Review Rubric

Use this when reviewing code, refactoring, or explaining "why not to do this". Each item: **symptom → consequence → fix**. Severity: 🔴 critical (crash, data loss, security, Play violation) · 🟠 should fix (leak, hard to maintain, performance) · 🟡 suggestion.

## Architecture
- 🟠 **God Activity/Fragment/ViewModel** (> 500 lines, calls the API directly) → cannot be tested → split by layer; one ViewModel per screen; extract use cases for reusable logic.
- 🔴 **Multiple sources of truth** (UI keeps its own list, its own cache) → data drifts, updates are lost → Repository is the SSOT; the UI only observes.
- 🟡 **Empty pass-through use case** → redundant layer → remove it and call the repository directly.
- 🟡 **Modularizing too early** → high friction → merge back; split when there is a measurable reason.
- 🟠 **Feature depends on feature** → dependency cycles, slow builds → navigation keys/lambdas passed through `app`.
- 🟡 **4-5 mapper layers per model** → wasted effort → mappers only at real boundaries.
- 🟠 **Data layer imports Compose or knows about UiState** → reversed dependency → move UI mapping into the ViewModel.

## Coroutines & Flow
- 🟠 `GlobalScope`/self-created scopes that are never cancelled → leaks, work runs after the screen closes → use the proper scope (04 §1).
- 🔴 Swallowing `CancellationException` (`runCatching`, `catch (e: Exception)`) → cannot cancel, strange behavior → rethrow.
- 🟠 `collectAsState()`/`launchWhenStarted` → collects in the background → `collectAsStateWithLifecycle`/`repeatOnLifecycle`.
- 🟡 Hardcoded `Dispatchers.IO` → hard to test → inject it.
- 🟠 One-time events via `SharedFlow(replay=0)` → lost navigation/notifications → state + consume.
- 🟠 `_state.value = _state.value.copy()` from multiple coroutines → lost updates → `update {}`.
- 🔴 `runBlocking` on the main thread → ANR → suspend.

## Compose
- 🟠 Passing the ViewModel down to child composables → hard to test/preview → state + lambdas.
- 🔴 Calling APIs or writing data in the composable body → runs repeatedly → ViewModel / `LaunchedEffect`.
- 🟠 Missing `key` in lazy lists → wrong item state, broken animations.
- 🟡 Unstable parameters causing excess recomposition → immutable types / stability config.
- 🟠 `LazyColumn` inside `Column(verticalScroll)` → crash or measures everything → one lazy list with multiple item types.
- 🟡 Hardcoded colors/sizes → inconsistency, broken dark mode → design system.

- 🟠 A hand-rolled bottom sheet that uses fixed height constants, has no nested scrolling, no predictive back, and no IME/TalkBack support → poor feel, hard to use → follow the checklist in 15 §3 or use `ModalBottomSheet`.
- 🟠 A feature reporting tab bar show/hide through callbacks → chrome out of sync after pop/process death → derive it from the back stack (15 §2).
- 🟠 The same object's size/position computed separately in the editor, preview, and export → mismatches, fixes needed in 3 places → one shared geometry function in core (15 §4).

## Lifecycle & state
- 🔴 No process-death handling for forms or multi-step flows → lost user data → `SavedStateHandle` / `rememberSaveable` / save drafts to the DB.
- 🟠 Locking portrait to avoid rotation → on Android 16/17 large screens ignore it or do not allow opting out → adaptive UI.
- 🔴 Holding an Activity `Context`/View in a singleton or companion → memory leak → use the application context.
- 🟠 A Fragment keeping its ViewBinding after `onDestroyView` → leak → set it to null in `onDestroyView`.

## Data & network
- 🟠 DTOs exposed to the UI → a backend field change breaks the UI → map in the data layer.
- 🔴 No Room migration, or destructive migration on user data → data loss → migrations + tests.
- 🟠 No offline strategy → blank screen when the network drops → cache + a light error state.
- 🔴 Automatically retrying a payment POST → charged twice → idempotency key; no automatic retry.
- 🟠 `Double` for money → rounding errors → `Long` in the smallest unit / `BigDecimal`.
- 🔴 Changing the meaning of stored fields (scale, unit, coordinate origin) without a migration → users' existing projects silently change → version + migration + tests with old fixtures (15 §5).
- 🟠 Transforming image URLs for every string → breaks `file://`/`content://` → sealed type for image sources (15 §7).
- 🟠 Trimming/scanning bitmaps on every display, with an alpha threshold that is too low → slow on weak devices, frames bloated by noise → trim once at creation, drop tiny fragments (15 §6).
- 🟠 Refresh tokens not synchronized → many concurrent refresh requests, random sign-outs → a Mutex in the Authenticator.

## Security
- 🔴 Server secrets (high-privilege API keys, signing keys) in code or BuildConfig → extracted → move them to the backend.
- 🔴 Tokens in plain SharedPreferences or logged to logcat → Keystore encryption, release logging off.
- 🔴 A `TrustManager` that accepts every certificate → eavesdropping → a correct network security config.
- 🔴 Purchase/permission checks only on the client → fraud → verify on the server.
- 🟠 Unnecessary `exported=true` components, mutable PendingIntents → exploitable → explicit and immutable.

## Build & process
- 🟡 Versions scattered around → version catalog.
- 🟠 No CI → errors accumulate → CI from day one.
- 🔴 Raising the target SDK at the last minute → rushed, production bugs, possibly unable to update the app → June-July schedule.
- 🟠 Huge PRs → superficial review → small PRs + flags.
- 🔴 Big-bang rewrite → late, hidden features lost → strangler (13).
- 🟠 Releasing to 100% immediately → bugs hit everyone → staged rollout.
- 🟡 Flaky tests left alone → the team loses trust in CI → isolate and fix them.
- 🔴 Multiple agents/people running Gradle in parallel on the same checkout → corrupted caches, false errors → separate worktrees or a build lock (16 §1).
- 🔴 Merging while smoke tests are red, or reporting "done" just because the build is green → regressions surface in users' hands → gates + emulator (16 §4, 15 §9).
- 🟠 Assigning multi-module contract changes to a weaker model, with a spec that has no "must not" section → the worker deletes features, creates odd branches → 16 §2–3.
- 🟠 Rules written only in docs while old code still violates them → add a lint rule + a cleanup task (16 §6).
- 🟡 A release never built with R8 until release day → crashes only in release → build the minified `release` variant in CI early.

## Human lessons
- Decisions that are not recorded get re-debated every 6 months → ADR.
- The first screen shapes the code culture → review it most carefully.
- Measure on users' devices, not on the developer's flagship.
- New technology is only worth using when it solves a problem the team actually has.
- A lead who writes less code but unblocks more is a good sign.

## How to present a review
```
🔴 [Data loss] CheckoutViewModel.kt:42 — form does not survive process death
   Why: a user interrupted (e.g., by a phone call) may lose all the information they entered.
   Fix: save the fields in SavedStateHandle:
   private val address = savedStateHandle.getStateFlow("address", "")
```
Open with 1-2 sentences of overall assessment (what is done well + the biggest risk), then list items by severity. Do not list more than 10 🟡 items; group them together.
