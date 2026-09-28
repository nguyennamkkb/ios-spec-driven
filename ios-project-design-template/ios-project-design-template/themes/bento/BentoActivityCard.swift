import SwiftUI

struct BentoActivityItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let subtitle: String
    let time: String
    let color: Color

    init(icon: String, title: String, subtitle: String, time: String, color: Color = BentoTheme.Colors.accent) {
        self.id = UUID().uuidString
        self.icon = icon
        self.title = title
        self.subtitle = subtitle
        self.time = time
        self.color = color
    }
}

struct BentoActivityCard: View {
    let title: String
    let items: [BentoActivityItem]

    init(title: String, items: [BentoActivityItem]) {
        self.title = title
        self.items = items
    }

    var body: some View {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
            Text(title.uppercased())
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textTertiary)

            ForEach(items) { item in
                HStack(spacing: BentoTheme.Spacing.sm) {
                    Image(systemName: item.icon)
                        .font(.system(size: 14, weight: .semibold))
                        .foregroundColor(item.color)
                        .frame(width: 28, height: 28)
                        .background(item.color.opacity(0.12))
                        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))

                    VStack(alignment: .leading, spacing: 1) {
                        Text(item.title)
                            .font(BentoTheme.Typography.subheadline)
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                        Text(item.subtitle)
                            .font(.system(size: 12, weight: .regular))
                            .foregroundColor(BentoTheme.Colors.textTertiary)
                    }

                    Spacer(minLength: 0)

                    Text(item.time)
                        .font(.system(size: 10, weight: .medium))
                        .foregroundColor(BentoTheme.Colors.textTertiary)
                }

                if item.id != items.last?.id {
                    Rectangle()
                        .fill(BentoTheme.Colors.divider)
                        .frame(height: BentoTheme.Border.width)
                        .padding(.leading, 36)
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
    BentoActivityCard(
        title: "Recent Activity",
        items: [
            BentoActivityItem(icon: "person.fill", title: "New user signed up", subtitle: "Sarah Chen created an account", time: "2m ago", color: BentoTheme.Colors.colorSuccess),
            BentoActivityItem(icon: "creditcard.fill", title: "Payment received", subtitle: "$249.00 from Acme Corp", time: "15m ago", color: BentoTheme.Colors.accent),
            BentoActivityItem(icon: "box.fill", title: "Order shipped", subtitle: "Order #2048 → John Doe", time: "1h ago", color: BentoTheme.Colors.colorInfo),
            BentoActivityItem(icon: "exclamationmark.circle", title: "Low stock alert", subtitle: "Widget Pro only 3 left", time: "2h ago", color: BentoTheme.Colors.colorWarning),
        ]
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
