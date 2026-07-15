import SwiftUI

struct SkeuSheetModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .presentationDetents([.medium, .large])
            .presentationDragIndicator(.visible)
            .presentationBackground(AppTokens.Color.surfaceElevated)
            .presentationCornerRadius(AppTokens.Radius.xl)
    }
}

extension View {
    func skeuSheet() -> some View {
        modifier(SkeuSheetModifier())
    }
}
