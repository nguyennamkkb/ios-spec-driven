import SwiftUI

enum NeoButtonVariant {
    case primary
    case secondary
}

struct NeoButton: View {
    let title: String
    let variant: NeoButtonVariant
    let icon: String?
    let action: () -> Void

    init(
        _ title: String,
        variant: NeoButtonVariant = .primary,
        icon: String? = nil,
        action: @escaping () -> Void
    ) {
        self.title = title
        self.variant = variant
        self.icon = icon
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            HStack(spacing: NeoTheme.Spacing.sm) {
                if let icon {
                    Image(systemName: icon)
                        .font(.system(size: 18, weight: .bold))
                }
                Text(title.uppercased())
                    .font(NeoTheme.Typography.button)
                    .lineLimit(1)
            }
            .frame(maxWidth: .infinity)
            .frame(height: 52)
        }
        .buttonStyle(NeoButtonStyle(variant: variant))
    }
}

private struct NeoButtonStyle: ButtonStyle {
    let variant: NeoButtonVariant

    var backgroundColor: Color {
        switch variant {
        case .primary: return NeoTheme.Colors.textPrimary
        case .secondary: return NeoTheme.Colors.surface
        }
    }

    var foregroundColor: Color {
        switch variant {
        case .primary: return NeoTheme.Colors.surface
        case .secondary: return NeoTheme.Colors.textPrimary
        }
    }

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .background(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .fill(backgroundColor)
            )
            .foregroundColor(foregroundColor)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
            .offset(x: configuration.isPressed ? 1 : 0, y: configuration.isPressed ? 1 : 0)
            .brightness(configuration.isPressed ? -0.05 : 0)
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoButton("Create Note", icon: "plus", action: {})
        NeoButton("Cancel", variant: .secondary, action: {})
        NeoButton("Delete", variant: .primary, icon: "trash", action: {})
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
