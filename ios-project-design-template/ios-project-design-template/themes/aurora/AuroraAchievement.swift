import SwiftUI

struct AuroraAchievementData: Identifiable {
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

struct AuroraAchievementCard: View {
    let achievement: AuroraAchievementData

    var body: some View {
        VStack(spacing: 10) {
            ZStack {
                Circle()
                    .fill(achievement.isUnlocked ? AuroraTheme.Colors.accentSoft : AuroraTheme.Colors.border.opacity(0.1))
                    .frame(width: 56, height: 56)
                    .overlay(
                        Circle()
                            .stroke(achievement.isUnlocked ? AuroraTheme.Colors.accent : AuroraTheme.Colors.border.opacity(0.3), lineWidth: 2)
                    )

                Image(systemName: achievement.icon)
                    .font(.system(size: 24, weight: .bold))
                    .foregroundColor(achievement.isUnlocked ? AuroraTheme.Colors.accent : AuroraTheme.Colors.muted)

                if achievement.isUnlocked {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 16))
                        .foregroundColor(AuroraTheme.Colors.colorSuccess)
                        .background(Circle().fill(AuroraTheme.Colors.surface).frame(width: 14, height: 14))
                        .offset(x: 20, y: -20)
                }
            }

            Text(achievement.title.uppercased())
                .font(.system(size: 11, weight: .black))
                .foregroundColor(achievement.isUnlocked ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.textSecondary)
                .lineLimit(1)

            Text(achievement.description)
                .font(.system(size: 10, weight: .regular))
                .foregroundColor(AuroraTheme.Colors.textSecondary)
                .lineLimit(2)
                .multilineTextAlignment(.center)

            if !achievement.isUnlocked && achievement.progress > 0 {
                GeometryReader { geo in
                    ZStack(alignment: .leading) {
                        Capsule()
                            .fill(AuroraTheme.Colors.border.opacity(0.15))
                            .frame(height: 4)
                        Capsule()
                            .fill(AuroraTheme.Colors.accent)
                            .frame(width: geo.size.width * achievement.progress, height: 4)
                    }
                }
                .frame(height: 4)
            }
        }
        .padding(14)
        .frame(maxWidth: .infinity)
        .background(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .fill(AuroraTheme.Colors.glassBackground)
                .background(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .fill(.ultraThinMaterial)
                )
        )
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
        .saturation(achievement.isUnlocked ? 1 : 0.4)
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
    }
}

struct AuroraAchievementGrid: View {
    let achievements: [AuroraAchievementData]
    let columns: Int

    init(achievements: [AuroraAchievementData], columns: Int = 2) {
        self.achievements = achievements
        self.columns = columns
    }

    private var unlockedCount: Int {
        achievements.filter(\.isUnlocked).count
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.md) {
            HStack {
                Text("\(unlockedCount)/\(achievements.count) UNLOCKED")
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
                Spacer()
            }

            LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: AuroraTheme.Spacing.sm), count: columns), spacing: AuroraTheme.Spacing.sm) {
                ForEach(achievements) { achievement in
                    AuroraAchievementCard(achievement: achievement)
                }
            }
        }
    }
}

#Preview {
    ScrollView {
        AuroraAchievementGrid(
            achievements: [
                AuroraAchievementData(icon: "pencil.line", title: "First Note", description: "Create your first note", isUnlocked: true),
                AuroraAchievementData(icon: "star.fill", title: "Note Master", description: "Create 100 notes", isUnlocked: true),
                AuroraAchievementData(icon: "flame.fill", title: "On Fire", description: "7-day streak", isUnlocked: false, progress: 0.6),
                AuroraAchievementData(icon: "folder.fill", title: "Organizer", description: "Create 5 folders", isUnlocked: false, progress: 0.4),
                AuroraAchievementData(icon: "tag.fill", title: "Tag Collector", description: "Add 10 tags", isUnlocked: true),
                AuroraAchievementData(icon: "archivebox.fill", title: "Archiver", description: "Archive 20 notes", isUnlocked: false, progress: 0.15),
            ]
        )
        .padding()
    }
    .background(AuroraTheme.Colors.background)
}
