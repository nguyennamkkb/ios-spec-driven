import SwiftUI

struct AuroraProgressCard: View {
    let title: String
    let progress: Double
    let value: String
    let color: Color

    init(title: String, progress: Double, value: String, color: Color = AuroraTheme.Colors.accent) {
        self.title = title
        self.progress = progress
        self.value = value
        self.color = color
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.sm) {
            ZStack {
                Circle()
                    .stroke(AuroraTheme.Colors.border.opacity(0.3), lineWidth: 8)

                Circle()
                    .trim(from: 0, to: min(max(progress, 0), 1))
                    .stroke(color, style: SwiftUI.StrokeStyle(lineWidth: 8, lineCap: .round))
                    .rotationEffect(.degrees(-90))

                VStack(spacing: 0) {
                    Text("\(Int(progress * 100))")
                        .font(AuroraDesignTokens.Typography.largeNumber)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text("%")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                }
            }
            .frame(width: 90, height: 90)

            Text(title.uppercased())
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textTertiary)
                .multilineTextAlignment(.center)

            Text(value)
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textSecondary)
                .multilineTextAlignment(.center)
        }
        .padding(AuroraTheme.Spacing.md)
        .frame(maxWidth: .infinity)
        .auroraCard()
    }
}

#Preview {
    AuroraProgressCard(title: "Monthly Goal", progress: 0.72, value: "$7,200 of $10,000")
        .padding()
        .background(AuroraTheme.Colors.background)
}
