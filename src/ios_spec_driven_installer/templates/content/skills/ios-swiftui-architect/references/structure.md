# Folder Structure

Organize **by feature**, with only 4 top-level groups. Clear enough for apps with 5–50 screens, without jumping across 6 folders to edit one screen.

```
MyApp/
├── App/                        # Entry point + wiring
│   ├── MyApp.swift             # @main, creates AppContainer, injects into environment
│   ├── AppContainer.swift      # Builds & owns every dependency (manual DI)
│   ├── AppRouter.swift         # NavigationPath + enum AppRoute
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
│   ├── Storage/                # Keychain, UserDefaults keys, SwiftData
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

- **Model used by one feature only** → keep it in that feature's folder. When a second feature needs it → move it to `Core/Models/`.
- **Component used by one feature only** → `Features/X/Components/`. Used in ≥2 places → move it to `DesignSystem/Components/`.
- The **"promote on second use"** rule keeps the structure flat and prevents premature abstraction.
- One primary type per file; file name = type name.
- Name extension files `Type+Purpose.swift` (e.g. `View+Conditional.swift`).

## When the app grows (>50 screens, several teams)

Only then split into local Swift Packages: `Packages/Core`, `Packages/DesignSystem`, `Packages/Features/...`. The internal folder layout stays the same, so splitting is just moving folders and adding `public`. Don't do this early.

## Folders in Xcode 16+

Use *folders* (synchronized groups) rather than *groups* so the on-disk tree matches Xcode and `project.pbxproj` conflicts drop sharply.
