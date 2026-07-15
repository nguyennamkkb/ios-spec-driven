import SwiftUI

extension View {
    func appCard(
        padding: CGFloat = AppTokens.Spacing.cardPadding,
        radius: CGFloat = AppTokens.Radius.md
    ) -> some View {
        self
            .padding(padding)
            .background(AppTokens.Color.surfaceElevated)
            .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
            .shadow(color: AppTokens.Shadow.color, radius: 8, x: 0, y: 2)
    }

    func appSection(
        padding: CGFloat = AppTokens.Spacing.cardPadding,
        radius: CGFloat = AppTokens.Radius.md
    ) -> some View {
        self
            .padding(padding)
            .background(AppTokens.Color.surface)
            .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
    }

    func moodGradient(for level: Int) -> some View {
        self.background(
            LinearGradient(
                gradient: Gradient(colors: [
                    AppTokens.Color.mood(level).opacity(0.6),
                    AppTokens.Color.mood(level)
                ]),
                startPoint: .top,
                endPoint: .bottom
            )
        )
    }
}
