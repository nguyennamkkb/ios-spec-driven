import SwiftUI

struct AuroraGlassCard<Content: View>: View {
    let content: Content

    init(@ViewBuilder content: () -> Content) {
        self.content = content()
    }

    var body: some View {
        content
            .auroraCard()
    }
}

struct AuroraGlassHeader: View {
    let icon: String
    let title: String
    let subtitle: String

    var body: some View {
        HStack(spacing: AuroraTheme.Spacing.sm) {
            Image(systemName: icon)
                .font(.system(size: 20, weight: .semibold))
                .foregroundColor(.white)
                .frame(width: 44, height: 44)
                .background(
                    LinearGradient(
                        colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                        startPoint: .topLeading,
                        endPoint: .bottomTrailing
                    )
                )
                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                .shadow(color: AuroraDesignTokens.Shadow.glow, radius: 8, x: 0, y: 4)

            VStack(alignment: .leading, spacing: 2) {
                Text(title)
                    .font(AuroraTheme.Typography.heading)
                    .foregroundColor(AuroraTheme.Colors.textPrimary)
                Text(subtitle)
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textTertiary)
            }
        }
    }
}

#Preview {
    AuroraGradientBackground {
        VStack(spacing: AuroraTheme.Spacing.md) {
            AuroraGlassHeader(icon: "sparkles", title: "Aurora", subtitle: "Your wellness companion")
                .padding(.horizontal)

            AuroraGlassCard {
                VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
                    Text("Welcome back!")
                        .font(AuroraTheme.Typography.subheadline)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text("You're doing great today. Keep up the momentum.")
                        .font(AuroraTheme.Typography.body)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                }
            }
            .padding(.horizontal)
        }
    }
}
