import SwiftUI

struct BentoFAB: View {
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
                .foregroundColor(BentoTheme.Colors.surface)
                .frame(width: 60, height: 60)
                .background(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                        .fill(BentoTheme.Colors.accent)
                )
                .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
                .overlay(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
                .shadow(color: BentoDesignTokens.Shadow.card, radius: 8, x: 0, y: 4)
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
        BentoTheme.Colors.background
            .ignoresSafeArea()
        BentoFAB(icon: "plus", action: {})
    }
}
