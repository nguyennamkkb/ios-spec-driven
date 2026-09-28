import SwiftUI

struct SkeuCard<Content: View>: View {
    let padding: CGFloat
    let radius: CGFloat
    let accentColor: Color?
    @ViewBuilder let content: () -> Content

    init(
        padding: CGFloat = AppTokens.Spacing.cardPadding,
        radius: CGFloat = AppTokens.Radius.md,
        accentColor: Color? = nil,
        @ViewBuilder content: @escaping () -> Content
    ) {
        self.padding = padding
        self.radius = radius
        self.accentColor = accentColor
        self.content = content
    }

    var body: some View {
        content()
            .padding(padding)
            .background(Color.appSurfaceElevated)
            .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
            .overlay(
                RoundedRectangle(cornerRadius: radius, style: .continuous)
                    .stroke(accentColor?.opacity(0.3) ?? Color.clear, lineWidth: 1.5)
            )
    }
}

extension View {
    func skeuCard(
        padding: CGFloat = AppTokens.Spacing.cardPadding,
        radius: CGFloat = AppTokens.Radius.md,
        accentColor: Color? = nil
    ) -> some View {
        self
            .padding(padding)
            .background(Color.appSurfaceElevated)
            .clipShape(RoundedRectangle(cornerRadius: radius, style: .continuous))
            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
            .overlay(
                RoundedRectangle(cornerRadius: radius, style: .continuous)
                    .stroke(accentColor?.opacity(0.3) ?? Color.clear, lineWidth: 1.5)
            )
    }
}
