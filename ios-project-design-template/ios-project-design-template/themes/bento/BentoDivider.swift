import SwiftUI

struct BentoDivider: View {
    var body: some View {
        Rectangle()
            .fill(BentoTheme.Colors.divider)
            .frame(height: BentoTheme.Border.width)
            .frame(maxWidth: .infinity)
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        Text("Above")
            .font(BentoTheme.Typography.body)
        BentoDivider()
        Text("Below")
            .font(BentoTheme.Typography.body)
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
