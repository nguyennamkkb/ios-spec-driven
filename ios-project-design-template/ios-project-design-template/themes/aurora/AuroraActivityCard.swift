import SwiftUI

struct AuroraActivityItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let subtitle: String
    let time: String
    let color: Color

    init(icon: String, title: String, subtitle: String, time: String, color: Color = AuroraTheme.Colors.accent) {
        self.id = UUID().uuidString
        self.icon = icon
        self.title = title
        self.subtitle = subtitle
        self.time = time
        self.color = color
    }
}

struct AuroraActivityCard: View {
    let title: String
    let items: [AuroraActivityItem]

    init(title: String, items: [AuroraActivityItem]) {
        self.title = title
        self.items = items
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            Text(title.uppercased())
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textTertiary)

            ForEach(items) { item in
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Image(systemName: item.icon)
                        .font(.system(size: 14, weight: .semibold))
                        .foregroundColor(item.color)
                        .frame(width: 28, height: 28)
                        .background(item.color.opacity(0.12))
                        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))

                    VStack(alignment: .leading, spacing: 1) {
                        Text(item.title)
                            .font(AuroraTheme.Typography.subheadline)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text(item.subtitle)
                            .font(.system(size: 12, weight: .regular))
                            .foregroundColor(AuroraTheme.Colors.textTertiary)
                    }

                    Spacer(minLength: 0)

                    Text(item.time)
                        .font(.system(size: 10, weight: .medium))
                        .foregroundColor(AuroraTheme.Colors.textTertiary)
                }

                if item.id != items.last?.id {
                    Rectangle()
                        .fill(AuroraTheme.Colors.divider)
                        .frame(height: AuroraTheme.Border.width)
                        .padding(.leading, 36)
                }
            }
        }
        .padding(AuroraTheme.Spacing.md)
        .background(AuroraTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                .stroke(AuroraTheme.Colors.border, lineWidth: AuroraTheme.Border.width)
        )
    }
}

#Preview {
    AuroraActivityCard(
        title: "Recent Activity",
        items: [
            AuroraActivityItem(icon: "person.fill", title: "New user signed up", subtitle: "Sarah Chen created an account", time: "2m ago", color: AuroraTheme.Colors.colorSuccess),
            AuroraActivityItem(icon: "creditcard.fill", title: "Payment received", subtitle: "$249.00 from Acme Corp", time: "15m ago", color: AuroraTheme.Colors.accent),
            AuroraActivityItem(icon: "box.fill", title: "Order shipped", subtitle: "Order #2048 → John Doe", time: "1h ago", color: AuroraTheme.Colors.colorInfo),
            AuroraActivityItem(icon: "exclamationmark.circle", title: "Low stock alert", subtitle: "Widget Pro only 3 left", time: "2h ago", color: AuroraTheme.Colors.colorWarning),
        ]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
