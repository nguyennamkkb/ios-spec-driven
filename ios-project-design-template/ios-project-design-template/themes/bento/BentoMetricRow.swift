import SwiftUI

struct BentoMetricItem: Identifiable {
    let id: String
    let label: String
    let value: String
    let color: Color

    init(label: String, value: String, color: Color = BentoTheme.Colors.textPrimary) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct BentoMetricRow: View {
    let items: [BentoMetricItem]

    init(items: [BentoMetricItem]) {
        self.items = items
    }

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                VStack(spacing: 2) {
                    Text(item.value)
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(item.color)
                    Text(item.label.uppercased())
                        .font(.system(size: 8, weight: .medium))
                        .foregroundColor(BentoTheme.Colors.textTertiary)
                        .multilineTextAlignment(.center)
                }
                .frame(maxWidth: .infinity)

                if index < items.count - 1 {
                    Rectangle()
                        .fill(BentoTheme.Colors.divider)
                        .frame(width: BentoTheme.Border.width)
                        .frame(height: 32)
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
    BentoMetricRow(items: [
        BentoMetricItem(label: "Total", value: "2,847", color: BentoTheme.Colors.accent),
        BentoMetricItem(label: "Active", value: "1,203", color: BentoTheme.Colors.colorSuccess),
        BentoMetricItem(label: "Pending", value: "89", color: BentoTheme.Colors.colorWarning),
        BentoMetricItem(label: "Failed", value: "12", color: BentoTheme.Colors.destructive),
    ])
    .padding()
    .background(BentoTheme.Colors.background)
}
