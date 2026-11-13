# iOS 17 / 18 / 26 — Using New APIs While Staying Easy to Upgrade

## Version strategy

- **Deployment target: iOS 17** (good balance of user coverage and modern APIs: Observation, SwiftData, `#Preview`).
- iOS 18/26 APIs → wrap in **one place** (a modifier/component) with `if #available`. When the target is raised, delete the old branch in that one file instead of hunting through the project.
- Build with the latest Xcode; system components (TabView, navigation bar, toolbar, sheets) adopt Liquid Glass automatically on iOS 26.

## iOS 17 — the baseline (use by default)

| API | Use for |
|---|---|
| `@Observable`, `@Bindable`, `@Environment(Type.self)` | Replaces `ObservableObject` |
| SwiftData `@Model`, `@Query` | Local persistence |
| `#Preview` macro | Concise previews |
| `ContentUnavailableView` | Empty/error states |
| `.onChange(of:) { old, new in }` | Two-parameter form (old form deprecated) |
| `.scrollPosition(id:)`, `.scrollTargetBehavior(.paging/.viewAligned)` | Carousels, precise scrolling |
| `.containerRelativeFrame` | Container-relative sizing |
| `.sensoryFeedback` | Declarative haptics |
| `.scrollTransition`, `.visualEffect`, `PhaseAnimator`, `KeyframeAnimator` | Animation |
| `.inspector`, `.topBarLeading/Trailing` | iPad layout, toolbars |

## iOS 18 — additions

| API | Notes |
|---|---|
| `Tab("…", systemImage:) { }` + `TabView(selection:)` | New tab syntax; `.tabViewStyle(.sidebarAdaptable)` on iPad |
| `.navigationTransition(.zoom(sourceID:in:))` + `.matchedTransitionSource` | Photos-style zoom transitions |
| `@Entry` | Short Environment/FocusedValues declarations (back-deployed) |
| `@Previewable` | `@State` inside `#Preview` |
| `.onScrollGeometryChange`, `.onScrollVisibilityChange` | Scroll observation |
| `.presentationSizing(.form/.page)` | Sheet sizing |
| `MeshGradient` | Rich gradient backgrounds |
| `ControlWidget` | Control Center widgets |
| `.onGeometryChange` | Size reading (back-deployed to iOS 16) |

## iOS 26 — Liquid Glass & more

| API | Notes |
|---|---|
| `.glassEffect(_:in:)` | Glass on custom views, e.g. `.glassEffect(.regular.interactive(), in: .capsule)` |
| `GlassEffectContainer` + `.glassEffectID(_:in:)` | Group glass elements, morph during animations |
| `.buttonStyle(.glass)` / `.buttonStyle(.glassProminent)` | System glass buttons |
| `.tabBarMinimizeBehavior(.onScrollDown)` | Shrink the tab bar on scroll |
| `.tabViewBottomAccessory { }` | Accessory above the tab bar (mini player) |
| `Tab(role: .search)` | Dedicated search tab |
| `ToolbarSpacer` | Group toolbar items |
| `.backgroundExtensionEffect()` | Extend imagery under sidebars/inspectors |
| `.scrollEdgeEffectStyle(_:for:)` | Edge blur while scrolling |
| `WebView` (WebKit for SwiftUI) | No need to wrap `WKWebView` |
| `@Animatable` macro | Synthesizes `animatableData` |
| `TextEditor` + `AttributedString` | Rich text editing |

Liquid Glass design rule: glass is for the **floating control layer** (toolbars, floating buttons, tab bars), **not** primary content (lists, content cards). Remove custom backgrounds from toolbars/nav bars so the system can apply glass.

## Compatibility wrappers (`DesignSystem/Modifiers/Compat.swift`)

```swift
import SwiftUI

extension View {
    /// Glass on iOS 26, material blur on older versions.
    @ViewBuilder
    func appGlass<S: Shape>(in shape: S = Capsule(), interactive: Bool = false) -> some View {
        if #available(iOS 26, *) {
            glassEffect(interactive ? .regular.interactive() : .regular, in: shape)
        } else {
            background(.ultraThinMaterial, in: shape)
        }
    }

    /// Glass button on iOS 26, app style as fallback.
    @ViewBuilder
    func appGlassButtonStyle(prominent: Bool = false) -> some View {
        if #available(iOS 26, *) {
            if prominent { buttonStyle(.glassProminent) } else { buttonStyle(.glass) }
        } else {
            buttonStyle(prominent ? AppButtonStyle.appPrimary : AppButtonStyle.appSecondary)
        }
    }

    @ViewBuilder
    func appMinimizeTabBarOnScroll() -> some View {
        if #available(iOS 26, *) { tabBarMinimizeBehavior(.onScrollDown) } else { self }
    }

    /// Zoom transition on iOS 18+, default push on iOS 17.
    @ViewBuilder
    func appZoomTransition(sourceID: some Hashable, in namespace: Namespace.ID) -> some View {
        if #available(iOS 18, *) { navigationTransition(.zoom(sourceID: sourceID, in: namespace)) } else { self }
    }

    @ViewBuilder
    func appZoomSource(id: some Hashable, in namespace: Namespace.ID) -> some View {
        if #available(iOS 18, *) { matchedTransitionSource(id: id, in: namespace) } else { self }
    }
}
```

Benefit: Views call `.appGlass()` everywhere; once the target reaches iOS 26, edit one file to use `glassEffect` directly or delete the wrapper.

## Swift 6 / 6.2 concurrency

- Enable Swift 6 language mode for new projects.
- Xcode 26 (Swift 6.2) offers **Default Actor Isolation = MainActor** for app targets, removing most manual `@MainActor`. If enabled, background services must be `nonisolated` or an `actor`. Document the choice in the README so the whole team knows.
- Types crossing actors must be `Sendable`; `struct` models are `Sendable` automatically.

## Checklist when raising the deployment target

1. Search `#available(iOS X` in `Compat.swift` → delete the old branches.
2. Replace deprecated APIs (Xcode warnings).
3. Remove wrappers that are no longer needed.
4. Run tests and check dark mode and large Dynamic Type.
