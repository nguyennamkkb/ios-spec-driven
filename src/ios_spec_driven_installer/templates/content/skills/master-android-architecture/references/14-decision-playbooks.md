# 14 — Diagnostic & Decision Playbook

The "smart handling" section: how the lead approaches a problem when information is incomplete.

## Table of Contents
1. General diagnostic framework
2. Crash
3. ANR
4. Slow app startup
5. Scroll jank / UI lag
6. Memory leak / OOM
7. Data not updating / displayed incorrectly
8. Screen reloads / loses state
9. Bug only in release
10. Bug only on some devices
11. Slow build / build failure after upgrade
12. Background work not running
13. Technology decision framework
14. Answering "should I use X or Y?"
15. Choosing an implementation approach to prevent crashes (before writing code)

---

## 1. General diagnostic framework
1. **Collect signals**: stack trace/logcat, app version, Android version, device, frequency (% of users), which release it started in, whether it can be reproduced.
2. **Narrow down**: which release started it? (compare diffs) Which device/OS? Which flow?
3. **Probability-ranked hypotheses**: list the 2-4 most likely causes, common ones first.
4. **Cheapest verification first**: logs, breakpoints, reproduction test, Perfetto, LeakCanary.
5. **Fix the root cause**, do not mask the symptom (wrapping in try/catch that swallows the error is not a fix).
6. **Prevention**: regression test, lint rule, alert, checklist update. For new features, prevent crashes from the design stage per §15.

When the user only says "the app crashes": immediately name the 3 most common causes based on the context they gave, and ask for the specific missing information (usually the stack trace).

## 2. Crash
| Exception | Common cause | How to handle |
|---|---|---|
| `NullPointerException` / `!!` | Platform type from Java, uninitialized `lateinit`, Fragment view already destroyed | Explicit nullability, avoid `!!`, `viewLifecycleOwner` |
| `IllegalStateException: Fragment not attached` | Callback runs after Fragment is detached | Collect according to lifecycle, cancel jobs |
| `IllegalStateException` navigation | Navigating twice, back stack missing destination | Guard against double taps, check state |
| `TransactionTooLargeException` | Bundle too large (savedState, Intent extra) | Store only IDs, store large data in DB |
| `ForegroundServiceStartNotAllowedException` / FGS type | Starting FGS from background, missing type | WorkManager expedited, declare correct type |
| `SecurityException` | Missing runtime permission, PendingIntent mutability, receiver export | Check permissions, `FLAG_IMMUTABLE`, declare exported |
| `SQLiteException` / migration | Missing migration, schema mismatch | Migration + test |
| `SerializationException` | Backend returns null/missing fields | Nullable/default, `ignoreUnknownKeys`, `coerceInputValues` |
| `OutOfMemoryError` | Large bitmap, leak | See §6 |
| `ClassNotFoundException`/`NoSuchMethodError` only in release | R8 removed/renamed | Keep rules (§9) |

## 3. ANR
1. Get the ANR trace (Play Console/Crashlytics) → see what the main thread is doing.
2. Common causes: I/O/DB/network on main, `runBlocking`, `SharedPreferences.commit()`, locks waiting on other threads, SDK initialized synchronously in `Application.onCreate`, heavy BroadcastReceiver.
3. Fix: move to coroutine/background dispatcher, lazy-init SDK, `apply()` instead of `commit()`, WorkManager for receivers.
4. Prevention: StrictMode in debug, track ANR rate per release.

## 4. Slow startup
1. Measure cold start on release + low-end device (Macrobenchmark).
2. Trace (Perfetto/Studio profiler) the segment `bindApplication` → `activityStart` → first frame.
3. Culprits: SDKs initialized in `Application`, DI building a large graph immediately, synchronous file/DB reads, first screen waiting on network, missing Baseline Profile.
4. Fix in order of benefit: Baseline Profile → lazy-init SDK → stop waiting on network (show cache) → reduce work in the first Activity.

## 5. UI lag
1. Release build before concluding (debug Compose is slow).
2. Layout Inspector: abnormal recomposition count?
3. Causes: missing keys, unstable parameters, reading scroll state in composition, images not resized, computation in composition, nested lazy lists.
4. Re-measure with `FrameTimingMetric`.

