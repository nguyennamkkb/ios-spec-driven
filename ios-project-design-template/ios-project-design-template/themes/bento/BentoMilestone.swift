import SwiftUI

struct BentoMilestoneData: Identifiable {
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

struct BentoMilestoneCard: View {
    let milestone: BentoMilestoneData

    var body: some View {
        BentoCard {
            HStack(spacing: BentoTheme.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                        .fill(milestone.isReached ? BentoTheme.Colors.colorSuccess : BentoTheme.Colors.surface)
                        .frame(width: 56, height: 56)
                        .overlay(
                            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                        )

                    Image(systemName: milestone.icon)
                        .font(.system(size: 22, weight: .bold))
                        .foregroundColor(milestone.isReached ? BentoTheme.Colors.surface : BentoTheme.Colors.accent)
                }

                VStack(alignment: .leading, spacing: BentoTheme.Spacing.xs) {
                    Text(milestone.title.uppercased())
                        .font(.system(size: 12, weight: .black))
                        .foregroundColor(BentoTheme.Colors.textPrimary)

                    Text("\(milestone.value)\(milestone.unit.isEmpty ? "" : " ")\(milestone.unit) / \(milestone.target)\(milestone.unit.isEmpty ? "" : " ")\(milestone.unit)")
                        .font(.system(size: 11, weight: .medium))
                        .foregroundColor(BentoTheme.Colors.textSecondary)

                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            RoundedRectangle(cornerRadius: 3)
                                .fill(BentoTheme.Colors.border.opacity(0.15))
                                .frame(height: 6)
                            RoundedRectangle(cornerRadius: 3)
                                .fill(milestone.isReached ? BentoTheme.Colors.colorSuccess : BentoTheme.Colors.accent)
                                .frame(width: geo.size.width * milestone.progress, height: 6)
                        }
                    }
                    .frame(height: 6)
                }

                Spacer()

                if milestone.isReached {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 22, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.colorSuccess)
                } else {
                    Text("\(Int(milestone.progress * 100))%")
                        .font(.system(size: 14, weight: .black))
                        .foregroundColor(BentoTheme.Colors.accent)
                }
            }
        }
    }
}

struct BentoMilestoneList: View {
    let milestones: [BentoMilestoneData]

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            ForEach(milestones) { milestone in
                BentoMilestoneCard(milestone: milestone)
            }
        }
    }
}

struct BentoMilestoneSummary: View {
    let reached: Int
    let total: Int

    var body: some View {
        HStack(spacing: 0) {
            VStack(spacing: 2) {
                Text("\(reached)")
                    .font(BentoTheme.Typography.title)
                    .foregroundColor(BentoTheme.Colors.colorSuccess)
                Text("REACHED")
                    .font(.system(size: 9, weight: .black))
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)

            Rectangle()
                .fill(BentoTheme.Colors.border)
                .frame(width: BentoTheme.Border.width)
                .frame(height: 40)

            VStack(spacing: 2) {
                Text("\(total)")
                    .font(BentoTheme.Typography.title)
                    .foregroundColor(BentoTheme.Colors.textPrimary)
                Text("TOTAL")
                    .font(.system(size: 9, weight: .black))
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)

            Rectangle()
                .fill(BentoTheme.Colors.border)
                .frame(width: BentoTheme.Border.width)
                .frame(height: 40)

            VStack(spacing: 2) {
                Text("\(Int(Double(reached) / Double(max(total, 1)) * 100))%")
                    .font(BentoTheme.Typography.title)
                    .foregroundColor(BentoTheme.Colors.accent)
                Text("COMPLETE")
                    .font(.system(size: 9, weight: .black))
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)
        }
        .padding(BentoTheme.Spacing.md)
        .background(BentoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    ScrollView {
        VStack(spacing: BentoTheme.Spacing.lg) {
            BentoMilestoneSummary(reached: 3, total: 8)

            BentoMilestoneList(milestones: [
                BentoMilestoneData(icon: "note.text", title: "Notes Created", value: 50, target: 100, unit: "notes"),
                BentoMilestoneData(icon: "flame.fill", title: "Day Streak", value: 7, target: 7, unit: "days"),
                BentoMilestoneData(icon: "folder.fill", title: "Folders", value: 3, target: 5, unit: "folders"),
                BentoMilestoneData(icon: "tag.fill", title: "Tags Used", value: 8, target: 10, unit: "tags"),
            ])
        }
        .padding()
    }
    .background(BentoTheme.Colors.background)
}
