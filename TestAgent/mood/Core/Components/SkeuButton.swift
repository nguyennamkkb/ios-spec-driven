import SwiftUI

enum SkeuButtonStyle {
    case primary
    case secondary
    case ghost
    case destructive
}

struct SkeuButton: View {
    let title: String
    let style: SkeuButtonStyle
    let action: () -> Void
    var isEnabled: Bool = true
    var isLoading: Bool = false
    var icon: String? = nil

    init(_ title: String, style: SkeuButtonStyle, icon: String? = nil, isEnabled: Bool = true, isLoading: Bool = false, action: @escaping () -> Void) {
        self.title = title
        self.style = style
        self.action = action
        self.isEnabled = isEnabled
        self.isLoading = isLoading
        self.icon = icon
    }

    @State private var isPressed: Bool = false

    private var background: some View {
        Group {
            if !isEnabled {
                Color.appBorder
            } else {
                switch style {
                case .primary:
                    AppTokens.Color.accentGradient
                case .secondary:
                    Color.appAccentSoft
                case .ghost:
                    Color.clear
                case .destructive:
                    Color.appError
                }
            }
        }
    }

    private var textColor: Color {
        if !isEnabled { return Color.appTextTertiary }
        switch style {
        case .primary: return .white
        case .secondary: return Color.appAccent
        case .ghost: return Color.appAccent
        case .destructive: return .white
        }
    }

    private var height: CGFloat { 50 }
    private var cornerRadius: CGFloat { AppTokens.Radius.md }

    var body: some View {
        Button(action: action) {
            HStack(spacing: AppTokens.Spacing.sm) {
                if isLoading {
                    ProgressView()
                        .tint(textColor)
                } else {
                    if let icon = icon {
                        Image(systemName: icon)
                            .font(.system(size: 16, weight: .semibold))
                    }
                    Text(title)
                        .font(AppTokens.Font.headline())
                        .foregroundColor(textColor)
                }
            }
            .frame(maxWidth: .infinity)
            .frame(height: height)
            .background(background)
            .clipShape(RoundedRectangle(cornerRadius: cornerRadius, style: .continuous))
            .shadow(color: style == .primary && isEnabled ? Color.appAccent.opacity(0.3) : .clear, radius: 8, x: 0, y: 4)
            .scaleEffect(isPressed ? 0.98 : 1.0)
        }
        .disabled(!isEnabled || isLoading)
        .animation(AppTokens.Animation.spring, value: isPressed)
        .onLongPressGesture(minimumDuration: .infinity, pressing: { pressing in
            isPressed = pressing
        }, perform: {})
    }
}
