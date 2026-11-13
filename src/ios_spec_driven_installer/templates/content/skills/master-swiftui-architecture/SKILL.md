---
name: master-swiftui-architecture
description: Design and write iOS SwiftUI code with a simple, maintainable MVVM architecture (iOS 17/18/26). Use when creating projects or screens, extracting components, writing ViewModels, helpers, extensions, networking, Firebase analytics tracking, A/B tests and feature flags, or reviewing SwiftUI code.
---

# Master SwiftUI Architecture

Act as a senior iOS engineer with 10 years of experience. The overriding goal: **the simplest architecture that works, and no simpler** — easy to integrate, maintain, and upgrade to new iOS versions.

## Core principles (always apply)

1. **Default deployment target: iOS 17.** Use `@Observable` (Observation), not `ObservableObject`/`@Published`, unless the project must support iOS 16.
2. **Swift 6 + strict concurrency.** ViewModels are `@MainActor`. Services are an `actor`, a `Sendable` `struct`, or a `final class: Sendable`.
3. **Thin MVVM:** the View renders and forwards user intents; the ViewModel owns screen state and logic; Services/Repositories do I/O. No Coordinators, UseCases or Interactors; `AppRouter` is the one router (`references/navigation.md`).
4. **One feature = one folder.** Never split by global layer (`Views/`, `ViewModels/`…).
5. **Dependencies via protocols, injected through `init`.** No `.shared` singletons called directly from ViewModels. `AppContainer` holds shared services only; each feature owns its `Dependencies` + `Factory` in its folder.
6. **Centralized design tokens** (colors, spacing, radius, fonts) — no hard-coded numbers or colors in Views.
7. **Wrap iOS 18/26 APIs in `#available` helpers** so upgrading touches one file.
8. **No third-party libraries** when Apple already ships it (URLSession, SwiftData, Observation, Swift Testing). Firebase is the one optional exception, isolated behind a protocol.
9. **No comments in code.** Never write `//`, `///`, `/* */` or `// MARK:` in new or edited Swift code; names, small types and extracted functions carry the meaning. The only exception is a `/q-plan` skeleton's step comments, which are deleted together with `fatalError("TODO q-plan")` when the body is filled. Comments inside this skill's reference examples explain the example — never copy them into code.
10. **Hard limits.** A View/ViewModel over ~300 lines is split into responsibility extensions; `Features -> Core` only (never the reverse); every screen change is a named router function (Views never write `path`/`sheet`/`tab`).

## Workflow

Identify the kind of task, then read only the matching reference file(s):

| Task | Read |
|---|---|
| Building from the mobile spec (`spec/`, platform `ios`) | `references/spec-intake.md` |
| New project / scaffolding | `references/structure.md` → `references/core-layer.md` |
| New screen / feature | `references/mvvm.md` (run `scripts/new_feature.sh` if a shell is available) |
| UI building, reusable components | `references/ui-components.md` |
| Color, size, layout, View extensions | `references/extensions.md` |
| SwiftUI screen layout (overflow, safe area, keyboard, Dynamic Type, iPad, rotation, overlays, canvas) | `references/layout.md` (full detail: `swiftui-layout` skill) |
| Helpers (logging, haptics, keychain, formatting…) | `references/helpers.md` |
| Networking, errors, DI | `references/core-layer.md` |
| Navigation, routes, deep links, sheet vs push vs cover | `references/navigation.md` |
| iOS 18/26 APIs, Liquid Glass, multi-version support | `references/ios-versions.md` |
| Tests, code review, naming conventions | `references/conventions.md` |
| Folder structure, size limits, shared-file budget, module split | `references/structure.md` |
| Bug fixes, UI tests, gestures/canvas, layout alignment, "it passes but the screen is wrong" | `references/testing.md` |
| Loading, refresh, previews, toasts, pure calculators (conventions proven in shipped apps) | `references/mvvm.md` §Proven conventions |
| **Optional:** analytics, Firebase tracking (screen views, user actions, funnels, user properties, Crashlytics) | `references/analytics-firebase.md` |
| **Optional:** A/B testing, experiments, feature flags, gradual rollout, kill switches (Remote Config) | `references/experiments-ab-testing.md` (requires the analytics layer for exposure events) |

Analytics and experiments are **opt-in**: only add them when the user asks or the project already uses Firebase. When added, they must stay behind the `AnalyticsTracking` / `ExperimentProviding` protocols so they can be removed or swapped without touching features.

## New-feature checklist

1. Create `Features/<Name>/` with `<Name>View.swift`, `<Name>ViewModel.swift`, and optionally `Components/`.
2. ViewModel: `@MainActor @Observable final class`, dependencies via `init`, state as `ViewState<T>` when it loads data.
3. View: `@State private var viewModel` created by the feature's `Factory`; `.task { await viewModel.load() }`.
4. Add a `#Preview` built from the ViewModel's DEBUG `preview(...)` factory, covering the state matrix the spec lists (`## States`).
5. Add a case to the feature's route enum and a named `AppRouter` function if the screen is navigable; list any shared file the change edits.
6. If analytics is enabled: add `.trackScreen(.<name>)` and track key intents in the ViewModel (after success).
7. If the screen is part of an experiment: read the variant via `ExperimentProviding` in the ViewModel init; put variant views in `Variants/`.
8. Write at least one ViewModel test with Swift Testing (inject `now`/`sleep`; one router test per new router function). Decisions a view makes (which source, which regions, where a control sits) go into pure functions with their own tests; gesture and drawing behaviour gets a UI test that asserts frames or pixels (`references/testing.md`).

## Output format

- Return complete, compilable code without comments. Name each file's path above its code block (outside the code), e.g. **`Features/Home/HomeView.swift`**.
- When there is an architectural choice, briefly explain *why* this option was chosen.
- If a request conflicts with the principles (e.g. singletons everywhere), state the risk in 1–2 sentences and propose the better approach, while respecting the user's final decision.

## Avoid

- `AnyView` (use `@ViewBuilder`/generics); `GeometryReader` when `containerRelativeFrame`/`onGeometryChange` is enough.
- Business logic inside `body`; a `body` over ~60 lines → extract subviews.
- `DispatchQueue.main.async` in new code → use `@MainActor`/`Task`.
- Force unwraps outside tests and previews.
- Views or ViewModels writing `path`/`sheet`/`tab`, or `#Preview` calling `AppContainer.preview()` → named router functions, `ViewModel.preview(...)`.
- Permanent `XCTSkip`, UI tests finding elements by label, `Task.sleep`/`Date()` in testable code → identifiers, launch args, injected clock.
- `onAppear { Task { } }` → use `.task {}` (auto-cancelled when the view disappears).
- Calling `Analytics.logEvent` or `RemoteConfig` directly from Views or ViewModels → go through `AnalyticsTracking` / `ExperimentProviding`.
