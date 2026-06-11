import SwiftUI

struct AuroraStatData: Identifiable {
    let id: String
    let icon: String
    let label: String
    let value: String
    let trend: String?
    let isUp: Bool
    let color: Color

    init(icon: String, label: String, value: String, trend: String? = nil, isUp: Bool = true, color: Color = AuroraTheme.Colors.accent) {
        self.id = label
        self.icon = icon
        self.label = label
        self.value = value
        self.trend = trend
        self.isUp = isUp
        self.color = color
    }
}

struct AuroraStatCard: View {
    let data: AuroraStatData

    init(data: AuroraStatData) {
        self.data = data
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            HStack(spacing: AuroraTheme.Spacing.xs) {
                Image(systemName: data.icon)
                    .font(.system(size: 16, weight: .semibold))
                    .foregroundColor(.white)
                    .frame(width: 32, height: 32)
                    .background(
                        LinearGradient(
                            colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                            startPoint: .topLeading,
                            endPoint: .bottomTrailing
                        )
                    )
                    .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))

                Text(data.label.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textTertiary)
            }

            Text(data.value)
                .font(AuroraDesignTokens.Typography.largeNumber)
                .foregroundColor(AuroraTheme.Colors.textPrimary)

            if let trend = data.trend {
                HStack(spacing: 4) {
                    Image(systemName: data.isUp ? "arrow.up" : "arrow.down")
                        .font(.system(size: 10, weight: .bold))
                        .foregroundColor(data.isUp ? AuroraTheme.Colors.colorSuccess : AuroraTheme.Colors.destructive)
                    Text(trend)
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                }
            }
        }
        .padding(AuroraTheme.Spacing.md)
        .frame(maxWidth: .infinity, alignment: .leading)
        .auroraCard()
    }
}

#Preview {
    AuroraStatCard(data: AuroraStatData(icon: "dollarsign.circle.fill", label: "Revenue", value: "$12,450", trend: "8.2% vs last week", isUp: true))
        .padding()
        .background(AuroraTheme.Colors.background)
}
