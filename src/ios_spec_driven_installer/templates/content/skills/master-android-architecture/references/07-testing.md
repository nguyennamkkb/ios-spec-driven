# 07 — Testing

## Table of contents
1. Strategy
2. Fakes over mocks
3. Testing ViewModels
4. Testing Flow
5. Testing Repository & Room
6. Compose UI testing
7. Screenshot testing
8. DB migration testing
9. E2E & devices
10. Testing in CI
11. What to test first when time is short

---

## 1. Strategy
| Layer | Share | Runs on | Tools |
|---|---|---|---|
| Unit (model, use case, ViewModel, repository, mapper) | ~70% | JVM | JUnit, Turbine, Truth/AssertK, coroutines-test |
| Integration (Room, DataStore, Robolectric) | ~20% | JVM/Robolectric | Room in-memory, Robolectric |
| UI & screenshot | ~10% | JVM (Robolectric) or device | Compose UI test, Roborazzi/Paparazzi |
| E2E | A few critical flows | Device/Gradle Managed Devices | Compose test / UI Automator |

Test **behavior** (observable input → output), not implementation details.

## 2. Fakes over mocks
```kotlin
class FakeBookingRepository : BookingRepository {
    private val bookings = MutableStateFlow<List<Booking>>(emptyList())
    var shouldFail = false
    fun emit(list: List<Booking>) { bookings.value = list }
    override fun observeBookings() = bookings
    override suspend fun cancel(id: String): Result<Unit> =
        if (shouldFail) Result.failure(DataException(DataError.NoConnection))
        else { bookings.update { l -> l.filterNot { it.id == id } }; Result.success(Unit) }
}
```
- Put fakes in `core:testing` so every module can share them.
- Use mocks (MockK) only for third-party libraries that are hard to fake, or to verify interactions that truly matter (for example, that analytics was called).

## 3. Testing ViewModels
```kotlin
class MainDispatcherRule(val dispatcher: TestDispatcher = UnconfinedTestDispatcher()) : TestWatcher() {
    override fun starting(d: Description) = Dispatchers.setMain(dispatcher)
    override fun finished(d: Description) = Dispatchers.resetMain()
}

class BookingViewModelTest {
    @get:Rule val mainRule = MainDispatcherRule()
    private val repo = FakeBookingRepository()
    private lateinit var vm: BookingViewModel

    @Before fun setUp() { vm = BookingViewModel(repo) }

    @Test fun `shows list when repository has data`() = runTest {
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        repo.emit(listOf(sampleBooking))
        assertThat(vm.uiState.value).isInstanceOf(BookingUiState.Success::class.java)
    }

    @Test fun `cancel error shows message`() = runTest {
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.uiState.collect() }
        repo.shouldFail = true
        vm.onAction(BookingAction.Cancel("1"))
        assertThat((vm.uiState.value as BookingUiState.Success).userMessage).isNotNull()
    }
}
```
Note: a StateFlow using `WhileSubscribed` will not run without a collector — collect it in `backgroundScope`.

## 4. Testing Flow with Turbine
```kotlin
repo.observeBookings().test {
    assertThat(awaitItem()).isEmpty()
    repo.emit(listOf(sampleBooking))
    assertThat(awaitItem()).hasSize(1)
    cancelAndIgnoreRemainingEvents()
}
```
Debounce/delay: use `advanceTimeBy(300)` inside `runTest` with a `StandardTestDispatcher`.

## 5. Repository & Room
- Offline-first repository: use the real DAO on Room in-memory (Robolectric) + a fake network data source → verifies the correct sync behavior.
- DAO: `Room.inMemoryDatabaseBuilder(context, AppDb::class.java).allowMainThreadQueries()`.
- Test the branches: a network error keeps the cache, new data overwrites old data, soft deletes are synced.

## 6. Compose UI testing
```kotlin
@get:Rule val compose = createComposeRule()
@Test fun confirmButtonDisabledWhileSubmitting() {
    compose.setContent { AppTheme { CheckoutScreen(state = CheckoutUiState(isSubmitting = true), onAction = {}) } }
    compose.onNodeWithText("Confirm").assertIsNotEnabled()
}
```
- Test the `Screen` (stateless) with fake state — no ViewModel needed.
- Find nodes by text/contentDescription (this also tests accessibility); use `testTag` when there is no other way.
- Run on the JVM with Robolectric for speed.

## 7. Screenshot testing
- Roborazzi (JVM, can be generated from `@Preview`) or Paparazzi.
- Coverage: design system components, main screens in light/dark, large font, compact/expanded sizes.
- Reference images are committed to the repo; CI compares them; update images deliberately within a PR.

## 8. DB migration testing
```kotlin
@get:Rule val helper = MigrationTestHelper(InstrumentationRegistry.getInstrumentation(), AppDb::class.java)
@Test fun migrate3To4() {
    helper.createDatabase(DB, 3).apply { execSQL("INSERT INTO ..."); close() }
    helper.runMigrationsAndValidate(DB, 4, true, MIGRATION_3_4)
}
```
Each migration gets its own test. Losing user data is the most severe possible bug.

## 9. E2E
- 3-5 flows: open app → sign in → main revenue flow → sign out.
- Mock server (MockWebServer) or a stable staging environment.
- Gradle Managed Devices so CI creates emulators automatically.
- Do not let E2E tests be flaky: flaky tests are quarantined and fixed within the sprint.

## 10. CI
- Every PR: unit + Robolectric + screenshot tests (fast, JVM).
- Nightly or before a release: device tests, Macrobenchmark.
- Report coverage to observe trends; do not set hard thresholds that encourage junk tests.

## 11. What to test first when time is short
1. DB migrations.
2. Logic for money, prices, promotions, and access permissions.
3. Offline sync and conflict resolution.
4. ViewModel of the main revenue flow.
5. Mappers from the API (the backend changes often).
