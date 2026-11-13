# Mobile: iOS · Android · Flutter · React Native · KMP

## Quick identification

| Platform | Signs | Further checks |
|---|---|---|
| iOS native | `*.xcodeproj`, `*.xcworkspace`, `Package.swift`, `Podfile`, `Cartfile` | SwiftUI (`import SwiftUI`, `@main struct …: App`) or UIKit (`AppDelegate`, `*.storyboard`, `*.xib`)? Target: `IPHONEOS_DEPLOYMENT_TARGET` in `project.pbxproj` |
| Android native | `app/src/main/AndroidManifest.xml`, `settings.gradle(.kts)` | Compose (`@Composable`) or XML layouts (`res/layout`)? `minSdk/targetSdk` in `build.gradle`, version catalog `gradle/libs.versions.toml` |
| Flutter | `pubspec.yaml`, `lib/main.dart` | State mgmt: `flutter_bloc`, `riverpod`, `provider`, `get`, `mobx` in pubspec |
| React Native | `package.json` containing `react-native`, `ios/` + `android/` folders | Expo (`app.json`/`app.config.*`, `expo`) or bare? Navigation: `@react-navigation/*` / `expo-router`. State: redux, zustand, mobx, react-query |
| KMP | `shared/` or `composeApp/`, `kotlin("multiplatform")` | `commonMain` / `androidMain` / `iosMain` |

## Typical layer model

| Shared layer | iOS | Android | Flutter | React Native |
|---|---|---|---|---|
| UI | View, ViewController, Storyboard | Composable, Fragment, Activity, `res/layout` | Widget, Screen/Page | Screen, Component |
| State | ViewModel (`@Observable`/`ObservableObject`), Presenter, Reducer (TCA) | ViewModel + `StateFlow`/`LiveData`, MVI reducer | Bloc/Cubit, Notifier, Controller | hooks, store (redux slice, zustand), react-query |
| Domain | Service, UseCase, Interactor | UseCase (`domain/`) | usecase, service | services/ |
| Data | Repository, APIClient, CoreData/SwiftData, Keychain | Repository, Retrofit/Ktor, Room, DataStore | repository, dio/http, hive/drift/isar | api/, axios/fetch, AsyncStorage/MMKV |
| Navigation | NavigationStack/Router, Coordinator, Storyboard segue | Navigation component/NavGraph, Compose Navigation | go_router, auto_route, Navigator | React Navigation, expo-router |
| Wiring/DI | `AppContainer`, Swinject, Factory, Resolver | Hilt/Dagger (`@Module`), Koin | get_it, injectable, riverpod providers | Context providers, `App.tsx` |

## What to read first (in order)

1. Entry: `@main App` / `AppDelegate`+`SceneDelegate` · `Application` class + `MainActivity` + `AndroidManifest.xml` · `lib/main.dart` · `index.js`/`App.tsx`.
2. Composition root/DI (table above).
3. Root navigation: TabView/root router, NavGraph, go_router config, navigator stacks → **this directly yields the screen list = the feature list for L4**.
4. Shared network layer: API client, interceptors (auth, token refresh, logging), per-environment base URL configuration.
5. One representative screen spanning all layers (L5).
6. Build configuration: schemes/xcconfig (iOS), build variants/flavors + `buildConfigField` (Android), `--dart-define`/flavors (Flutter), `.env` + `react-native-config` (RN).

## Useful commands (read-only / safe)

```bash
# iOS
xcodebuild -list -workspace *.xcworkspace          # schemes, configurations
grep -m3 IPHONEOS_DEPLOYMENT_TARGET */project.pbxproj
grep -rl "import UIKit" --include=*.swift . | wc -l; grep -rl "import SwiftUI" --include=*.swift . | wc -l   # UIKit/SwiftUI ratio
grep -rn "ObservableObject\|@Observable" --include=*.swift . | wc -l
# Android
./gradlew projects ; ./gradlew :app:tasks --group=build     # needs JDK; listing only
grep -rn "minSdk\|targetSdk\|compileSdk" --include=*.gradle* .
# Flutter
flutter --version ; grep -A40 "^dependencies:" pubspec.yaml
# RN
cat package.json | grep -E '"(react-native|expo|react)"'; ls ios/Podfile android/app/build.gradle
```
Real builds/tests (if the environment supports them): `xcodebuild test`, `./gradlew testDebugUnitTest`, `flutter test`, `npm test`. Do **not** run upload `fastlane` lanes, `pod update`, or `flutter pub upgrade`.

## Sample flow trace

Tap a button on the home screen → handler in the View → intent function in the ViewModel/Bloc → UseCase/Service → Repository → API client (interceptor attaches token) → decode model → map errors → update state → View re-renders. Pay special attention to: the **token refresh / 401** flow, **deep links / push notifications opening screens**, and **app launch (splash → login check → root)**.

## Type-specific risks

- Two mixed UI generations (UIKit + SwiftUI, XML + Compose) — record which part uses what; which side should new code follow?
- Shared global state (singleton `.shared`, Kotlin `object`, global store) — unpredictable side effects.
- Threading: UI updates off the main thread, scattered `DispatchQueue.main.async`, `GlobalScope`, `runBlocking`.
- Old targets/SDKs blocking new APIs; Swift 6 strict concurrency not enabled or only partially enabled.
- Secrets in the app: API keys in `Info.plist`, `google-services.json`, `GoogleService-Info.plist` (normally present), payment keys (abnormal).
- Auto-generated code (SwiftGen, R.swift, build_runner `*.g.dart`, `*.freezed.dart`) — never edit by hand; find the regeneration command.
- Native-module dependencies (RN/Flutter) — a JS/Dart-side fix may also require changes in `ios/` and `android/`.
- Feature flags / remote config / A/B tests controlling which screens appear.

## When moving on to writing code

iOS SwiftUI → the `master-swiftui-architecture` skill may apply, but the RECON *Extracted conventions* section wins on conflicts (target, `ObservableObject` vs `@Observable`, folder structure, existing DI).
