# 13 — Upgrading & Migrating Legacy Apps

## Table of contents
1. Strangler principle
2. Current-state assessment
3. Priority order
4. Java → Kotlin
5. AsyncTask/Thread/RxJava → Coroutines
6. LiveData → StateFlow
7. View/XML → Compose
8. Fragment + Nav2 → Compose + Nav3
9. Dagger/manual → Hilt
10. kapt → KSP
11. AGP 8 → AGP 9
12. Monolith → modules
13. SharedPreferences → DataStore
14. Raising target SDK

---

## 1. Strangler principle
- New code follows the new architecture; old code is migrated when it is touched or when it causes pain.
- Each step must be **releasable** and protected by tests before you change it.
- Create boundaries (interfaces) between old and new so parts can be replaced one at a time.
- Do not rewrite everything unless: the technology is no longer supported and maintenance cost exceeds rewrite cost, the business agrees, and a parallel-running plan exists.

## 2. Current-state assessment (1-3 days)
- Metrics: % Kotlin, number of View vs. Compose screens, deprecated libraries, target SDK, AGP/Kotlin versions, build time, crash rate, coverage.
- Map dependencies and "hot spots" (files changed most often + most bugs, from the git log).
- Rank by: business risk × frequency of change.

## 3. Typical priority order
1. External requirements: target SDK, Billing, Play policies.
2. Build foundation: AGP/Gradle/Kotlin, version catalog, CI.
3. Safety net: tests for main flows, crash reporting.
4. Data architecture: Repository + Flow for heavily used sources.
5. UI: Compose for new screens and for screens that change often.
6. Modularize when the build is slow.

## 4. Java → Kotlin
- New files are written in Kotlin; convert a file when you significantly edit it.
- Start with models and low layers (fewest dependencies), then move up.
- The automatic converter is a starting point: clean up `!!`, nullability, use data classes and extensions.
- Interop: `@JvmStatic`, `@JvmOverloads`, `@JvmField` while Java still calls into the code.

## 5. → Coroutines
- AsyncTask (deprecated): replace directly with `viewModelScope.launch` + suspend functions.
- RxJava: use `kotlinx-coroutines-rx3` as a bridge (`asFlow()`, `await()`, `rxSingle {}`), migrating from the lower layers upward; do not mix the two models in one class for the long term.
- Callback APIs: `suspendCancellableCoroutine` / `callbackFlow`.

## 6. LiveData → StateFlow
- ViewModel: `MutableLiveData` → `MutableStateFlow`; `Transformations.map` → `map` + `stateIn`.
- Fragments that still use Views: collect with `repeatOnLifecycle(STARTED)`; or temporarily use `asLiveData()` so the UI does not need to change right away.
- Note the difference: StateFlow requires an initial value and skips values equal to the current one (`equals`).

## 7. View → Compose
- Order: Compose design system first → new screens in Compose → simple or frequently changed screens → complex screens last.
- A Fragment hosting a `ComposeView` keeps the old navigation during the transition.
- Theme: bridge Material Components XML ↔ Compose (read the XML theme, or define it once in Compose and use it for both).
- `AndroidView` for views that do not have a Compose version yet (maps, ads).
- Write screenshot tests before migrating so you can compare visually.

## 8. Fragment + Nav2 → Compose + Nav3
- Step 1: the screens are Compose inside Fragments (keep Nav2 Fragment navigation).
- Step 2: switch to Navigation Compose, or go directly to Nav3, once most screens are Compose.
- Nav2 Compose → Nav3: add the dependency; routes implement `NavKey`; create a class that holds the back stack; replace `NavController`; move destinations from `NavHost` to `entryProvider`; replace `NavHost` with `NavDisplay`. Google provides a migration guide and recipes; an AI agent can handle the repetitive parts, but the output must be reviewed.

## 9. → Hilt
- Hilt builds on Dagger and can be adopted gradually, starting with `@HiltAndroidApp` and `@AndroidEntryPoint` on new Activities.
- Manual DI / Service Locator: create Hilt modules that provide the existing objects, then gradually move to constructor injection.

## 10. kapt → KSP
- Room, Hilt, Moshi, Glide, and others all support KSP. Migrate module by module; removing kapt entirely significantly reduces build time.

## 11. AGP 8 → AGP 9
- Use the AGP Upgrade Assistant.
- Upgrade together: Gradle 9.x, KGP ≥ 2.2.10, JDK 17, compileSdk 36.
- Remove the `org.jetbrains.kotlin.android` plugin (Kotlin is built in); update convention plugins to use the new public DSL API.
- KMP: switch to the Android-KMP library plugin.
- Blocked because a third-party plugin is not yet compatible → temporarily set `android.builtInKotlin=false` / `android.newDsl=false` and add a TODO; the opt-out is removed in AGP 10.

## 12. Monolith → modules
1. Create `build-logic` + the version catalog.
2. Extract `core:model` (pure Kotlin) — this often exposes circular dependencies that need to be removed.
3. Extract `core:designsystem`, `core:network`, `core:database`, `core:data`.
4. Extract new features into modules immediately; extract old features when convenient.
5. Measure build time before and after to prove the benefit.

## 13. SharedPreferences → DataStore
`preferencesDataStore(name, produceMigrations = { ctx -> listOf(SharedPreferencesMigration(ctx, "old_prefs")) })`. Replace synchronous main-thread reads with Flow.

## 14. Raising target SDK
1. Read the behavior-changes page for every level you cross (not just the last one).
2. Raise compileSdk first and fix warnings; then raise targetSdk.
3. Key checks: permissions, foreground services, implicit broadcasts, back navigation (36), edge-to-edge (35), large screens (36-37), native library loading (37).
4. Test on emulators running the new versions + real devices + large screens.
5. Staged rollout.
