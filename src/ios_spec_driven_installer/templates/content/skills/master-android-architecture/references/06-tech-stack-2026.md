# 06 — Tech stack & platform requirements (snapshot 11/2026)

> Re-verify on developer.android.com and Play Console Help before stating anything to users. Update this file after Google I/O (May), the stable Android release (around June), and the annual Play deadline of 31/8.

## Table of contents
1. Google Play requirements
2. Android 15-17 platform changes
3. Toolchain
4. Recommended libraries
5. Selection matrix
6. Kotlin Multiplatform
7. On-device AI and AI tools for developers
8. Annual update schedule

---

## 1. Google Play requirements
- From **31/8/2026**: new apps and updates must **target Android 16 (API 36)**. Wear OS and Automotive: API 35. The maximum extension deadline was 1/11/2026 (already passed).
- Existing apps targeting less than API 35 are not shown to new users on devices running a newer Android version than their target.
- Same deadline: **Play Billing Library ≥ 8.0.0** for apps that sell in-app purchases.
- Pattern: the target rises by one level each year, with the deadline at the end of August. The expected API 37 deadline is around 31/8/2027 — **not confirmed, verify again**.

## 2. Platform changes
**Android 15 (API 35)**
- Edge-to-edge is mandatory when targeting 35 → handle `WindowInsets`.
- Restrictions on foreground services launched from the background; new FGS types.

**Android 16 (API 36)**
- Predictive back: no longer receives `onBackPressed()`/`KEYCODE_BACK` the old way → use `OnBackPressedDispatcher`, `BackHandler`, `PredictiveBackHandler`.
- Begins ignoring orientation/resizability locks on large screens (≥600dp).

**Android 17 (API 37)** — API stable since Beta 3 (3/2026)
- Target 37: cannot opt out of orientation, resizability, or aspect-ratio constraints on large screens → adaptive UI is mandatory.
- Safer Dynamic Code Loading extended to native libraries: `.so` files loaded with `System.load()` must be read-only.
- Tighter background audio rules → use Media3 (MediaSessionService).
- New: Photo Picker customization (`PhotoPickerUiCustomizationParams`), `AlarmManager.setExactAndAllowWhileIdle` accepts `OnAlarmListener`, hybrid post-quantum (PQC) APK signing.

## 3. Toolchain
- AGP 9.x (built-in Kotlin, new DSL), Gradle 9.x, JDK 17, KGP ≥ 2.2.10.
- Kotlin 2.x (K2); the Compose compiler plugin follows the Kotlin version.
- compileSdk = targetSdk = 36 (or 37 once the team has tested it).
- Latest stable Android Studio.

## 4. Recommended libraries
| Area | Default | Notes |
|---|---|---|
| UI | Compose + Material 3 + material3-adaptive | Compose BOM |
| Navigation | Navigation 3 (1.0 stable 11/2025) | Nav2 is fine for existing code |
| DI | Hilt (Android) / Koin (KMP) | |
| Async | Coroutines + Flow | |
| DB | Room 2.x (KSP) | Room 3.0 alpha (KMP) — wait for stable |
| Prefs | DataStore | |
| Network | Retrofit + OkHttp / Ktor | kotlinx.serialization |
| Images | Coil 3 | KMP |
| Background work | WorkManager | |
| Media | Media3 | |
| Camera | CameraX | |
| Sign-in | Credential Manager (passkey, Sign in with Google) | replaces the legacy Smart Lock |
| Payments | Play Billing ≥ 8 | |
| Large lists | Paging 3 | |
| Immutable collections | kotlinx.collections.immutable | |
| Date/time | kotlinx-datetime / java.time | |
| Test | JUnit4/5, Turbine, Truth/AssertK, Robolectric, Compose UI test, Roborazzi/Paparazzi | |
| Perf | Macrobenchmark, Baseline Profile Gradle plugin, R8 | |
| Crash/analytics | Crashlytics/Analytics or Sentry | |
| Remote config | Remote Config / feature flag service | |

## 5. Selection matrix
| Question | Choose A when | Choose B when |
|---|---|---|
| Hilt vs Koin | Pure Android, want DI errors caught at compile time | KMP, prefer simplicity/fast builds |
| Retrofit vs Ktor | Pure Android, team is familiar with it | KMP |
| Room vs SQLDelight | Android-only, or Room KMP is sufficient | Want SQL-first, mature KMP |
| Nav3 vs Nav2 | New project, adaptive layouts, multiple back stacks | Existing Nav2 code works well |
| Compose vs View | Every new screen | Maintaining legacy View screens not yet due for migration |
| Native vs KMP vs Flutter/RN | Android-only, or need the maximum native experience | KMP: share logic, keep native UI; Flutter/RN: web/Dart team, identical UI on both platforms |

## 6. Kotlin Multiplatform
- Production-ready for sharing data/domain code between Android and iOS.
- Compose Multiplatform (1.10+): stable hot reload, Navigation 3 across platforms — consider it when the team is strong in Kotlin and accepts that the iOS UI is not fully native.
- Decide early, because it affects DI, network, DB, serialization, and date/time.
- Structure: `shared/` with `commonMain`, `androidMain`, `iosMain`; keep expect/actual minimal, prefer interfaces + DI.

## 7. AI
- On-device: ML Kit (OCR, barcode, face, translation), ML Kit GenAI API / Gemini Nano via AICore for summarization and rewriting — check the list of supported devices and have a fallback (server call) for unsupported devices.
- Cloud: call through your own backend (do not put model API keys in the app), or use Firebase AI Logic with App Check.
- Dev tools: agents in Android Studio, Claude Code with the repo's CLAUDE.md — always review the diff and run tests.

## 8. Annual schedule (suggested)
| Month | Task |
|---|---|
| 3-5 | Try new Android betas on the emulator, read behavior changes |
| 5 | Google I/O: update this file |
| 6-7 | Upgrade compileSdk/targetSdk, fix behavior changes, test on large screens |
| 8 | Release before 31/8 |
| Quarterly | Upgrade AGP/Kotlin/libraries in groups |
