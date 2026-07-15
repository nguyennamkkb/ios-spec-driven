import SwiftUI

struct NeoDivider: View {
    var body: some View {
        Rectangle()
            .fill(NeoTheme.Colors.border)
            .frame(height: NeoTheme.Border.width)
            .frame(maxWidth: .infinity)
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        Text("Above")
            .font(NeoTheme.Typography.body)
        NeoDivider()
        Text("Below")
            .font(NeoTheme.Typography.body)
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
