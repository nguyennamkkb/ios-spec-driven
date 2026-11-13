# 05 — Modularization & Build

## Table of contents
1. When to split modules
2. Standard structure
3. Dependency rules
4. api/impl split
5. Convention plugins
6. Version catalog
7. AGP 9 — things to know
8. Build speed
9. Build variants & configuration
10. Automated quality

---

## 1. When to split modules
Benefits: faster parallel and incremental builds, clear boundaries (`internal` becomes meaningful), team ownership, reuse.
Costs: Gradle configuration, code navigation, many build files.

Split when at least one of these holds: incremental build time > ~1 minute; more than 3 developers regularly touch the same area; the code must be reused (other apps, KMP); boundaries are constantly violated.

Incremental path: 1 module + feature-based packages → split `core:*` → split `feature:*` → api/impl once large enough.

## 2. Standard structure
```
:app                       Application, MainActivity, NavDisplay wiring routes, root DI
:core:model                pure Kotlin data classes (JVM module, no Android)
:core:common               dispatcher qualifiers, Result/DataError, shared extensions
:core:designsystem         theme, components, icons
:core:ui                   composables that use domain models (UserAvatar, PriceText)
:core:data                 repository implementations + interfaces
:core:database             Room DB, DAOs, entities, migrations
:core:datastore            DataStore + serializer
:core:network              Retrofit/Ktor, DTOs, interceptors, authenticators
:core:analytics            interface + implementation (Firebase/...)
:core:testing              fakes, test rules, test data
:core:notifications
:feature:<name>           feature screens + ViewModels
:sync:work                 WorkManager sync
:benchmarks                Macrobenchmark + Baseline Profile generator
:build-logic:convention    convention plugins (included build)
```

## 3. Dependency rules
- `feature:*` → only `core:*`. **No** feature → feature dependencies.
- `core:model` → depends on nothing (except kotlinx).
- `core:data` → `core:database`, `core:network`, `core:datastore`, `core:model`.
- `app` → all features + the core modules needed for DI.
- Default to `implementation`; use `api` only when a dependency's type is exposed in the module's public API.
- Verify with the Dependency Analysis plugin or a module-graph assertion (for example, a plugin that checks the module graph in CI).

## 4. api/impl split (large projects)
```
:feature:booking:api    NavKey, public interfaces (lightweight, few dependencies)
:feature:booking:impl   screens, ViewModels, DI
```
Other features depend on `:api` → changing impl does not recompile other features.

## 5. Convention plugins
Place them in `build-logic/convention` (included build in `settings.gradle.kts`: `pluginManagement { includeBuild("build-logic") }`).

Representative plugins:
- `app.android.application`, `app.android.application.compose`
- `app.android.library`, `app.android.library.compose`
- `app.android.feature` (= library + compose + hilt + dependencies on core:ui/designsystem + standard test setup)
- `app.hilt`, `app.android.room`, `app.jvm.library`

Result: `feature/booking/build.gradle.kts` now contains only:
```kotlin
plugins { alias(libs.plugins.app.android.feature) }
android { namespace = "com.example.feature.booking" }
dependencies { implementation(projects.core.data) }
```
Full code sample: `assets/templates/build-logic/`.

## 6. Version catalog
- All versions live in `gradle/libs.versions.toml`.
- Use BOMs (Compose, Firebase, OkHttp) to keep versions in sync.
- Type-safe project accessors (`projects.core.data`) — enable with `enableFeaturePreview("TYPESAFE_PROJECT_ACCESSORS")`.
- Renovate/Dependabot automatically open upgrade PRs; group upgrades together.

## 7. AGP 9 — things to know
- **Built-in Kotlin** is enabled by default: remove the `org.jetbrains.kotlin.android` plugin. You still need the Compose compiler plugin (`org.jetbrains.kotlin.plugin.compose`) and serialization if used.
- AGP 9 depends at runtime on **KGP ≥ 2.2.10**; JDK 17.
- **New DSL**: DSL classes only implement public interfaces; build code that uses the old internal APIs will break — this is why convention plugins should use public APIs.
- KMP: switch to the Android-KMP library plugin; do not apply `kotlin.multiplatform` together with `com.android.library/application` in one subproject.
- You can temporarily opt out (`android.builtInKotlin=false`, `android.newDsl=false`), but these flags will be removed in AGP 10 — they are only a stepping stone.
- Use the AGP Upgrade Assistant; upgrade AGP, Gradle, KGP, and compileSdk together in one PR with tests.

## 8. Build speed
- `gradle.properties`: `org.gradle.configuration-cache=true`, `org.gradle.caching=true`, `org.gradle.parallel=true`, `android.nonTransitiveRClass=true`, JVM args with enough heap (`-Xmx4g` or more, depending on the project).
- KSP instead of kapt.
- Avoid heavy logic in the configuration phase; do not read files or call the network during configuration.
- Remote build cache for CI and large teams.
- Build scan to find slow tasks.
- Debug builds: disable R8, disable PNG crunching, and build only one ABI/density during development if needed.

## 9. Build variants & configuration
- Flavor `env`: `dev`, `staging`, `prod` — differing in `applicationIdSuffix`, app name, icon, and base URL.
- Build types: `debug`, `release` (+ `benchmark` for Macrobenchmark: debug-signed, minify enabled).
- Secrets: do not commit; read them from environment variables or `local.properties` at build time; remember that anything in the APK can be read.
- `BuildConfig` is enabled only when needed (`buildFeatures.buildConfig = true`).

## 10. Automated quality
- Spotless + ktlint, detekt (with baseline), Android Lint (`warningsAsErrors` for new errors, baseline for existing ones).
- Compose lint rules (for example, the Compose rule set for ktlint/detekt).
- Run in CI and in a git pre-commit hook.
