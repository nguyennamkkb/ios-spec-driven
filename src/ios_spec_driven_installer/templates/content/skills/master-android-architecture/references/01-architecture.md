# 01 — Application Architecture

## Table of contents
1. Big picture
2. Principles and reasons
3. UI layer & state modeling
4. Domain layer — when needed
5. Data layer (summary, details in 03)
6. Cross-layer error model
7. Dependency Injection
8. Navigation
9. MVVM, MVI or hybrid?
10. Complete feature pattern
11. Quick decisions

---

## 1. Big picture

```
┌──────────── UI layer ────────────┐
│ Route (gets ViewModel)           │
│ Screen(state, onAction) — pure   │
│ ViewModel: StateFlow<UiState>    │
└──────────────▲───────┬───────────┘
        state  │       │ action/event
┌──────────────┴───────▼───────────┐
│ Domain (UseCase) — optional      │
└──────────────▲───────┬───────────┘
┌──────────────┴───────▼───────────┐
│ Data: Repository (SSOT)          │
│  ├─ Local: Room / DataStore      │
│  └─ Remote: Retrofit / Ktor      │
└──────────────────────────────────┘
```

Reference standard: the **Now in Android** repo (Google) — Compose, multi-module, Hilt, offline-first.

## 2. Principles and reasons

| Principle | Why | How it shows up in code |
|---|---|---|
| Separation of concerns | Activity/Fragment are managed by the OS and can be destroyed at any time | No business logic in Activity; Activity only calls `setContent { AppRoot() }` |
| Drive UI from persistent model | Process death, unstable network | UI observes Room through the Repository |
| Single source of truth | Avoids mismatched data | Only the Repository writes; UI keeps no editable copy |
| UDF | Easy to reason about, easy to test | State goes down, actions go up |
| Lower layers don't know upper layers | Changing the UI doesn't affect data | Data layer doesn't import `androidx.compose` and doesn't know `UiState` |

## 3. UI layer & state modeling

### 3.1 Choosing the UiState shape

**Sealed (screens whose states are mutually exclusive):**
```kotlin
sealed interface ProfileUiState {
    data object Loading : ProfileUiState
    data class Success(val profile: ProfileUi) : ProfileUiState
    data class Error(val message: UiText, val canRetry: Boolean) : ProfileUiState
}
```

**Flat data class (screens with many independent parts, e.g. forms, dashboards):**
```kotlin
data class CheckoutUiState(
    val items: ImmutableList<CartItemUi> = persistentListOf(),
    val promoCode: String = "",
    val promoError: UiText? = null,
    val isSubmitting: Boolean = false,
    val userMessage: UiText? = null,
) {
    val canSubmit: Boolean get() = items.isNotEmpty() && !isSubmitting
}
```

Selection rule: if "loading" and "has stale data" can happen at the same time (pull-to-refresh), use a flat data class or `Success(isRefreshing=true)`. Don't force a sealed type that makes the screen flicker back to Loading on refresh.

### 3.2 Creating state in the ViewModel

Prefer **deriving state from source Flows** with `combine` + `stateIn` instead of scattered hand-edited `MutableStateFlow`s:

```kotlin
val uiState: StateFlow<FeedUiState> = combine(
    repo.observeFeed(),
    userPrefs.observe(),
    isRefreshing,
) { feed, prefs, refreshing -> FeedUiState(feed.toUi(prefs), refreshing) }
    .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), FeedUiState())
```

- `WhileSubscribed(5_000)`: keeps upstream alive across configuration changes (screen rotation under 5s) but stops when the app goes to the background.
- Use `MutableStateFlow` + `update { }` for purely UI-local state (text being typed, open dialogs).
- Don't `launch` a collector in `init` to push values into a `MutableStateFlow` when `stateIn` can do it. That risks leaks and loss of lifecycle control.

### 3.3 One-time events (navigation, snackbar)

Priority order:
1. **Handle it directly in the UI** if no logic is needed (tap button → navigate).
2. **Model it as state** plus a consume function:
   ```kotlin
   data class UiState(val navigateToOrder: String? = null)
   fun onNavigated() = _state.update { it.copy(navigateToOrder = null) }
   ```
   ```kotlin
   LaunchedEffect(state.navigateToOrder) {
       state.navigateToOrder?.let { onOrderCreated(it); viewModel.onNavigated() }
   }
   ```
3. `Channel(BUFFERED)` + `receiveAsFlow()` only when the team has accepted the risk of rarely losing an event; collect with `LaunchedEffect` using `Dispatchers.Main.immediate`.

Don't use `SharedFlow(replay=0)` for important events.

### 3.4 State surviving process death
- IDs, filters, and form content being typed → `SavedStateHandle` (`savedStateHandle.getStateFlow("query", "")`).
- Pure UI state (scroll position, tabs) → `rememberSaveable`.
- Large data → database, not the Bundle.

### 3.5 Display text from the ViewModel
```kotlin
sealed interface UiText {
    data class Res(@StringRes val id: Int, val args: List<Any> = emptyList()) : UiText
    data class Raw(val value: String) : UiText
}
@Composable fun UiText.asString(): String = when (this) {
    is UiText.Res -> stringResource(id, *args.toTypedArray())
    is UiText.Raw -> value
}
```
The ViewModel does not hold a `Context`.

## 4. Domain layer — when needed

Add a UseCase when **at least one** of these is true:
- The logic is used in ≥2 ViewModels.
- It combines ≥2 repositories with business rules.
- The logic is complex enough to need its own tests (pricing, permission checks, promo rules).

