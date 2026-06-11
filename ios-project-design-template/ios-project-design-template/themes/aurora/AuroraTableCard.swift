import SwiftUI

struct AuroraTableRow: Identifiable {
    let id: String
    let icon: String
    let title: String
    let subtitle: String
    let value: String
    let valueColor: Color?

    init(icon: String, title: String, subtitle: String, value: String, valueColor: Color? = nil) {
        self.id = UUID().uuidString
        self.icon = icon
        self.title = title
        self.subtitle = subtitle
        self.value = value
        self.valueColor = valueColor
    }
}

struct AuroraTableCard: View {
    let title: String
    let rows: [AuroraTableRow]

    init(title: String, rows: [AuroraTableRow]) {
        self.title = title
        self.rows = rows
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Text(title.uppercased())
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textTertiary)
                .padding(.bottom, AuroraTheme.Spacing.sm)

            ForEach(Array(rows.enumerated()), id: \.element.id) { index, row in
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Image(systemName: row.icon)
                        .font(AuroraTheme.Typography.body)
                        .foregroundColor(row.valueColor ?? AuroraTheme.Colors.textTertiary)
                        .frame(width: 24)

                    VStack(alignment: .leading, spacing: 1) {
                        Text(row.title)
                            .font(AuroraTheme.Typography.subheadline)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text(row.subtitle)
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textTertiary)
                    }

                    Spacer(minLength: 0)

                    Text(row.value)
                        .font(AuroraTheme.Typography.subheadline)
                        .foregroundColor(row.valueColor ?? AuroraTheme.Colors.textPrimary)
                }
                .padding(.vertical, AuroraTheme.Spacing.xs)

                if index < rows.count - 1 {
                    Rectangle()
                        .fill(AuroraTheme.Colors.divider)
                        .frame(height: AuroraTheme.Border.width)
                        .padding(.leading, 28)
                }
            }
        }
        .padding(AuroraTheme.Spacing.md)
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

#Preview {
    AuroraTableCard(
        title: "Recent Transactions",
        rows: [
            AuroraTableRow(icon: "arrow.up", title: "Acme Corp", subtitle: "Invoice #2048", value: "+$2,400.00", valueColor: AuroraTheme.Colors.colorSuccess),
            AuroraTableRow(icon: "arrow.down", title: "AWS Hosting", subtitle: "Monthly subscription", value: "-$89.00", valueColor: AuroraTheme.Colors.destructive),
            AuroraTableRow(icon: "arrow.up", title: "Design Studio", subtitle: "Project deposit", value: "+$1,200.00", valueColor: AuroraTheme.Colors.colorSuccess),
            AuroraTableRow(icon: "arrow.down", title: "Office Supplies", subtitle: "Amazon order", value: "-$45.50", valueColor: AuroraTheme.Colors.destructive),
        ]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
