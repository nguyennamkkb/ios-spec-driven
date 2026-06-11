import SwiftUI

struct BentoProgressCard: View {
    let title: String
    let progress: Double
    let value: String
    let color: Color

    init(title: String, progress: Double, value: String, color: Color = BentoTheme.Colors.accent) {
        self.title = title
        self.progress = progress
        self.value = value
        self.color = color
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.sm) {
            ZStack {
                Circle()
                    .stroke(BentoTheme.Colors.border.opacity(0.3), lineWidth: 8)

                Circle()
                    .trim(from: 0, to: min(max(progress, 0), 1))
                    .stroke(color, style: SwiftUI.StrokeStyle(lineWidth: 8, lineCap: .round))
                    .rotationEffect(.degrees(-90))

                VStack(spacing: 0) {
                    Text("\(Int(progress * 100))")
                        .font(BentoDesignTokens.Typography.largeNumber)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                    Text("%")
                        .font(.system(size: 12, weight: .semibold))
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                }
            }
            .frame(width: 90, height: 90)

            Text(title.uppercased())
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textTertiary)
                .multilineTextAlignment(.center)

            Text(value)
                .font(.system(size: 12, weight: .medium))
                .foregroundColor(BentoTheme.Colors.textSecondary)
                .multilineTextAlignment(.center)
        }
        .padding(BentoTheme.Spacing.md)
        .frame(maxWidth: .infinity)
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    BentoProgressCard(title: "Monthly Goal", progress: 0.72, value: "$7,200 of $10,000")
        .padding()
        .background(BentoTheme.Colors.background)
}
