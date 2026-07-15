import SwiftUI

struct BentoBarItem: Identifiable {
    let id: String
    let label: String
    let value: Double
    let color: Color

    init(label: String, value: Double, color: Color = BentoTheme.Colors.accent) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct BentoBarChart: View {
    let title: String?
    let items: [BentoBarItem]
    let maxValue: Double
    let showValue: Bool

    init(
        title: String? = nil,
        items: [BentoBarItem],
        maxValue: Double? = nil,
        showValue: Bool = true
    ) {
        self.title = title
        self.items = items
        self.maxValue = maxValue ?? items.map(\.value).max() ?? 1
        self.showValue = showValue
    }

    var body: some View {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            HStack(alignment: .bottom, spacing: BentoTheme.Spacing.sm) {
                ForEach(items) { item in
                    VStack(spacing: BentoTheme.Spacing.xs) {
                        if showValue {
                            Text("\(Int(item.value))")
                                .font(BentoTheme.Typography.caption)
                                .foregroundColor(BentoTheme.Colors.textSecondary)
                        }

                        RoundedRectangle(cornerRadius: 4)
                            .fill(item.color)
                            .frame(height: max(4, (item.value / maxValue) * 120))
                            .overlay(
                                RoundedRectangle(cornerRadius: 4)
                                    .stroke(BentoTheme.Colors.border, lineWidth: 1)
                            )

                        Text(item.label.uppercased())
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                            .lineLimit(1)
                            .frame(maxWidth: .infinity)
                    }
                    .frame(maxWidth: .infinity)
                }
            }
            .frame(height: 160)
            .padding(BentoTheme.Spacing.sm)
            .background(BentoTheme.Colors.surface)
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
        }
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoBarChart(
            title: "Notes This Week",
            items: [
                BentoBarItem(label: "Mon", value: 3, color: BentoTheme.Colors.accent),
                BentoBarItem(label: "Tue", value: 7, color: BentoTheme.Colors.colorSuccess),
                BentoBarItem(label: "Wed", value: 5, color: BentoTheme.Colors.accent),
                BentoBarItem(label: "Thu", value: 9, color: BentoTheme.Colors.colorWarning),
                BentoBarItem(label: "Fri", value: 4, color: BentoTheme.Colors.destructive),
                BentoBarItem(label: "Sat", value: 2, color: BentoTheme.Colors.accent),
                BentoBarItem(label: "Sun", value: 1, color: BentoTheme.Colors.muted),
            ]
        )
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
