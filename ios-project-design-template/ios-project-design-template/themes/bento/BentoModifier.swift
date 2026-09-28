import SwiftUI

struct BentoCardModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .padding(BentoTheme.Spacing.lg)
            .background(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .fill(BentoTheme.Colors.surface)
            )
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
            .shadow(color: BentoDesignTokens.Shadow.card, radius: 8, x: 0, y: 2)
    }
}

struct BentoBorderModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
    }
}

extension View {
    func bentoCard() -> some View {
        modifier(BentoCardModifier())
    }

    func bentoBorder() -> some View {
        modifier(BentoBorderModifier())
    }
}
