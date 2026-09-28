import SwiftUI

struct NeoMilestoneData: Identifiable {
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

struct NeoMilestoneCard: View {
    let milestone: NeoMilestoneData

    var body: some View {
        NeoCard {
            HStack(spacing: NeoTheme.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .fill(milestone.isReached ? NeoTheme.Colors.colorSuccess : NeoTheme.Colors.surface)
                        .frame(width: 52, height: 52)
                        .overlay(
                            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                        )

                    Image(systemName: milestone.icon)
                        .font(.system(size: 22, weight: .bold))
                        .foregroundColor(milestone.isReached ? NeoTheme.Colors.surface : NeoTheme.Colors.accent)
                }

                VStack(alignment: .leading, spacing: NeoTheme.Spacing.xs) {
                    Text(milestone.title.uppercased())
                        .font(.system(size: 12, weight: .black))
                        .foregroundColor(NeoTheme.Colors.textPrimary)

                    Text("\(milestone.value)\(milestone.unit.isEmpty ? "" : " ")\(milestone.unit) / \(milestone.target)\(milestone.unit.isEmpty ? "" : " ")\(milestone.unit)")
                        .font(.system(size: 11, weight: .medium))
                        .foregroundColor(NeoTheme.Colors.textSecondary)

                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            RoundedRectangle(cornerRadius: 3)
                                .fill(NeoTheme.Colors.border.opacity(0.15))
                                .frame(height: 6)
                            RoundedRectangle(cornerRadius: 3)
                                .fill(milestone.isReached ? NeoTheme.Colors.colorSuccess : NeoTheme.Colors.accent)
                                .frame(width: geo.size.width * milestone.progress, height: 6)
                        }
                    }
                    .frame(height: 6)
                }

                Spacer()

                if milestone.isReached {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 22, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.colorSuccess)
                } else {
                    Text("\(Int(milestone.progress * 100))%")
                        .font(.system(size: 14, weight: .black))
                        .foregroundColor(NeoTheme.Colors.accent)
                }
            }
        }
    }
}

struct NeoMilestoneList: View {
    let milestones: [NeoMilestoneData]

    var body: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            ForEach(milestones) { milestone in
                NeoMilestoneCard(milestone: milestone)
            }
        }
    }
}

struct NeoMilestoneSummary: View {
    let reached: Int
    let total: Int

    var body: some View {
        HStack(spacing: 0) {
            VStack(spacing: 2) {
                Text("\(reached)")
                    .font(NeoTheme.Typography.title)
                    .foregroundColor(NeoTheme.Colors.colorSuccess)
                Text("REACHED")
                    .font(.system(size: 9, weight: .black))
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)

            Rectangle()
                .fill(NeoTheme.Colors.border)
                .frame(width: NeoTheme.Border.width)
                .frame(height: 40)

            VStack(spacing: 2) {
                Text("\(total)")
                    .font(NeoTheme.Typography.title)
                    .foregroundColor(NeoTheme.Colors.textPrimary)
                Text("TOTAL")
                    .font(.system(size: 9, weight: .black))
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)

            Rectangle()
                .fill(NeoTheme.Colors.border)
                .frame(width: NeoTheme.Border.width)
                .frame(height: 40)

            VStack(spacing: 2) {
                Text("\(Int(Double(reached) / Double(max(total, 1)) * 100))%")
                    .font(NeoTheme.Typography.title)
                    .foregroundColor(NeoTheme.Colors.accent)
                Text("COMPLETE")
                    .font(.system(size: 9, weight: .black))
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }
            .frame(maxWidth: .infinity)
        }
        .padding(NeoTheme.Spacing.md)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
    }
}

#Preview {
    ScrollView {
        VStack(spacing: NeoTheme.Spacing.lg) {
            NeoMilestoneSummary(reached: 3, total: 8)

            NeoMilestoneList(milestones: [
                NeoMilestoneData(icon: "note.text", title: "Notes Created", value: 50, target: 100, unit: "notes"),
                NeoMilestoneData(icon: "flame.fill", title: "Day Streak", value: 7, target: 7, unit: "days"),
                NeoMilestoneData(icon: "folder.fill", title: "Folders", value: 3, target: 5, unit: "folders"),
                NeoMilestoneData(icon: "tag.fill", title: "Tags Used", value: 8, target: 10, unit: "tags"),
            ])
        }
        .padding()
    }
    .background(NeoTheme.Colors.background)
}
