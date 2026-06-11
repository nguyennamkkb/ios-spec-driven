import SwiftUI

struct AuroraDivider: View {
    var body: some View {
        Rectangle()
            .fill(AuroraTheme.Colors.divider)
            .frame(height: AuroraTheme.Border.width)
            .frame(maxWidth: .infinity)
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        Text("Above")
            .font(AuroraTheme.Typography.body)
        AuroraDivider()
        Text("Below")
            .font(AuroraTheme.Typography.body)
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
