import SwiftUI

struct BentoTableRow: Identifiable {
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

struct BentoTableCard: View {
    let title: String
    let rows: [BentoTableRow]

    init(title: String, rows: [BentoTableRow]) {
        self.title = title
        self.rows = rows
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Text(title.uppercased())
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textTertiary)
                .padding(.bottom, BentoTheme.Spacing.sm)

            ForEach(Array(rows.enumerated()), id: \.element.id) { index, row in
                HStack(spacing: BentoTheme.Spacing.sm) {
                    Image(systemName: row.icon)
                        .font(.system(size: 14, weight: .semibold))
                        .foregroundColor(row.valueColor ?? BentoTheme.Colors.textTertiary)
                        .frame(width: 24)

                    VStack(alignment: .leading, spacing: 1) {
                        Text(row.title)
                            .font(.system(size: 14, weight: .semibold))
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                        Text(row.subtitle)
                            .font(.system(size: 11, weight: .regular))
                            .foregroundColor(BentoTheme.Colors.textTertiary)
                    }

                    Spacer(minLength: 0)

                    Text(row.value)
                        .font(.system(size: 14, weight: .semibold))
                        .foregroundColor(row.valueColor ?? BentoTheme.Colors.textPrimary)
                }
                .padding(.vertical, BentoTheme.Spacing.xs)

                if index < rows.count - 1 {
                    Rectangle()
                        .fill(BentoTheme.Colors.divider)
                        .frame(height: BentoTheme.Border.width)
                        .padding(.leading, 28)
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
    BentoTableCard(
        title: "Recent Transactions",
        rows: [
            BentoTableRow(icon: "arrow.up", title: "Acme Corp", subtitle: "Invoice #2048", value: "+$2,400.00", valueColor: BentoTheme.Colors.colorSuccess),
            BentoTableRow(icon: "arrow.down", title: "AWS Hosting", subtitle: "Monthly subscription", value: "-$89.00", valueColor: BentoTheme.Colors.destructive),
            BentoTableRow(icon: "arrow.up", title: "Design Studio", subtitle: "Project deposit", value: "+$1,200.00", valueColor: BentoTheme.Colors.colorSuccess),
            BentoTableRow(icon: "arrow.down", title: "Office Supplies", subtitle: "Amazon order", value: "-$45.50", valueColor: BentoTheme.Colors.destructive),
        ]
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
