import SwiftUI

struct AuroraSummaryItem: Identifiable {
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

struct AuroraSummaryCard: View {
    let title: String?
    let items: [AuroraSummaryItem]
    let columns: Int

    init(title: String? = nil, items: [AuroraSummaryItem], columns: Int = 2) {
        self.title = title
        self.items = items
        self.columns = columns
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textTertiary)
            }

            LazyVGrid(
                columns: Array(repeating: GridItem(.flexible()), count: columns),
                spacing: AuroraTheme.Spacing.sm
            ) {
                ForEach(items) { item in
                    VStack(alignment: .leading, spacing: 2) {
                        Text(item.value)
                            .font(AuroraDesignTokens.Typography.largeNumber)
                            .foregroundColor(item.color ?? AuroraTheme.Colors.textPrimary)

                        Text(item.label.uppercased())
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textTertiary)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
            }
        }
        .padding(AuroraTheme.Spacing.md)
        .auroraCard()
    }
}

#Preview {
    AuroraSummaryCard(
        title: "Overview",
        items: [
            AuroraSummaryItem(label: "Total Users", value: "2,847", color: AuroraTheme.Colors.accent),
            AuroraSummaryItem(label: "Active Now", value: "142", color: AuroraTheme.Colors.colorSuccess),
            AuroraSummaryItem(label: "New Today", value: "48", color: AuroraTheme.Colors.colorInfo),
            AuroraSummaryItem(label: "Conversion", value: "3.2%", color: AuroraTheme.Colors.colorWarning),
        ]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
