import SwiftUI

struct AuroraCardModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .padding(AuroraTheme.Spacing.md)
            .background(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .fill(AuroraTheme.Colors.glassBackground)
                    .background(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                            .fill(.ultraThinMaterial)
                    )
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
            )
            .shadow(color: AuroraDesignTokens.Shadow.card, radius: 16, x: 0, y: 4)
    }
}

struct AuroraGlassModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .background(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                    .fill(AuroraTheme.Colors.glassBackground)
                    .background(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                            .fill(.ultraThinMaterial)
                    )
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
            .overlay(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
            )
    }
}

extension View {
    func auroraCard() -> some View {
        modifier(AuroraCardModifier())
    }

    func auroraGlass() -> some View {
        modifier(AuroraGlassModifier())
    }
}
