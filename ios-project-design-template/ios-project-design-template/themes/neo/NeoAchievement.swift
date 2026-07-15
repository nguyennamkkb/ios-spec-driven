import SwiftUI

struct NeoAchievementData: Identifiable {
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

struct NeoAchievementCard: View {
    let achievement: NeoAchievementData

    var body: some View {
        VStack(spacing: 10) {
            ZStack {
                Circle()
                    .fill(achievement.isUnlocked ? NeoTheme.Colors.accentSoft : NeoTheme.Colors.border.opacity(0.1))
                    .frame(width: 56, height: 56)
                    .overlay(
                        Circle()
                            .stroke(achievement.isUnlocked ? NeoTheme.Colors.accent : NeoTheme.Colors.border.opacity(0.3), lineWidth: 2)
                    )

                Image(systemName: achievement.icon)
                    .font(.system(size: 24, weight: .bold))
                    .foregroundColor(achievement.isUnlocked ? NeoTheme.Colors.accent : NeoTheme.Colors.muted)

                if achievement.isUnlocked {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 16))
                        .foregroundColor(NeoTheme.Colors.colorSuccess)
                        .background(Circle().fill(NeoTheme.Colors.surface).frame(width: 14, height: 14))
                        .offset(x: 20, y: -20)
                }
            }

            Text(achievement.title.uppercased())
                .font(.system(size: 11, weight: .black))
                .foregroundColor(achievement.isUnlocked ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.textSecondary)
                .lineLimit(1)

            Text(achievement.description)
                .font(.system(size: 10, weight: .regular))
                .foregroundColor(NeoTheme.Colors.textSecondary)
                .lineLimit(2)
                .multilineTextAlignment(.center)

            if !achievement.isUnlocked && achievement.progress > 0 {
                GeometryReader { geo in
                    ZStack(alignment: .leading) {
                        Capsule()
                            .fill(NeoTheme.Colors.border.opacity(0.15))
                            .frame(height: 4)
                        Capsule()
                            .fill(NeoTheme.Colors.accent)
                            .frame(width: geo.size.width * achievement.progress, height: 4)
                    }
                }
                .frame(height: 4)
            }
        }
        .padding(14)
        .frame(maxWidth: .infinity)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
        .saturation(achievement.isUnlocked ? 1 : 0.4)
    }
}

struct NeoAchievementGrid: View {
    let achievements: [NeoAchievementData]
    let columns: Int

    init(achievements: [NeoAchievementData], columns: Int = 2) {
        self.achievements = achievements
        self.columns = columns
    }

    private var unlockedCount: Int {
        achievements.filter(\.isUnlocked).count
    }

    var body: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            HStack {
                Text("\(unlockedCount)/\(achievements.count) UNLOCKED")
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                Spacer()
            }

            LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: NeoTheme.Spacing.sm), count: columns), spacing: NeoTheme.Spacing.sm) {
                ForEach(achievements) { achievement in
                    NeoAchievementCard(achievement: achievement)
                }
            }
        }
    }
}

#Preview {
    ScrollView {
        NeoAchievementGrid(
            achievements: [
                NeoAchievementData(icon: "pencil.line", title: "First Note", description: "Create your first note", isUnlocked: true),
                NeoAchievementData(icon: "star.fill", title: "Note Master", description: "Create 100 notes", isUnlocked: true),
                NeoAchievementData(icon: "flame.fill", title: "On Fire", description: "7-day streak", isUnlocked: false, progress: 0.6),
                NeoAchievementData(icon: "folder.fill", title: "Organizer", description: "Create 5 folders", isUnlocked: false, progress: 0.4),
                NeoAchievementData(icon: "tag.fill", title: "Tag Collector", description: "Add 10 tags", isUnlocked: true),
                NeoAchievementData(icon: "archivebox.fill", title: "Archiver", description: "Archive 20 notes", isUnlocked: false, progress: 0.15),
            ]
        )
        .padding()
    }
    .background(NeoTheme.Colors.background)
}
