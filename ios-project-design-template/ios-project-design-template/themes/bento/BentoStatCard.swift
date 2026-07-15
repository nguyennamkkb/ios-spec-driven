import SwiftUI

struct BentoStatData: Identifiable {
    let id: String
    let icon: String
    let label: String
    let value: String
    let trend: String?
    let isUp: Bool
    let color: Color

    init(icon: String, label: String, value: String, trend: String? = nil, isUp: Bool = true, color: Color = BentoTheme.Colors.accent) {
        self.id = label
        self.icon = icon
        self.label = label
        self.value = value
        self.trend = trend
        self.isUp = isUp
        self.color = color
    }
}

struct BentoStatCard: View {
    let data: BentoStatData

    init(data: BentoStatData) {
        self.data = data
    }

    var body: some View {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
            HStack(spacing: BentoTheme.Spacing.xs) {
                Image(systemName: data.icon)
                    .font(.system(size: 16, weight: .semibold))
                    .foregroundColor(data.color)
                    .frame(width: 32, height: 32)
                    .background(data.color.opacity(0.12))
                    .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))

                Text(data.label.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textTertiary)
            }

            Text(data.value)
                .font(BentoDesignTokens.Typography.largeNumber)
                .foregroundColor(BentoTheme.Colors.textPrimary)

            if let trend = data.trend {
                HStack(spacing: 4) {
                    Image(systemName: data.isUp ? "arrow.up" : "arrow.down")
                        .font(.system(size: 10, weight: .bold))
                        .foregroundColor(data.isUp ? BentoTheme.Colors.colorSuccess : BentoTheme.Colors.destructive)
                    Text(trend)
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                }
            }
        }
        .padding(BentoTheme.Spacing.md)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    BentoStatCard(data: BentoStatData(icon: "dollarsign.circle.fill", label: "Revenue", value: "$12,450", trend: "8.2% vs last week", isUp: true))
        .padding()
        .background(BentoTheme.Colors.background)
}