Don't add one when it only forwards a single repository call.

```kotlin
class GetCartSummaryUseCase @Inject constructor(
    private val cart: CartRepository,
    private val promo: PromoRepository,
) {
    operator fun invoke(): Flow<CartSummary> =
        combine(cart.observeItems(), promo.observeApplied()) { items, p -> CartSummary.calculate(items, p) }
}
```
`CartSummary.calculate` is a pure function in `core:model`, so tests need no coroutines.

## 5. Data layer (summary)
- The Repository exposes `Flow<T>` for reads and `suspend fun` for writes/sync.
- Offline-first: read from Room, network writes into Room. For details, sync, paging, and tokens, see `03-data-layer.md`.

## 6. Cross-layer error model

```
Network/DB exception  →  Data layer catches & classifies  →  DataError  →  ViewModel maps  →  UiText
```

```kotlin
sealed interface DataError {
    data object NoConnection : DataError
    data object Timeout : DataError
    data object Unauthorized : DataError
    data class Server(val code: Int) : DataError
    data class Validation(val field: String, val reason: String) : DataError
    data class Unknown(val cause: Throwable) : DataError
}

class DataException(val error: DataError) : Exception()

suspend inline fun <T> safeCall(block: () -> T): Result<T> = try {
    Result.success(block())
} catch (e: CancellationException) { throw e }
catch (e: IOException) { Result.failure(DataException(DataError.NoConnection)) }
catch (e: HttpException) { Result.failure(DataException(e.toDataError())) }
```

Rules:
- Expected errors (no network, 401, validation) → return values; no crash, no crash report.
- Unexpected errors → log as non-fatal to the crash reporter, with context.
- `Unauthorized` is handled centrally (refresh token / sign out) in the network layer, not repeated in every ViewModel.
- Never swallow `CancellationException`.

## 7. Dependency Injection

| | Hilt | Koin | Manual |
|---|---|---|---|
| Compile-time checks | Yes | No (verified in tests) | Yes |
| KMP | No | Yes | Yes |
| Build cost | kapt/KSP | Low | None |
| Suitable for | Pure Android apps, medium-to-large teams | KMP, small apps | Libraries, very small apps |

Hilt conventions:
- `@Binds` interface → implementation in the `data` module.
- Qualifiers for dispatchers: `@Dispatcher(IO)`; application scope: `@ApplicationScope CoroutineScope`.
- Don't inject an `Activity` into long-lived classes.
- Tests: `@TestInstallIn` replaces modules with fakes.

## 8. Navigation

**Navigation 3** (stable 1.0, 11/2025) for new Compose projects:
- The back stack is app-owned state (`SnapshotStateList<NavKey>` / `rememberNavBackStack`).
- `NavDisplay` renders from the back stack; `entryProvider` maps keys to screens.
- Fits adaptive layouts (list-detail) and multiple back stacks per tab.

Multi-module organization:
```kotlin
@Serializable data class BookingDetailKey(val id: String) : NavKey

fun EntryProviderBuilder<NavKey>.bookingEntries(onBack: () -> Unit) {
    entry<BookingDetailKey> { key -> BookingDetailRoute(key.id, onBack) }
}

NavDisplay(backStack, onBack = { backStack.removeLastOrNull() },
    entryProvider = entryProvider { bookingEntries(...); profileEntries(...) })
```

Rules:
- Features don't call navigation directly into other features; they receive `onOpenX(id)` lambdas, and the `app` module wires them together.
- Pass IDs through the route, not large objects; the destination screen loads its own data from the repository.
- Deep links: map URI → NavKey in `app`.
- Project on a stable Nav2: no need to migrate urgently; see `13-legacy-migration.md`.
- Back: predictive back with `BackHandler`/`PredictiveBackHandler`; don't override `onBackPressed()` (target API 36).

## 9. MVVM, MVI or hybrid?

- **MVVM + UDF** (public functions on the ViewModel): the default; simple and sufficient for most screens.
- **Light MVI** (`fun onAction(action: XAction)` + `when`): screens with many interactions, a need to log/replay actions, or a team that prefers a single entry point.
- Avoid heavy MVI frameworks (custom reducer/middleware/store) unless the team is already proficient. They have a high learning cost and a small benefit on Android.

```kotlin
sealed interface CheckoutAction {
    data class PromoChanged(val code: String) : CheckoutAction
    data object ApplyPromo : CheckoutAction
    data object Submit : CheckoutAction
}
fun onAction(action: CheckoutAction) = when (action) {
    is CheckoutAction.PromoChanged -> _local.update { it.copy(promoCode = action.code, promoError = null) }
    CheckoutAction.ApplyPromo -> applyPromo()
    CheckoutAction.Submit -> submit()
}
```

## 10. Complete feature pattern
See `assets/templates/feature-module/`, which includes a full UiState, ViewModel, Route/Screen, Repository, fake, and tests.

## 11. Quick decisions

| Situation | Recommendation |
|---|---|
| New app, Android only | Kotlin + Compose + Hilt + Room + Retrofit/Ktor + Nav3 |
| iOS needed, shared logic | KMP data/domain; native UI or Compose Multiplatform |
| <10 screens, 1-2 devs | Few modules, drop the domain layer, keep UDF + Repository |
| Multiple teams | Feature api/impl, convention plugins, CODEOWNERS |
| User-created data, poor network | Offline-first + WorkManager sync + conflict strategy |
| Realtime screens (chat, prices) | Repository merges WebSocket/SSE into Room; UI still observes Room |
