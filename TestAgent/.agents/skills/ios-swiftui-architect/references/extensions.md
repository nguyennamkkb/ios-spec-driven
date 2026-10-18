# Design Tokens & Everyday Extensions

Rule: **tokens are the single source of truth**; extensions only make tokens convenient to use. Don't add extensions "just in case" — each one should be used in ≥3 places.

## 1. Colors

Define colors in `Assets.xcassets` (with Any/Dark appearances) → Xcode 15+ generates `Color(.brandPrimary)` symbols. The wrapper below means changing the color source later touches one file.

```swift
// DesignSystem/Tokens/AppColor.swift
import SwiftUI

extension Color {
    // Brand
    static let appPrimary    = Color("Primary")
    static let appSecondary  = Color("Secondary")
    // Surfaces
    static let appBackground = Color(.systemBackground)
    static let appSurface    = Color(.secondarySystemBackground)
    static let appBorder     = Color(.separator)
    // Text
    static let appTextPrimary   = Color.primary
    static let appTextSecondary = Color.secondary
    // Semantic
    static let appSuccess = Color.green
    static let appWarning = Color.orange
    static let appError   = Color.red
}

extension ShapeStyle where Self == Color {
    // Enables .foregroundStyle(.appPrimary)
    static var appPrimary: Color { Color.appPrimary }
    static var appError: Color { Color.appError }
}
```

```swift
// DesignSystem/Extensions/Color+Hex.swift
import SwiftUI

extension Color {
    /// Color(hex: "#FF8800") or "FF8800CC" (with alpha)
    init(hex: String) {
        let s = hex.trimmingCharacters(in: CharacterSet.alphanumerics.inverted)
        var v: UInt64 = 0
        Scanner(string: s).scanHexInt64(&v)
        let r, g, b, a: Double
        switch s.count {
        case 8: (r, g, b, a) = (Double(v >> 24 & 0xFF), Double(v >> 16 & 0xFF), Double(v >> 8 & 0xFF), Double(v & 0xFF))
        default: (r, g, b, a) = (Double(v >> 16 & 0xFF), Double(v >> 8 & 0xFF), Double(v & 0xFF), 255)
        }
        self.init(.sRGB, red: r / 255, green: g / 255, blue: b / 255, opacity: a / 255)
    }

    /// Different colors for light/dark when not using the asset catalog.
    init(light: Color, dark: Color) {
        self.init(UIColor { $0.userInterfaceStyle == .dark ? UIColor(dark) : UIColor(light) })
    }
}
```

## 2. Spacing, sizes, corner radius

Use a 4-pt scale.

```swift
// DesignSystem/Tokens/AppMetrics.swift
import SwiftUI

enum AppSpacing {
    static let xxs: CGFloat = 2
    static let xs: CGFloat  = 4
    static let sm: CGFloat  = 8
    static let md: CGFloat  = 16
    static let lg: CGFloat  = 24
    static let xl: CGFloat  = 32
    static let xxl: CGFloat = 48
}

enum AppRadius {
    static let sm: CGFloat = 8
    static let md: CGFloat = 12
    static let lg: CGFloat = 20
    static let pill: CGFloat = 999
}

enum AppSize {
    static let buttonHeight: CGFloat = 50
    static let inputHeight: CGFloat  = 48
    static let iconSm: CGFloat = 16
    static let iconMd: CGFloat = 24
    static let iconLg: CGFloat = 32
    static let avatar: CGFloat = 44
    static let minTapTarget: CGFloat = 44   // Apple HIG
}

enum AppDuration {
    static let fast: Double = 0.15
    static let normal: Double = 0.25
    static let slow: Double = 0.4
}
```

## 3. Typography

```swift
// DesignSystem/Tokens/AppFont.swift
import SwiftUI

enum AppTextStyle {
    case largeTitle, title, headline, body, callout, caption

    var font: Font {
        switch self {
        case .largeTitle: .system(.largeTitle, design: .rounded, weight: .bold)
        case .title:      .system(.title2, weight: .semibold)
        case .headline:   .system(.headline)
        case .body:       .system(.body)
        case .callout:    .system(.callout)
        case .caption:    .system(.caption)
        }
    }
}

extension Font {
    static func app(_ style: AppTextStyle) -> Font { style.font }
}
// Custom fonts: .custom("Inter-SemiBold", size: 17, relativeTo: .headline) keeps Dynamic Type support.
```

