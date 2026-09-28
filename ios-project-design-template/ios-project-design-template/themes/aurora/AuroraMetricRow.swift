import SwiftUI

struct AuroraMetricItem: Identifiable {
    let id: String
    let label: String
    let value: String
    let color: Color

    init(label: String, value: String, color: Color = AuroraTheme.Colors.textPrimary) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct AuroraMetricRow: View {
    let items: [AuroraMetricItem]

    init(items: [AuroraMetricItem]) {
        self.items = items
    }

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                VStack(spacing: 2) {
                    Text(item.value)
                        .font(AuroraTheme.Typography.subheadline)
                        .foregroundColor(item.color)
                    Text(item.label.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textTertiary)
                        .multilineTextAlignment(.center)
                }
                .frame(maxWidth: .infinity)

                if index < items.count - 1 {
                    Rectangle()
                        .fill(AuroraTheme.Colors.divider)
                        .frame(width: AuroraTheme.Border.width)
                        .frame(height: 32)
                }
            }
        }
        .padding(AuroraTheme.Spacing.md)
        .auroraCard()
    }
}

#Preview {
    AuroraMetricRow(items: [
        AuroraMetricItem(label: "Total", value: "2,847", color: AuroraTheme.Colors.accent),
        AuroraMetricItem(label: "Active", value: "1,203", color: AuroraTheme.Colors.colorSuccess),
        AuroraMetricItem(label: "Pending", value: "89", color: AuroraTheme.Colors.colorWarning),
        AuroraMetricItem(label: "Failed", value: "12", color: AuroraTheme.Colors.destructive),
    ])
    .padding()
    .background(AuroraTheme.Colors.background)
}
