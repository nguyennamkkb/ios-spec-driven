import SwiftUI

struct NeoCardModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .padding(NeoTheme.Spacing.lg)
            .background(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .fill(NeoTheme.Colors.surface)
            )
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
    }
}

struct NeoBorderModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
    }
}

extension View {
    func neoCard() -> some View {
        modifier(NeoCardModifier())
    }

    func neoBorder() -> some View {
        modifier(NeoBorderModifier())
    }
}
