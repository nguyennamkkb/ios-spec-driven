import SwiftUI

struct GoalCard: View {
    let emoji: String
    let activityName: String
    let currentCount: Int
    let frequency: Int
    let progress: Float
    let progressColor: Color
    let moodInsight: String

    private var isCompleted: Bool { currentCount >= frequency }

    var body: some View {
        HStack(spacing: AppTokens.Spacing.md) {
            // Activity Icon
            ZStack {
                RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                    .fill(isCompleted ? Color.appSuccessSoft : Color.appAccentSoft)
                    .frame(width: 48, height: 48)

                if isCompleted {
                    Image(systemName: "checkmark.circle.fill")
                        .font(.system(size: 22))
                        .foregroundColor(Color.appSuccess)
                } else {
                    Text(emoji)
                        .font(.system(size: 22))
                }
            }

            // Content
            VStack(alignment: .leading, spacing: AppTokens.Spacing.xs) {
                HStack {
                    Text(activityName)
                        .font(AppTokens.Font.headline())
                        .foregroundColor(Color.appTextPrimary)
                        .strikethrough(isCompleted, color: Color.appSuccess)

                    Spacer()

                    Text("\(min(currentCount, frequency))/\(frequency)")
                        .font(AppTokens.Font.caption(.bold))
                        .foregroundColor(isCompleted ? Color.appSuccess : Color.appTextSecondary)
                }

                // Progress Bar
                GeometryReader { geo in
                    ZStack(alignment: .leading) {
                        Capsule()
                            .fill(Color.appSurface)
                        Capsule()
                            .fill(isCompleted ? Color.appSuccess : Color.appAccent)
                            .frame(width: geo.size.width * CGFloat(progress))
                            .animation(AppTokens.Animation.spring, value: progress)
                    }
                }
                .frame(height: 6)

                if !moodInsight.isEmpty {
                    Text(moodInsight)
                        .font(AppTokens.Font.caption())
                        .foregroundColor(Color.appTextSecondary)
                }
            }
        }
        .padding(AppTokens.Spacing.md)
        .background(Color.appSurfaceElevated)
        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
        .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
        .overlay(
            RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous)
                .stroke(isCompleted ? Color.appSuccess.opacity(0.3) : Color.clear, lineWidth: 1.5)
        )
    }
}

#Preview {
    VStack(spacing: 12) {
        GoalCard(emoji: "🏋️", activityName: "Tập thể dục", currentCount: 3, frequency: 5, progress: 0.6, progressColor: .yellow, moodInsight: "Tập xong tâm trạng 4.2★")
        GoalCard(emoji: "📖", activityName: "Đọc sách", currentCount: 2, frequency: 2, progress: 1.0, progressColor: .green, moodInsight: "Đọc xong tâm trạng 4.5★")
    }
    .padding()
}
