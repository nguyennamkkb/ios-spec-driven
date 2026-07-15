import SwiftUI

struct NeoBarItem: Identifiable {
    let id: String
    let label: String
    let value: Double
    let color: Color

    init(label: String, value: Double, color: Color = NeoTheme.Colors.accent) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct NeoBarChart: View {
    let title: String?
    let items: [NeoBarItem]
    let maxValue: Double
    let showValue: Bool

    init(
        title: String? = nil,
        items: [NeoBarItem],
        maxValue: Double? = nil,
        showValue: Bool = true
    ) {
        self.title = title
        self.items = items
        self.maxValue = maxValue ?? items.map(\.value).max() ?? 1
        self.showValue = showValue
    }

    var body: some View {
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            HStack(alignment: .bottom, spacing: NeoTheme.Spacing.sm) {
                ForEach(items) { item in
                    VStack(spacing: NeoTheme.Spacing.xs) {
                        if showValue {
                            Text("\(Int(item.value))")
                                .font(NeoTheme.Typography.caption)
                                .foregroundColor(NeoTheme.Colors.textSecondary)
                        }

                        RoundedRectangle(cornerRadius: 4)
                            .fill(item.color)
                            .frame(height: max(4, (item.value / maxValue) * 120))
                            .overlay(
                                RoundedRectangle(cornerRadius: 4)
                                    .stroke(NeoTheme.Colors.border, lineWidth: 1)
                            )

                        Text(item.label.uppercased())
                            .font(.system(size: 9, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                            .lineLimit(1)
                            .frame(maxWidth: .infinity)
                    }
                    .frame(maxWidth: .infinity)
                }
            }
            .frame(height: 160)
            .padding(NeoTheme.Spacing.sm)
            .background(NeoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
        }
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoBarChart(
            title: "Notes This Week",
            items: [
                NeoBarItem(label: "Mon", value: 3, color: NeoTheme.Colors.accent),
                NeoBarItem(label: "Tue", value: 7, color: NeoTheme.Colors.colorSuccess),
                NeoBarItem(label: "Wed", value: 5, color: NeoTheme.Colors.accent),
                NeoBarItem(label: "Thu", value: 9, color: NeoTheme.Colors.colorWarning),
                NeoBarItem(label: "Fri", value: 4, color: NeoTheme.Colors.destructive),
                NeoBarItem(label: "Sat", value: 2, color: NeoTheme.Colors.accent),
                NeoBarItem(label: "Sun", value: 1, color: NeoTheme.Colors.muted),
            ]
        )
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
