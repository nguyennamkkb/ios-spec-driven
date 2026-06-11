import SwiftUI

struct BentoSummaryItem: Identifiable {
    let id: String
    let label: String
    let value: String
    let color: Color?

    init(label: String, value: String, color: Color? = nil) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct BentoSummaryCard: View {
    let title: String?
    let items: [BentoSummaryItem]
    let columns: Int

    init(title: String? = nil, items: [BentoSummaryItem], columns: Int = 2) {
        self.title = title
        self.items = items
        self.columns = columns
    }

    var body: some View {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textTertiary)
            }

            LazyVGrid(
                columns: Array(repeating: GridItem(.flexible()), count: columns),
                spacing: BentoTheme.Spacing.sm
            ) {
                ForEach(items) { item in
                    VStack(alignment: .leading, spacing: 2) {
                        Text(item.value)
                            .font(BentoDesignTokens.Typography.largeNumber)
                            .foregroundColor(item.color ?? BentoTheme.Colors.textPrimary)

                        Text(item.label.uppercased())
                            .font(.system(size: 9, weight: .medium))
                            .foregroundColor(BentoTheme.Colors.textTertiary)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
            }
        }
        .padding(BentoTheme.Spacing.md)
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    BentoSummaryCard(
        title: "Overview",
        items: [
            BentoSummaryItem(label: "Total Users", value: "2,847", color: BentoTheme.Colors.accent),
            BentoSummaryItem(label: "Active Now", value: "142", color: BentoTheme.Colors.colorSuccess),
            BentoSummaryItem(label: "New Today", value: "48", color: BentoTheme.Colors.colorInfo),
            BentoSummaryItem(label: "Conversion", value: "3.2%", color: BentoTheme.Colors.colorWarning),
        ]
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
