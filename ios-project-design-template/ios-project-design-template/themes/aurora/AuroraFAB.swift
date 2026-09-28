import SwiftUI

struct AuroraFAB: View {
    let icon: String
    let action: () -> Void

    @State private var isPressed = false

    init(
        icon: String = "plus",
        action: @escaping () -> Void
    ) {
        self.icon = icon
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            Image(systemName: icon)
                .font(.system(size: 24, weight: .bold))
                .foregroundColor(AuroraTheme.Colors.surface)
                .frame(width: 60, height: 60)
                .background(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .fill(AuroraTheme.Colors.accent)
                )
                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                .overlay(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                )
                .shadow(color: AuroraDesignTokens.Shadow.glow, radius: 12, x: 0, y: 6)
                .scaleEffect(isPressed ? 0.96 : 1.0)
                .brightness(isPressed ? -0.05 : 0)
        }
        .simultaneousGesture(
            DragGesture(minimumDistance: 0)
                .onChanged { _ in isPressed = true }
                .onEnded { _ in isPressed = false }
        )
    }
}

#Preview {
    ZStack {
        AuroraTheme.Colors.background
            .ignoresSafeArea()
        AuroraFAB(icon: "plus", action: {})
    }
}
