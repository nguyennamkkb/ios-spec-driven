# Building UI, Extracting Components, Reuse

## 1. Three levels of reuse (pick the lowest level that works)

| Level | Use when | Example |
|---|---|---|
| **Private computed property / `@ViewBuilder` func** | Splitting `body` for readability, used in one view only | `private var header: some View` |
| **Subview struct in `Features/X/Components/`** | Has its own state, is >30 lines, or needs its own preview | `ProductRow` |
| **Component in `DesignSystem/Components/`** | Used by ≥2 features | `AppTextField`, `StateView` |
| **ViewModifier / Style** | Something applied to many different views | `.cardStyle()`, `ButtonStyle` |

Subview structs beat computed properties for performance: SwiftUI only re-evaluates a struct when its inputs change.

## 2. Component design rules

1. **Take minimal data**, never a whole ViewModel: `ProductRow(product:)`, not `ProductRow(viewModel:)`.
2. **Actions via closures**: `onTap: () -> Void`, or `async` when the caller must wait.
3. **Flexible content via generic `@ViewBuilder`** instead of `AnyView`.
4. **Sensible defaults** for secondary parameters so call sites stay short.
5. **Use tokens** (`AppSpacing`, `Color.appPrimary`), never raw numbers.
6. **Every component has a `#Preview`** covering states (normal, disabled, loading, dark mode, large Dynamic Type).

## 3. Starter components

### Buttons (ButtonStyle + AsyncButton)

```swift
// DesignSystem/Components/AppButtonStyle.swift
import SwiftUI

struct AppButtonStyle: ButtonStyle {
    enum Kind { case primary, secondary, destructive }
    var kind: Kind = .primary
    @Environment(\.isEnabled) private var isEnabled

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.app(.headline))
            .frame(maxWidth: .infinity, minHeight: AppSize.buttonHeight)
            .foregroundStyle(foreground)
            .background(background, in: .rect(cornerRadius: AppRadius.md))
            .opacity(isEnabled ? 1 : 0.5)
            .scaleEffect(configuration.isPressed ? 0.97 : 1)
            .animation(.snappy(duration: 0.15), value: configuration.isPressed)
    }

    private var foreground: Color { kind == .secondary ? .appPrimary : .white }
    private var background: Color {
        switch kind {
        case .primary: .appPrimary
        case .secondary: .appPrimary.opacity(0.12)
        case .destructive: .appError
        }
    }
}

extension ButtonStyle where Self == AppButtonStyle {
    static var appPrimary: AppButtonStyle { .init(kind: .primary) }
    static var appSecondary: AppButtonStyle { .init(kind: .secondary) }
    static var appDestructive: AppButtonStyle { .init(kind: .destructive) }
}

/// Button with a built-in loading state for async actions.
struct AsyncButton<Label: View>: View {
    let action: () async -> Void
    @ViewBuilder let label: () -> Label
    @State private var isRunning = false

    var body: some View {
        Button {
            guard !isRunning else { return }
            isRunning = true
            Task { await action(); isRunning = false }
        } label: {
            ZStack {
                label().opacity(isRunning ? 0 : 1)
                if isRunning { ProgressView().tint(.white) }
            }
        }
        .disabled(isRunning)
    }
}

#Preview {
    VStack(spacing: AppSpacing.md) {
        Button("Continue") {}.buttonStyle(.appPrimary)
        Button("Cancel") {}.buttonStyle(.appSecondary)
        Button("Delete") {}.buttonStyle(.appDestructive).disabled(true)
        AsyncButton { try? await Task.sleep(for: .seconds(1)) } label: { Text("Save") }
            .buttonStyle(.appPrimary)
    }
    .padding()
}
```

### StateView — consistent loading/empty/error/content

