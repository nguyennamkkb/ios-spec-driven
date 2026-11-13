# 03 — Data layer

## Table of contents
1. Repository role
2. Model & mapping
3. Room
4. DataStore
5. Network (Retrofit/Ktor)
6. Offline-first & sync
7. Conflict strategies
8. Paging
9. Cache & refresh
10. Authentication & tokens
11. Realtime
12. File upload/download

---

## 1. Repository role
- The single public API of the data layer for one data type.
- Reads: `fun observeX(): Flow<X>`. Writes: `suspend fun updateX(...)`. Sync: `suspend fun sync(): Boolean`.
- Hides the data sources; callers don't know whether data comes from the DB or the network.
- Main-safe: switches dispatchers itself.

## 2. Model & mapping
```
NetworkBooking (DTO, @Serializable)  →  BookingEntity (Room)  →  Booking (core:model)  →  BookingUi (UI)
```
- Mapping is an extension function placed next to the source model: `fun NetworkBooking.asEntity()`.
- Don't use a DTO as an Entity: the DB schema and the API change independently.
- Small apps may merge Entity → domain model when there's no difference, but DTOs are always kept separate.
- Date/time: `kotlinx.datetime.Instant` or `java.time`; store in UTC, display per locale.
- Money: `Long` in the smallest currency unit (e.g. VND, cents) or `BigDecimal`, never `Double`.

## 3. Room
- KSP, not kapt.
- DAOs return `Flow<List<Entity>>` for reads; `@Upsert` for sync writes; `@Transaction` for operations across multiple tables.
- **Migration**: every schema change bumps the version and adds a `Migration` or `@AutoMigration`; enable `exportSchema = true`, commit the schema directory, and write `MigrationTestHelper` tests. Only use `fallbackToDestructiveMigration()` for cache data that can be re-downloaded.
- Index frequently queried columns and foreign keys.
- Relations: `@Relation` or JOIN queries returning POJOs.
- Large queries: `PagingSource` from the DAO.
- Full-text search: FTS4 entity.
- Room 3.0 (alpha 2026) targets KMP. Use stable 2.x in production until 3.0 is stable.

## 4. DataStore
- Preferences DataStore for key-value settings; Proto/Typed DataStore for structures with a schema.
- One instance per file (singleton); don't create multiple instances for the same file.
- Migrate from SharedPreferences with `SharedPreferencesMigration`.
- Handle `IOException` on reads (`catch { emit(emptyPreferences()) }`).

## 5. Network
- Retrofit + OkHttp + kotlinx.serialization (Android apps), or Ktor (KMP).
- An `XxxNetworkDataSource` interface, so you can use fakes in tests and while the backend isn't ready.
- OkHttp: reasonable timeouts (connect 15s, read 30s), interceptors that add headers, `HttpLoggingInterceptor` only in debug, HTTP cache if the API supports it.
- `ignoreUnknownKeys = true` in Json so that fields added by the backend don't crash the app.
- Nullable fields from the backend → declare them nullable or give a default; validate when mapping.
- Retry: only for idempotent operations (GET), with exponential backoff. Payment POSTs don't retry automatically; use an idempotency key instead.
- Base URL per build variant (`BuildConfig`).

## 6. Offline-first & sync

**Reads**: the UI observes Room; the Repository triggers a refresh when needed.

**Optimistic writes**:
1. Write to Room with `syncStatus = PENDING`.
2. The UI updates immediately.
3. Enqueue a WorkManager `SyncWorker` with the `NetworkType.CONNECTED` constraint.
4. The worker pushes the changes; success → `SYNCED`; permanent error → `FAILED` and shown to the user.

```kotlin
@Entity data class NoteEntity(
    @PrimaryKey val id: String,
    val content: String,
    val updatedAt: Long,
    val syncStatus: SyncStatus,
    val isDeleted: Boolean = false,
)
```

**Pull sync**: use a change list or version from the server (`?since=lastSyncVersion`) instead of reloading everything; store `lastSyncVersion` in DataStore.

WorkManager:
- `enqueueUniqueWork(name, ExistingWorkPolicy.KEEP, ...)` to avoid stacking jobs.
- Periodic sync: `PeriodicWorkRequest` at ≥15 minutes; push (FCM) to trigger immediate sync when the server has changes.
- Hilt: `@HiltWorker`.

When offline-first is **not** needed (data must always be fresh, e.g. real-time bank balance, inventory): you can still cache for fast display, but mark it "updated at..." and block actions that depend on stale data.

## 7. Conflict strategies
| Strategy | When to use |
|---|---|
| Last-write-wins (server timestamp) | Personal data, few people editing at once |
| Version/ETag; server rejects stale writes | Shared data where safety matters |
| Field-level merge | Forms with many independent fields |
| Ask the user | Important content (documents) |
| CRDT | Realtime collaboration; only when truly needed |

Record the decision in an ADR.

## 8. Paging
- Paging 3: `Pager(config, remoteMediator = ...) { dao.pagingSource() }` for offline-first (the RemoteMediator writes into Room).
- Network-only: a `PagingSource` that calls the API.
- `cachedIn(viewModelScope)`.
- Apply transformations (map, insertSeparators) before `cachedIn`.
- Moderate lists (<200 items) don't need Paging; a `Flow<List>` is simpler.

## 9. Cache & refresh
- Store `lastFetchedAt`; refresh when it passes a threshold (stale-while-revalidate): show the cache immediately and fetch new data in the background.
- Pull-to-refresh always forces a fetch.
- Image cache: Coil manages memory and disk cache.
- Limit cache size; delete old data periodically.

## 10. Authentication & tokens
- Short-lived access token + refresh token.
- An OkHttp `Authenticator` handles 401: refresh **once** using a `Mutex` so that concurrent requests don't refresh in parallel; if the refresh fails → emit a global sign-out event.
- Store tokens encrypted (see 09).
- Session state: `AuthRepository.observeSession(): Flow<Session>`; the app's root navigation is driven by this Flow.
- Sign-out: delete tokens, delete the user's DB, cancel WorkManager jobs, delete the private image cache.

```kotlin
class TokenAuthenticator @Inject constructor(
    private val tokens: TokenStore, private val authApi: AuthApi,
) : Authenticator {
    private val mutex = Mutex()
    override fun authenticate(route: Route?, response: Response): Request? = runBlocking {
        if (response.priorResponse != null) return@runBlocking null
        mutex.withLock {
            val current = tokens.accessToken()
            val sent = response.request.header("Authorization")?.removePrefix("Bearer ")
            val token = if (current != null && current != sent) current
                        else tokens.refreshToken()?.let { authApi.refresh(it) }?.also { tokens.save(it) }?.access
            token?.let { response.request.newBuilder().header("Authorization", "Bearer $it").build() }
        }
    }
}
```
`runBlocking` is acceptable here because OkHttp calls `authenticate` on its own background thread.

## 11. Realtime
- WebSocket/SSE/Firestore listener → the Repository writes into Room → the UI observes Room as usual.
- Connect per app lifecycle (process lifecycle) or per screen, using `callbackFlow` + `awaitClose`.
- Reconnect automatically with backoff; report connection status separately.

## 12. File upload/download
- Large files: WorkManager (expedited if the user is waiting), with a foreground notification showing progress.
- Image upload: compress/resize on the client first; use chunked/resumable upload if the backend supports it.
- Store downloaded files in the app's directory; use MediaStore if other apps need to display them.