## 6. Leak / OOM
1. LeakCanary shows the reference chain.
2. Culprits: static/singleton holding Activity Context, listeners not unregistered, Fragment holding binding, self-created coroutine scope, unbounded cache.
3. OOM from images: let Coil manage it, limit decode size.

## 7. Data not updating / incorrect
Check questions, in order:
1. Are there multiple sources of truth? (UI keeps a copy) → SSOT.
2. Did the write actually happen? (error swallowed, coroutine cancelled when leaving the screen → use app scope)
3. Is the Flow re-observed after the write? (DAO returns a one-shot `suspend` instead of `Flow`)
4. Is `distinctUntilChanged`/StateFlow skipping because `equals` says they are the same? (mutable list edited in place → create a new list)
5. Is `combine` stuck because one source has not emitted yet?
6. Is the cache not expired / is the server returning stale data?

## 8. Screen reloads / loses state
- Rotation reloads: loading inside a composable or a ViewModel that gets recreated (manual initialization instead of `hiltViewModel()`/`viewModel()`).
- State lost when returning from background after a long time: process death → `SavedStateHandle`.
- Scroll position lost: list temporarily empty when returning (Loading state) → keep old data during refresh.
- Test: enable "Don't keep activities", `adb shell am kill <package>` while the app is in background.

## 9. Bug only in release
- R8: classes used via reflection/serialization removed or renamed → keep rules (modern libraries usually ship consumer rules; check models using Gson/reflection).
- Reproduce: build `release` signed with debug and install on device; read the mapping file to decode the stack trace.
- Configuration differences between build types (base URL, flags, logs).
- Baseline Profile/ART is not a logic cause — do not blame it before ruling out R8.

## 10. Bug only on some devices
- Group by manufacturer/OS in Crashlytics.
- Suspects: overly aggressive battery optimization by the manufacturer (kills background work), old WebView, differing camera HAL, ROM-specific permissions, low memory, large screens/foldables.
- Direction: real devices or Firebase Test Lab; dontkillmyapp.com for background issues; handle fallback paths.

## 11. Build
- Slow: build scan → which task is slow? kapt? configuration phase? missing cache? (05 §8)
- Failure after upgrade: read the first error message (not the last); check the AGP–Gradle–KGP–JDK compatibility matrix; outdated third-party plugins are the prime suspect when moving to AGP 9.

## 12. Background work not running
- Doze/App Standby buckets defer work; manufacturer restrictions → this is the correct behavior of the system, design to tolerate delay.
- Needs exact timing (alarms, appointments): exact alarm (with appropriate permission) or server push.
- Check: `adb shell dumpsys jobscheduler`, WorkManager inspector in Studio.
- User force-stopped the app → nothing runs until the app is opened again (by design).

## 13. Technology decision framework
Score each option 1-5 on:
| Criterion | Question |
|---|---|
| Problem fit | Does it solve the real problem at hand? |
| Maturity | Is it stable? Who maintains it? Release frequency? |
| Learning cost | How long does the team take to become proficient? |
| Exit cost | If dropped, how much must be rewritten? (wrap behind an interface to reduce) |
| Ecosystem | Documentation, community, KMP/Compose compatibility? |
| Build/APK impact | How much build time and size does it add? |

Rule: alpha/beta libraries only for non-critical parts or behind an interface that can be swapped; use stable for core parts.

## 14. Answering "should I use X or Y?"
Answer structure:
1. **Default recommendation** for most cases, one sentence.
2. **When to choose the other** — specific conditions.
3. **Key trade-off**.
4. **Cost of changing your mind later** (low/high) so the user knows whether the decision is reversible.

Example: "Hilt or Koin?" → "The project is Android-only: Hilt, because DI errors are caught at compile time. If there is a plan for KMP within 6-12 months: Koin. Trade-off: Hilt increases build time, Koin errors appear at runtime (mitigated with a `verify()` test). Changing later costs a moderate amount of effort if constructor injection has been used consistently."

## 15. Choosing an implementation approach to prevent crashes (before writing code)
Use when designing or reviewing a feature, **before** any crash happens. Goal: choose an approach where that class of crash cannot occur, instead of catching it afterwards.