```swift
// DesignSystem/Components/StateView.swift
import SwiftUI

struct StateView<Value, Content: View>: View {
    let state: ViewState<Value>
    var emptyTitle: LocalizedStringKey = "Nothing here yet"
    var isEmpty: (Value) -> Bool = { ($0 as? any Collection)?.isEmpty ?? false }
    var retry: (() async -> Void)?
    @ViewBuilder let content: (Value) -> Content

    var body: some View {
        switch state {
        case .idle, .loading:
            ProgressView().frame(maxWidth: .infinity, maxHeight: .infinity)
        case .failed(let message):
            ContentUnavailableView {
                Label("Something went wrong", systemImage: "exclamationmark.triangle")
            } description: { Text(message) } actions: {
                if let retry { Button("Try again") { Task { await retry() } } }
            }
        case .loaded(let value) where isEmpty(value):
            ContentUnavailableView(emptyTitle, systemImage: "tray")
        case .loaded(let value):
            content(value)
        }
    }
}
```

### AppTextField

```swift
// DesignSystem/Components/AppTextField.swift
import SwiftUI

struct AppTextField: View {
    let title: LocalizedStringKey
    @Binding var text: String
    var icon: String?
    var isSecure = false
    var error: String?

    @FocusState private var focused: Bool
    @State private var reveal = false

    var body: some View {
        VStack(alignment: .leading, spacing: AppSpacing.xs) {
            HStack(spacing: AppSpacing.sm) {
                if let icon { Image(systemName: icon).foregroundStyle(.secondary) }
                Group {
                    if isSecure && !reveal { SecureField(title, text: $text) }
                    else { TextField(title, text: $text) }
                }
                .focused($focused)
                if isSecure {
                    Button { reveal.toggle() } label: {
                        Image(systemName: reveal ? "eye.slash" : "eye")
                    }
                    .foregroundStyle(.secondary)
                    .accessibilityLabel(reveal ? "Hide password" : "Show password")
                }
            }
            .padding(.horizontal, AppSpacing.md)
            .frame(height: AppSize.inputHeight)
            .background(Color.appSurface, in: .rect(cornerRadius: AppRadius.md))
            .overlay {
                RoundedRectangle(cornerRadius: AppRadius.md)
                    .stroke(borderColor, lineWidth: focused || error != nil ? 1.5 : 1)
            }
            if let error {
                Text(error).font(.app(.caption)).foregroundStyle(Color.appError)
            }
        }
        .animation(.default, value: error)
    }

    private var borderColor: Color {
        if error != nil { return .appError }
        return focused ? .appPrimary : .appBorder
    }
}
```

### Generic CardView

```swift
struct CardView<Content: View>: View {
    var padding: CGFloat = AppSpacing.md
    @ViewBuilder let content: () -> Content
    var body: some View {
        content()
            .padding(padding)
            .frame(maxWidth: .infinity, alignment: .leading)
            .cardStyle()
    }
}
```

### Components worth building over time

`AppButtonStyle`, `AsyncButton`, `AppTextField`, `StateView`, `CardView`, `AppAsyncImage` (placeholder + failure), `SectionHeader`, `Badge`/`Chip`, `AvatarView`, `ToastView` + `.toast($message)` modifier, `LoadingOverlay` + `.loadingOverlay(isLoading)` modifier, skeletons via `.redacted(reason: .placeholder)` + shimmer.

## 4. Common patterns

- **Skeleton placeholders:** `ContentView(item: .placeholder).redacted(reason: .placeholder)` — no separate skeleton view needed.
- **App-wide toast/alert:** one `@Observable ToastCenter` in the environment + an overlay in `RootView`.
- **Adaptive layout:** `ViewThatFits` to pick HStack vs VStack automatically; `containerRelativeFrame` for sizes relative to the container instead of `UIScreen.main.bounds`.
- **Dynamic Type:** `@ScaledMetric var iconSize = 24` for icon sizes/spacing that should scale.
- **Accessibility:** `accessibilityLabel` on icon-only buttons; combine row content with `.accessibilityElement(children: .combine)`.
- **Multi-state previews:** `#Preview("Dark", traits: .sizeThatFitsLayout) { … .preferredColorScheme(.dark) }`; on iOS 18+ use `@Previewable @State` to preview bindings.

## 5. When to extract a view

Extract when **any** of these is true: `body` > ~60 lines; a block repeats ≥2 times; a block has its own state (`@State`, `@FocusState`); you want an independent preview; that block changes often while the rest doesn't (re-render optimization).
