import SwiftUI

struct BentoAchievementData: Identifiable {
    let id: String
    let icon: String
    let title: String
    let description: String
    let isUnlocked: Bool
    let progress: Double

    init(id: String = UUID().uuidString, icon: String, title: String, description: String, isUnlocked: Bool = false, progress: Double = 0) {
        self.id = id
        self.icon = icon
        self.title = title
        self.description = description
        self.isUnlocked = isUnlocked
        self.progress = progress
    }
}

struct BentoAchievementCard: View {
    let achievement: BentoAchievementData

    var body: some View {
        VStack(spacing: 10) {
            ZStack {
                Circle()
                    .fill(achievement.isUnlocked ? BentoTheme.Colors.accentSoft : BentoTheme.Colors.border.opacity(0.1))
                    .frame(width: 56, height: 56)
                    .overlay(
                        Circle()
                            .stroke(achievement.isUnlocked ? BentoTheme.Colors.accent : BentoTheme.Colors.border.opacity(0.3), lineWidth: 2)
                    )

                Image(systemName: achievement.icon)
                    .font(.system(size: 24, weight: .bold))
                    .foregroundColor(achievement.isUnlocked ? BentoTheme.Colors.accent : BentoTheme.Colors.muted)

                if achievement.isUnlocked {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 16))
                        .foregroundColor(BentoTheme.Colors.colorSuccess)
                        .background(Circle().fill(BentoTheme.Colors.surface).frame(width: 14, height: 14))
                        .offset(x: 20, y: -20)
                }
            }

            Text(achievement.title.uppercased())
                .font(.system(size: 11, weight: .black))
                .foregroundColor(achievement.isUnlocked ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.textSecondary)
                .lineLimit(1)

            Text(achievement.description)
                .font(.system(size: 10, weight: .regular))
                .foregroundColor(BentoTheme.Colors.textSecondary)
                .lineLimit(2)
                .multilineTextAlignment(.center)

            if !achievement.isUnlocked && achievement.progress > 0 {
                GeometryReader { geo in
                    ZStack(alignment: .leading) {
                        Capsule()
                            .fill(BentoTheme.Colors.border.opacity(0.15))
                            .frame(height: 4)
                        Capsule()
                            .fill(BentoTheme.Colors.accent)
                            .frame(width: geo.size.width * achievement.progress, height: 4)
                    }
                }
                .frame(height: 4)
            }
        }
        .padding(14)
        .frame(maxWidth: .infinity)
        .background(BentoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
        .saturation(achievement.isUnlocked ? 1 : 0.4)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
    }
}

struct BentoAchievementGrid: View {
    let achievements: [BentoAchievementData]
    let columns: Int

    init(achievements: [BentoAchievementData], columns: Int = 2) {
        self.achievements = achievements
        self.columns = columns
    }

    private var unlockedCount: Int {
        achievements.filter(\.isUnlocked).count
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            HStack {
                Text("\(unlockedCount)/\(achievements.count) UNLOCKED")
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                Spacer()
            }

            LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: BentoTheme.Spacing.sm), count: columns), spacing: BentoTheme.Spacing.sm) {
                ForEach(achievements) { achievement in
                    BentoAchievementCard(achievement: achievement)
                }
            }
        }
    }
}

#Preview {
    ScrollView {
        BentoAchievementGrid(
            achievements: [
                BentoAchievementData(icon: "pencil.line", title: "First Note", description: "Create your first note", isUnlocked: true),
                BentoAchievementData(icon: "star.fill", title: "Note Master", description: "Create 100 notes", isUnlocked: true),
                BentoAchievementData(icon: "flame.fill", title: "On Fire", description: "7-day streak", isUnlocked: false, progress: 0.6),
                BentoAchievementData(icon: "folder.fill", title: "Organizer", description: "Create 5 folders", isUnlocked: false, progress: 0.4),
                BentoAchievementData(icon: "tag.fill", title: "Tag Collector", description: "Add 10 tags", isUnlocked: true),
                BentoAchievementData(icon: "archivebox.fill", title: "Archiver", description: "Archive 20 notes", isUnlocked: false, progress: 0.15),
            ]
        )
        .padding()
    }
    .background(BentoTheme.Colors.background)
}
