import SwiftUI

struct AuroraBarItem: Identifiable {
    let id: String
    let label: String
    let value: Double
    let color: Color

    init(label: String, value: Double, color: Color = AuroraTheme.Colors.accent) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct AuroraBarChart: View {
    let title: String?
    let items: [AuroraBarItem]
    let maxValue: Double
    let showValue: Bool

    init(
        title: String? = nil,
        items: [AuroraBarItem],
        maxValue: Double? = nil,
        showValue: Bool = true
    ) {
        self.title = title
        self.items = items
        self.maxValue = maxValue ?? items.map(\.value).max() ?? 1
        self.showValue = showValue
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            HStack(alignment: .bottom, spacing: AuroraTheme.Spacing.sm) {
                ForEach(items) { item in
                    VStack(spacing: AuroraTheme.Spacing.xs) {
                        if showValue {
                            Text("\(Int(item.value))")
                                .font(AuroraTheme.Typography.caption)
                                .foregroundColor(AuroraTheme.Colors.textSecondary)
                        }

                        RoundedRectangle(cornerRadius: 4)
                            .fill(item.color)
                            .frame(height: max(4, (item.value / maxValue) * 120))
                            .overlay(
                                RoundedRectangle(cornerRadius: 4)
                                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
                            )

                        Text(item.label.uppercased())
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                            .lineLimit(1)
                            .frame(maxWidth: .infinity)
                    }
                    .frame(maxWidth: .infinity)
                }
            }
            .frame(height: 160)
            .padding(AuroraTheme.Spacing.sm)
            .background(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .fill(AuroraTheme.Colors.glassBackground)
                    .background(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                            .fill(.ultraThinMaterial)
                    )
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
            )
            .shadow(color: AuroraDesignTokens.Shadow.card, radius: 12, x: 0, y: 4)
        }
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraBarChart(
            title: "Notes This Week",
            items: [
                AuroraBarItem(label: "Mon", value: 3, color: AuroraTheme.Colors.accent),
                AuroraBarItem(label: "Tue", value: 7, color: AuroraTheme.Colors.colorSuccess),
                AuroraBarItem(label: "Wed", value: 5, color: AuroraTheme.Colors.accent),
                AuroraBarItem(label: "Thu", value: 9, color: AuroraTheme.Colors.colorWarning),
                AuroraBarItem(label: "Fri", value: 4, color: AuroraTheme.Colors.destructive),
                AuroraBarItem(label: "Sat", value: 2, color: AuroraTheme.Colors.accent),
                AuroraBarItem(label: "Sun", value: 1, color: AuroraTheme.Colors.muted),
            ]
        )
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
