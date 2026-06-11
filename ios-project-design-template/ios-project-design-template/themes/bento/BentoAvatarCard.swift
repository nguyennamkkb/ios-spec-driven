import SwiftUI

struct BentoAvatarCard: View {
    let initials: String
    let name: String
    let role: String
    let stats: [(label: String, value: String)]

    init(initials: String, name: String, role: String, stats: [(String, String)]) {
        self.initials = initials
        self.name = name
        self.role = role
        self.stats = stats
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            HStack(spacing: BentoTheme.Spacing.sm) {
                Text(initials)
                    .font(.system(size: 18, weight: .bold))
                    .foregroundColor(BentoTheme.Colors.accent)
                    .frame(width: 44, height: 44)
                    .background(BentoTheme.Colors.accentSoft)
                    .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))

                VStack(alignment: .leading, spacing: 2) {
                    Text(name)
                        .font(BentoTheme.Typography.subheadline)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                    Text(role)
                        .font(.system(size: 12, weight: .regular))
                        .foregroundColor(BentoTheme.Colors.textTertiary)
                }

                Spacer(minLength: 0)
            }

            HStack(spacing: 0) {
                ForEach(Array(stats.enumerated()), id: \.offset) { index, stat in
                    VStack(spacing: 1) {
                        Text(stat.value)
                            .font(.system(size: 16, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                        Text(stat.label.uppercased())
                            .font(.system(size: 8, weight: .medium))
                            .foregroundColor(BentoTheme.Colors.textTertiary)
                    }
                    .frame(maxWidth: .infinity)

                    if index < stats.count - 1 {
                        Rectangle()
                            .fill(BentoTheme.Colors.divider)
                            .frame(width: BentoTheme.Border.width)
                            .frame(height: 28)
                    }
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
    BentoAvatarCard(
        initials: "JD", name: "John Doe", role: "Product Designer",
        stats: [("Projects", "12"), ("Tasks", "48"), ("Hours", "164")]
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
