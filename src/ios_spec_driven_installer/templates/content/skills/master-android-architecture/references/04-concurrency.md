# 04 — Coroutines & Flow

## Table of contents
1. Scope
2. Dispatcher
3. Cancellation
4. Error handling
5. Flow: cold, hot, StateFlow, SharedFlow
6. Common operators and pitfalls
7. Race conditions & synchronization
8. Callback → Flow
9. Quick checks during review

---

## 1. Scope
| Scope | Use for | Do not use for |
|---|---|---|
| `viewModelScope` | Work tied to the screen | Writes that must complete even if the user leaves the screen |
| `lifecycleScope` + `repeatOnLifecycle` | Collecting Flow in View/Fragment | Business logic |
| `@ApplicationScope` (inject, `SupervisorJob() + Dispatchers.Default`) | Work that must complete even after leaving the screen (saving drafts, sending analytics) | Work that must survive process death |
| WorkManager | Work that must complete even if the app is killed | Work that is immediate and driven by the UI |
| `GlobalScope` | Never | |

"Must complete" pattern:
```kotlin
class DraftRepository @Inject constructor(
    @ApplicationScope private val appScope: CoroutineScope, private val dao: DraftDao,
) {
    suspend fun save(d: Draft) = appScope.launch { dao.upsert(d) }.join()
}
```

## 2. Dispatcher
- Inject: `@Dispatcher(IO) io: CoroutineDispatcher`. In tests, replace it with `StandardTestDispatcher`.
- Room and suspend Retrofit calls are already main-safe — no need to wrap them in `withContext(IO)`, but it is needed for file I/O, manual handling of large JSON, and blocking SDKs.
- Heavy CPU work (parsing, large sorts, image encoding) → `Default`.
- `Dispatchers.IO.limitedParallelism(n)` for limited resources (for example, a manually managed SQLite DB).

## 3. Cancellation
- Cancellation is cooperative: long loops call `ensureActive()` or `yield()`.
- Do not catch `CancellationException` without rethrowing it. `runCatching` catches it too → use the helper:
  ```kotlin
  inline fun <T> runCatchingCancellable(block: () -> T): Result<T> = try {
      Result.success(block())
  } catch (e: CancellationException) { throw e } catch (e: Exception) { Result.failure(e) }
  ```
- Cleanup after cancellation: `finally { withContext(NonCancellable) { ... } }`.
- `withTimeout` throws `TimeoutCancellationException`; `withTimeoutOrNull` is safer in ordinary logic.

## 4. Error handling
- `launch`: exceptions propagate up the scope; use try/catch inside, or a `CoroutineExceptionHandler` at the root (for logging only).
- `async`: exceptions are thrown at `await()`.
- `supervisorScope` when children are independent (one child failing does not cancel the others).
- Flow: `catch { }` only catches upstream errors; place it before `stateIn`. Use `retryWhen` for transient errors.

## 5. Flow
| Type | Characteristics | Use for |
|---|---|---|
| `flow {}` (cold) | Re-runs for each collector | Data sources from a repository |
| `StateFlow` | Always has a value, conflates, distinct | Screen state |
| `SharedFlow` | Value not required, supports replay/buffer | Events broadcast to multiple places (internal bus) |
| `Channel` | Each element goes to one collector | Work queues, one-time events (use with caution) |

`stateIn` vs `shareIn`: converts cold → hot so multiple collectors share one upstream (avoids calling DB/network repeatedly).

## 6. Operators and pitfalls
- `combine` emits whenever any source changes, **but only after every source has emitted at least once** → a source that never emits leaves the UI stuck in Loading. Use `onStart { emit(default) }` if needed.
- `flatMapLatest` for search (cancels the old query when a new one arrives); combine it with `debounce(300)` + `distinctUntilChanged()`.
- `map` on a StateFlow returns a regular Flow — you need `stateIn` again.
- `distinctUntilChanged` avoids redundant UI updates when Room re-emits the same data.
- `conflate()` for fast-emitting sources (sensors) when only the latest value matters.
- `flowOn(dispatcher)` changes the dispatcher for the upstream; do not use `withContext` inside `flow {}` to emit.

Sample search pattern:
```kotlin
private val query = savedStateHandle.getStateFlow("q", "")
val results = query.debounce(300).distinctUntilChanged()
    .flatMapLatest { q -> if (q.length < 2) flowOf(emptyList()) else repo.search(q) }
    .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
```

## 7. Race conditions
- Updating StateFlow: `_state.update { it.copy(...) }` (atomic), not `_state.value = _state.value.copy(...)`.
- Preventing double taps: check whether a job is already running (`if (submitJob?.isActive == true) return`).
- Shared resources: `Mutex.withLock`, not `synchronized` inside suspend functions.
- Concurrent token refresh: Mutex + check whether the token has already changed (see 03).

## 8. Callback → Flow
```kotlin
fun LocationClient.locationUpdates(): Flow<Location> = callbackFlow {
    val cb = object : LocationCallback() {
        override fun onLocationResult(r: LocationResult) { r.lastLocation?.let { trySend(it) } }
    }
    requestUpdates(cb)
    awaitClose { removeUpdates(cb) }
}
```
One-shot (not a stream): `suspendCancellableCoroutine` + `invokeOnCancellation`.

## 9. Quick checks during review
- [ ] No `GlobalScope`, no self-created scope that is never cancelled.
- [ ] `CancellationException` is not swallowed.
- [ ] Dispatcher is injected.
- [ ] Flow collection in the UI is lifecycle-aware.
- [ ] `update {}` is used instead of read-modify-write through `.value`.
- [ ] Could any source in `combine` never emit?
- [ ] Does work that must complete run in a scope that lives long enough?
