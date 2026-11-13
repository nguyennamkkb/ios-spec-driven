# 08 — Performance

## Table of contents
1. Principles
2. Startup
3. Baseline & Startup Profiles
4. Jank & Compose
5. Memory
6. ANR
7. App size
8. Battery & network
9. Production monitoring

---

## 1. Principles
Measure → find the largest bottleneck → fix → measure again. Measure on **release builds (minify enabled)** and **low-end devices**, not on debug builds or flagship devices. Compose debug builds are much slower because they are not optimized.

## 2. Startup
Reference goals: cold start < 1s on mid-range devices; Play vitals treats a cold start > 5s as slow.
- Keep `Application.onCreate` minimal: lazily initialize SDKs, and move anything not needed immediately to background work or the App Startup library.
- No synchronous I/O on the main thread during startup (reading large SharedPreferences, opening the DB).
- Splash Screen API: keep the splash with `setKeepOnScreenCondition` only until the minimum data is ready (the login session); do not wait for the network.
- First screen: show cached data first, load fresh data afterwards.
- Measure: Macrobenchmark `StartupTimingMetric`, and `reportFullyDrawn()` once real content is displayed.

## 3. Baseline & Startup Profiles
- Usually improves startup and first-scroll performance noticeably by AOT-compiling hot code paths.
- The `:benchmarks` module with `BaselineProfileRule` walks through startup and main scrolling.
- The Baseline Profile Gradle plugin generates and packages the profile automatically; re-run it when the main flows change (each major release).
- Startup Profile + R8 optimize the DEX layout.

## 4. Jank & Compose
- Measure with Macrobenchmark `FrameTimingMetric`, JankStats, and Perfetto traces.
- Compose: use keys in lazy lists, avoid excess recomposition (see 02 §4), read state inside modifier lambdas, and avoid heavy computation during composition (move it to the ViewModel or `remember(key)`).
- Images: size Coil requests to the display size, use placeholders, and do not load a 4000px original into a thumbnail.
- Avoid deeply nested layouts with `IntrinsicSize` in item lists.
- A `LazyColumn` nested inside a scroll container is a common mistake that measures every item.

## 5. Memory
- LeakCanary in debug builds.
- Common leaks: holding Activity/View/Context in singletons, listeners that are never unregistered, uncancelled coroutines holding references, Fragments keeping a binding after `onDestroyView`.
- Bitmaps: let Coil manage them; if you decode them yourself, use `inSampleSize`.
- Respond to `onTrimMemory` if you keep a large self-managed cache.
- Process death is normal: design for restoration instead of increasing the heap to avoid it.

## 6. ANR
Common causes: I/O/network/DB work on the main thread, `runBlocking` on the main thread, lock waits, heavy work in a BroadcastReceiver, third-party SDKs initialized synchronously.
- StrictMode in debug (`detectAll().penaltyLog()`).
- Read ANR traces in Play Console/Crashlytics: look for the main thread's stack.
- Use `goAsync()` in a BroadcastReceiver, or move the work to WorkManager.

## 7. App size
- Publish an AAB (Play splits it per device).
- R8 full mode + `isShrinkResources = true`.
- Use vector/WebP images; remove unused resources (Lint `UnusedResources`).
- Check libraries that pull in heavy dependencies (APK Analyzer).
- Play Feature Delivery for large, rarely used features.
- Language: use `androidResources.localeFilters` if only a few languages are supported.

## 8. Battery & network
- Batch requests; avoid polling and use push (FCM) to trigger sync.
- Use WorkManager with constraints (unmetered network, charging) for non-urgent work.
- Location: use the lowest accuracy that is sufficient, and stop updates when leaving the screen.
- Compress responses (gzip), paginate, and use the HTTP cache.
- Wake locks: avoid them; if used, they must have a timeout.

## 9. Production monitoring
- Play Console Android vitals: crash rate, ANR rate (bad-behavior thresholds that affect visibility on Play), slow startups, wake locks, battery.
- Firebase Performance or custom traces for key screens and flows.
- Set performance budgets (startup time, APK size) and check them in CI to catch regressions.
