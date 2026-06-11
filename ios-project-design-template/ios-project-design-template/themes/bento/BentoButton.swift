import SwiftUI

enum BentoButtonVariant {
    case primary
    case secondary
}

struct BentoButton: View {
    let title: String
    let variant: BentoButtonVariant
    let icon: String?
    let action: () -> Void

    init(
        _ title: String,
        variant: BentoButtonVariant = .primary,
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
            HStack(spacing: BentoTheme.Spacing.sm) {
                if let icon {
                    Image(systemName: icon)
                        .font(.system(size: 18, weight: .bold))
                }
                Text(title.uppercased())
                    .font(BentoTheme.Typography.button)
                    .lineLimit(1)
            }
            .frame(maxWidth: .infinity)
            .frame(height: 52)
        }
        .buttonStyle(BentoButtonStyle(variant: variant))
    }
}

private struct BentoButtonStyle: ButtonStyle {
    let variant: BentoButtonVariant

    var backgroundColor: Color {
        switch variant {
        case .primary: return BentoTheme.Colors.textPrimary
        case .secondary: return BentoTheme.Colors.surface
        }
    }

    var foregroundColor: Color {
        switch variant {
        case .primary: return BentoTheme.Colors.surface
        case .secondary: return BentoTheme.Colors.textPrimary
        }
    }

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .background(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .fill(backgroundColor)
            )
            .foregroundColor(foregroundColor)
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
            .scaleEffect(configuration.isPressed ? 0.98 : 1.0)
            .brightness(configuration.isPressed ? -0.05 : 0)
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoButton("Create Note", icon: "plus", action: {})
        BentoButton("Cancel", variant: .secondary, action: {})
        BentoButton("Delete", variant: .primary, icon: "trash", action: {})
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
