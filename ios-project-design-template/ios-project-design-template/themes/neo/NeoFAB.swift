import SwiftUI

struct NeoFAB: View {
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
                .foregroundColor(NeoTheme.Colors.surface)
                .frame(width: 60, height: 60)
                .background(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .fill(NeoTheme.Colors.accent)
                )
                .overlay(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                )
                .offset(x: isPressed ? 1 : 0, y: isPressed ? 1 : 0)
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
        NeoTheme.Colors.background
            .ignoresSafeArea()
        NeoFAB(icon: "plus", action: {})
    }
}
