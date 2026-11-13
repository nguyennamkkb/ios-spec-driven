# Folder Structure

Organize **by feature**, with only 4 top-level groups. Clear enough for apps with 5–50 screens, without jumping across 6 folders to edit one screen.

```
MyApp/
├── App/                        # Entry point + wiring
│   ├── MyApp.swift             # @main, creates AppContainer, injects into environment
│   ├── AppContainer.swift      # Shared services only (manual DI); feature factories live in Features/
│   ├── AppRouter.swift         # The one router: path, tab, sheet, cover; composes per-flow routes
│   ├── AppConfig.swift         # Environment config (base URL, flags)
│   └── RootView.swift          # Root TabView / NavigationStack
│
├── Core/                       # UI-independent, shared app-wide
│   ├── Networking/
│   │   ├── APIClient.swift     # URLSession async/await + decoding
│   │   ├── Endpoint.swift      # Request description
│   │   └── APIError.swift
│   ├── Services/               # Protocol + implementation (AuthService, UserService…)
│   ├── Models/                 # Codable structs shared by several features
│   ├── Storage/                # Keychain, UserDefaults keys, SwiftData @Model + schema version (one place)
│   ├── Analytics/              # (Optional) AnalyticsTracking + providers + events
│   ├── Experiments/            # (Optional) RemoteKeys + ExperimentService (A/B, flags)
│   └── Helpers/                # Logger, Haptics, Debouncer, ViewState…
│
├── DesignSystem/               # Everything shared about the UI
│   ├── Tokens/                 # AppColor, AppSpacing, AppRadius, AppFont
│   ├── Components/             # AppButtonStyle, AppTextField, CardView, StateView…
│   ├── Modifiers/              # CardStyle, Compat (iOS 18/26 wrappers)…
│   └── Extensions/             # Color+Hex, View+Helpers…
│
├── Features/                   # One folder per screen/flow
│   ├── Home/
│   │   ├── HomeView.swift
│   │   ├── HomeViewModel.swift
│   │   ├── HomeRoute.swift         # Routes owned by the feature
│   │   ├── HomeFactory.swift       # Dependencies + Factory (feature-local DI)
│   │   └── Components/         # Only when Home has its own subviews
│   ├── ProductDetail/
│   └── Settings/
│
├── Resources/                  # Assets.xcassets, Localizable.xcstrings, fonts,
│                               # GoogleService-Info.plist (if Firebase)
│
└── MyAppTests/                 # Mirrors Features/ + Core/
```

## File placement rules

- **Model used by one feature only** → keep it in that feature's folder. When a second feature needs it → move it to `Core/Models/`. Exception: SwiftData `@Model` types always live in `Core/Storage/`.
- **Component used by one feature only** → `Features/X/Components/`. Used in ≥2 places → move it to `DesignSystem/Components/`.
- The **"promote on second use"** rule keeps the structure flat and prevents premature abstraction.
- One primary type per file; file name = type name. Splitting one type by responsibility into extension files (`CheckoutViewModel+Coupons.swift`) is valid and required by the size limit below.
- Name extension files `Type+Purpose.swift` (e.g. `View+Conditional.swift`).

## Hard limits

- **File size.** A View or ViewModel over ~300 lines is split by responsibility into extension files in the same folder (`CheckoutViewModel+Coupons.swift`, `+Undo.swift`); each file has one owner, so two people or agents never edit the same file.
- **Dependency direction.** `Features -> Core`, never the reverse. `Core` does not import a feature.
- **`@Model` and schema.** SwiftData `@Model` types and the schema version live in one place, `Core/Storage/`, even when one feature uses them. A model change ships with a migration test.
- **Route ownership.** Routes are per flow and owned by the feature (`HomeRoute`, `SettingsRoute`); `AppRouter` only composes them (`navigation.md` §2).
- **Shared-file budget.** Keep a list of shared files (e.g. `AppContainer`, `AppRouter`, `RootView`, `MainTabView`) of at most 4. Every plan states whether it edits one; if so, the lead does it in the skeleton before agents start.

## When the app grows (>150 files or >20k lines, or several teams)

Split into local Swift Packages: `Packages/Core`, `Packages/DesignSystem`, `Packages/Features/...`. Pure code (models, imaging, rendering; no UIKit/SwiftUI/SwiftData import where possible) goes into a local package first, because unchanged packages are not rebuilt when a feature changes. The internal folder layout stays the same, so splitting is just moving folders and adding `public`. Don't do this early.

## Folders in Xcode 16+

Use *folders* (synchronized groups) rather than *groups* so the on-disk tree matches Xcode and `project.pbxproj` conflicts drop sharply.