## 4. Shadow & card style

```swift
// DesignSystem/Modifiers/CardStyle.swift
import SwiftUI

struct CardStyle: ViewModifier {
    var radius: CGFloat = AppRadius.md
    func body(content: Content) -> some View {
        content
            .background(Color.appSurface, in: .rect(cornerRadius: radius))
            .shadow(color: .black.opacity(0.06), radius: 8, y: 4)
    }
}

extension View {
    func cardStyle(radius: CGFloat = AppRadius.md) -> some View { modifier(CardStyle(radius: radius)) }
}
```

## 5. View helpers (position, conditions, layout)

```swift
// DesignSystem/Extensions/View+Helpers.swift
import SwiftUI

extension View {
    // MARK: Conditions
    /// Only use when the condition does NOT change during the view's lifetime
    /// (changing it destroys identity and breaks animations).
    @ViewBuilder
    func `if`<T: View>(_ condition: Bool, transform: (Self) -> T) -> some View {
        if condition { transform(self) } else { self }
    }

    /// Hide while keeping layout space (prefer this over `if` when the condition changes).
    func hidden(_ isHidden: Bool) -> some View { opacity(isHidden ? 0 : 1) }

    // MARK: Alignment
    func leading() -> some View { frame(maxWidth: .infinity, alignment: .leading) }
    func trailing() -> some View { frame(maxWidth: .infinity, alignment: .trailing) }
    func centered() -> some View { frame(maxWidth: .infinity, maxHeight: .infinity) }
    func fillWidth(alignment: Alignment = .center) -> some View { frame(maxWidth: .infinity, alignment: alignment) }

    // MARK: Size
    func size(_ value: CGFloat) -> some View { frame(width: value, height: value) }
    func tapTarget() -> some View {
        frame(minWidth: AppSize.minTapTarget, minHeight: AppSize.minTapTarget).contentShape(.rect)
    }

    // MARK: Keyboard
    func hideKeyboardOnTap() -> some View {
        onTapGesture {
            UIApplication.shared.sendAction(#selector(UIResponder.resignFirstResponder), to: nil, from: nil, for: nil)
        }
    }

    // MARK: Reading size (onGeometryChange is back-deployed to iOS 16 when building with Xcode 16+)
    func readSize(_ onChange: @escaping (CGSize) -> Void) -> some View {
        onGeometryChange(for: CGSize.self) { $0.size } action: { onChange($0) }
    }
}
```

## 6. Data extensions

```swift
// Core/Helpers/Foundation+Extensions.swift
import Foundation

extension String {
    var trimmed: String { trimmingCharacters(in: .whitespacesAndNewlines) }
    var isBlank: Bool { trimmed.isEmpty }
    var isValidEmail: Bool {
        (try? /^[A-Z0-9a-z._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/.wholeMatch(in: self)) != nil
    }
    /// Example of a locale-specific rule (Vietnamese mobile numbers). Adapt per market.
    var isValidVNPhone: Bool {
        (try? /^(0|\+84)(3|5|7|8|9)\d{8}$/.wholeMatch(in: self)) != nil
    }
}

extension Optional where Wrapped == String {
    var orEmpty: String { self ?? "" }
}

extension Collection {
    subscript(safe index: Index) -> Element? { indices.contains(index) ? self[index] : nil }
}

extension Decimal {
    /// 1250000 -> "₫1,250,000" (format follows the locale)
    func currency(_ code: String = "VND", locale: Locale = .current) -> String {
        formatted(.currency(code: code).locale(locale))
    }
}

extension Date {
    var relative: String { formatted(.relative(presentation: .named)) }  // "2 hours ago"
}
```

Prefer `FormatStyle` (`.formatted(...)`) over creating `DateFormatter`/`NumberFormatter` instances — faster and cached by the system. Use `Decimal`, not `Double`, for money.

## 7. Custom environment values (`@Entry`, usable with an iOS 17 target when building with Xcode 16+)

```swift
extension EnvironmentValues {
    @Entry var isCompactLayout: Bool = false
}
// .environment(\.isCompactLayout, true) ; @Environment(\.isCompactLayout) var compact
```
