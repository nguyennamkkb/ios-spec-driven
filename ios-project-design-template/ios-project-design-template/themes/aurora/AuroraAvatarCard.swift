import SwiftUI

struct AuroraAvatarCard: View {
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
        VStack(spacing: AuroraTheme.Spacing.md) {
            HStack(spacing: AuroraTheme.Spacing.sm) {
                Text(initials)
                    .font(.system(size: 18, weight: .bold))
                    .foregroundColor(AuroraTheme.Colors.accent)
                    .frame(width: 44, height: 44)
                    .background(AuroraTheme.Colors.accentSoft)
                    .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))

                VStack(alignment: .leading, spacing: 2) {
                    Text(name)
                        .font(AuroraTheme.Typography.subheadline)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text(role)
                        .font(.system(size: 12, weight: .regular))
                        .foregroundColor(AuroraTheme.Colors.textTertiary)
                }

                Spacer(minLength: 0)
            }

            HStack(spacing: 0) {
                ForEach(Array(stats.enumerated()), id: \.offset) { index, stat in
                    VStack(spacing: 1) {
                        Text(stat.value)
                            .font(.system(size: 16, weight: .bold))
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text(stat.label.uppercased())
                            .font(.system(size: 8, weight: .medium))
                            .foregroundColor(AuroraTheme.Colors.textTertiary)
                    }
                    .frame(maxWidth: .infinity)

                    if index < stats.count - 1 {
                        Rectangle()
                            .fill(AuroraTheme.Colors.divider)
                            .frame(width: AuroraTheme.Border.width)
                            .frame(height: 28)
                    }
                }
            }
        }
        .auroraCard()
    }
}

#Preview {
    AuroraAvatarCard(
        initials: "JD", name: "John Doe", role: "Product Designer",
        stats: [("Projects", "12"), ("Tasks", "48"), ("Hours", "164")]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