### 15.1 Four-step process
1. **List the break points** of the feature using table 15.2: external data (files, network, images, intents), lifecycle (rotation, process death, background), resources (memory, permissions, GMS), concurrency (double tap, race).
2. **Choose the implementation approach by priority**:
   1. *Impossible by type*: sealed type, non-null, `Result`/error state in UiState, typed routes.
   2. *Impossible by structure*: APIs that need no permission (Photo Picker), WorkManager instead of FGS, `rememberSaveable`/`SavedStateHandle` keeping only IDs.
   3. *Check before use*: check availability (ML Kit module, permissions, storage), size limits.
   4. *Catch typed errors at the I/O boundary*: `IOException`, `SecurityException`, `MlKitException` → map to domain errors, UI has an error state. Never `catch (Exception)` to swallow errors; always rethrow `CancellationException`.
3. **State the trade-off** in one line for each option that is not level 1.
4. **Prove it**: test for the error branch (fake throws an error), run with "Don't keep activities", low-RAM device/Go emulator, R8 release build.

### 15.2 Break point → safe implementation matrix
| Break point | Crash-prone way | Chosen alternative |
|---|---|---|
| Decoding user images | `BitmapFactory.decodeStream` full-res, on main | Coil/`ImageDecoder` with `size()`/`inSampleSize`, on background dispatcher, cap the long edge (e.g. 4096), `HARDWARE` config when only displaying |
| Many bitmaps on canvas | Keeping the original bitmap for each layer | Keep downscaled copies sized to the canvas, render export separately and sequentially; total memory budget based on `ActivityManager.memoryClass` |
| `content://`/file image deleted or permission revoked | Opening the URI directly at render time | Copy into app storage at import; open with `runCatching` typed to `FileNotFoundException`/`SecurityException` → placeholder |
| Navigation | `navigate()` from a callback can fire twice, hand-built string route | Typed route, guard against double taps (check `lifecycle.currentState == RESUMED`), `launchSingleTop` |
| Arguments/saved state | Passing objects/bitmaps through Bundle | Only IDs → load from Repository (avoids `TransactionTooLargeException`) |
| Process death | Keeping multi-step flow state in a singleton/variable | Room (draft) + `SavedStateHandle` holding IDs; "Don't keep activities" test |
| Saved data changed schema | Reading new field with `!!` | Room migration + default; JSON with `ignoreUnknownKeys`, nullable fields |
| JSON from server/catalog | Required non-null model | Fields with defaults, skip bad items instead of failing the whole list, fallback to bundled data |
| ML Kit / GMS | Calling directly, assuming GMS exists | `GoogleApiAvailability` + `ModuleInstallClient`; hide the feature when unavailable; timeout |
| Runtime permissions | Calling the API first, then asking | Photo Picker/SAF first; if you must ask: check `checkSelfPermission`, handle denial and partial access |
| MediaStore writes | Writing directly, no cleanup on error | `IS_PENDING=1` → write → `IS_PENDING=0`; on error delete the entry; check storage space |
| Service/background | Starting FGS from background | WorkManager (expedited), declare FGS type |
| Live wallpaper/widget | Sharing heavy editor code, no surface check | Lightweight dedicated loader, check `surfaceHolder.surface.isValid`, null-safe `lockCanvas`, release bitmaps in `onDestroy` |
| Coroutine | `GlobalScope`, `launch` without error handling in a long-lived scope | `viewModelScope`/injected scope + `CoroutineExceptionHandler` that logs, errors flow into UiState |
| Compose | `LaunchedEffect` using stale values, list index out of range | `rememberUpdatedState`, `getOrNull`, stable `key` |
| Release | Reflection/serialization not kept | Build `release` minified in CI; smoke test on the release APK |
| Native/DI libraries | Koin missing binding only surfaces when opening a screen | Test the Koin graph (`verify()`/`checkModules`) in unit tests |

### 15.3 When the user asks "how do I do X without crashing"
Answer using this template: **Main break points** (2-3) → **Chosen approach** (level 1-4 in 15.1, with reason) → **Trade-off** → **Test that proves it**. Do not suggest a global `try/catch` or `Thread.setDefaultUncaughtExceptionHandler` to "stop crashes": that hides errors, it does not prevent them.
