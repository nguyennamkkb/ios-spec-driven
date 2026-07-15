import SwiftUI

struct AuroraButton: View {
    let title: String
    let icon: String?
    let action: () -> Void

    init(_ title: String, icon: String? = nil, action: @escaping () -> Void) {
        self.title = title
        self.icon = icon
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            HStack(spacing: AuroraTheme.Spacing.sm) {
                if let icon {
                    Image(systemName: icon)
                        .font(.system(size: 18, weight: .semibold))
                }
                Text(title)
                    .font(AuroraTheme.Typography.button)
            }
            .foregroundColor(.white)
            .frame(maxWidth: .infinity)
            .frame(height: 56)
            .background(
                LinearGradient(
                    colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                    startPoint: .leading,
                    endPoint: .trailing
                )
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
            .shadow(color: AuroraDesignTokens.Shadow.glow, radius: 12, x: 0, y: 6)
        }
        .buttonStyle(PlainButtonStyle())
    }
}

struct AuroraSecondaryButton: View {
    let title: String
    let action: () -> Void

    init(_ title: String, action: @escaping () -> Void) {
        self.title = title
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            Text(title)
                .font(AuroraTheme.Typography.button)
                .foregroundColor(AuroraTheme.Colors.accentStart)
                .frame(maxWidth: .infinity)
                .frame(height: 52)
                .background(AuroraTheme.Colors.glassBackground)
                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                .overlay(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
                )
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    AuroraGradientBackground {
        VStack(spacing: AuroraTheme.Spacing.md) {
            AuroraButton("Start Your Journey", icon: "sparkles", action: {})
            AuroraSecondaryButton("View Progress", action: {})
        }
        .padding()
    }
}
