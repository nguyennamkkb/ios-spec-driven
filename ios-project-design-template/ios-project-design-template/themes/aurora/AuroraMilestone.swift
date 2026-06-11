import SwiftUI

struct AuroraMilestoneData: Identifiable {
    let id: String
    let icon: String
    let title: String
    let value: Int
    let target: Int
    let unit: String

    init(id: String = UUID().uuidString, icon: String, title: String, value: Int, target: Int, unit: String = "") {
        self.id = id
        self.icon = icon
        self.title = title
        self.value = value
        self.target = target
        self.unit = unit
    }

    var progress: Double { target > 0 ? min(Double(value) / Double(target), 1) : 0 }
    var isReached: Bool { value >= target }
}

struct AuroraMilestoneCard: View {
    let milestone: AuroraMilestoneData

    var body: some View {
        AuroraCard {
            HStack(spacing: AuroraTheme.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .fill(milestone.isReached ? AuroraTheme.Colors.colorSuccess : AuroraTheme.Colors.glassBackground)
                        .frame(width: 56, height: 56)
                        .background(
                            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                .fill(.ultraThinMaterial)
                        )
                        .overlay(
                            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                        )

                    Image(systemName: milestone.icon)
                        .font(.system(size: 22, weight: .bold))
                        .foregroundColor(milestone.isReached ? .white : AuroraTheme.Colors.accent)
                }

                VStack(alignment: .leading, spacing: AuroraTheme.Spacing.xs) {
                    Text(milestone.title.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)

                    Text("\(milestone.value)\(milestone.unit.isEmpty ? "" : " ")\(milestone.unit) / \(milestone.target)\(milestone.unit.isEmpty ? "" : " ")\(milestone.unit)")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)

                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            RoundedRectangle(cornerRadius: 3)
                                .fill(AuroraTheme.Colors.border.opacity(0.15))
                                .frame(height: 6)
                            RoundedRectangle(cornerRadius: 3)
                                .fill(milestone.isReached ? AuroraTheme.Colors.colorSuccess : AuroraTheme.Colors.accent)
                                .frame(width: geo.size.width * milestone.progress, height: 6)
                        }
                    }
                    .frame(height: 6)
                }

                Spacer()

                if milestone.isReached {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 22, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.colorSuccess)
                } else {
                    Text("\(Int(milestone.progress * 100))%")
                        .font(AuroraTheme.Typography.subheadline)
                        .foregroundColor(AuroraTheme.Colors.accent)
                }
            }
        }
    }
}

struct AuroraMilestoneList: View {
    let milestones: [AuroraMilestoneData]

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.md) {
            ForEach(milestones) { milestone in
                AuroraMilestoneCard(milestone: milestone)
            }
        }
    }
}

struct AuroraMilestoneSummary: View {
    let reached: Int
    let total: Int

    var body: some View {
        HStack(spacing: 0) {
            VStack(spacing: 2) {
                Text("\(reached)")
                    .font(AuroraTheme.Typography.title)
                    .foregroundColor(AuroraTheme.Colors.colorSuccess)
                Text("REACHED")
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)

            Rectangle()
                .fill(AuroraTheme.Colors.divider)
                .frame(width: AuroraTheme.Border.width)
                .frame(height: 40)

            VStack(spacing: 2) {
                Text("\(total)")
                    .font(AuroraTheme.Typography.title)
                    .foregroundColor(AuroraTheme.Colors.textPrimary)
                Text("TOTAL")
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)

                Rectangle()
                    .fill(AuroraTheme.Colors.divider)
                    .frame(width: AuroraTheme.Border.width)
                    .frame(height: 40)

                VStack(spacing: 2) {
                    Text("\(Int(Double(reached) / Double(max(total, 1)) * 100))%")
                        .font(AuroraTheme.Typography.title)
                        .foregroundColor(AuroraTheme.Colors.accent)
                    Text("COMPLETE")
                        .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)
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
    ScrollView {
        VStack(spacing: AuroraTheme.Spacing.lg) {
            AuroraMilestoneSummary(reached: 3, total: 8)

            AuroraMilestoneList(milestones: [
                AuroraMilestoneData(icon: "note.text", title: "Notes Created", value: 50, target: 100, unit: "notes"),
                AuroraMilestoneData(icon: "flame.fill", title: "Day Streak", value: 7, target: 7, unit: "days"),
                AuroraMilestoneData(icon: "folder.fill", title: "Folders", value: 3, target: 5, unit: "folders"),
                AuroraMilestoneData(icon: "tag.fill", title: "Tags Used", value: 8, target: 10, unit: "tags"),
            ])
        }
        .padding()
    }
    .background(AuroraTheme.Colors.background)
}
