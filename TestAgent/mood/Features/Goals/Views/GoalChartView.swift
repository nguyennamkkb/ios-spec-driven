import SwiftUI

struct GoalChartView: View {
    let correlation: GoalCorrelation?

    var body: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Capsule()
                .fill(Color.appTextTertiary)
                .frame(width: 36, height: 4)
                .padding(.top, AppTokens.Spacing.sm)

            if let corr = correlation {
                Text("Tương quan: Mục tiêu vs. Tâm trạng")
                    .font(AppTokens.Font.headline())
                    .foregroundColor(Color.appTextPrimary)

                HStack(spacing: AppTokens.Spacing.xl) {
                    moodColumn(
                        label: "Đạt mục tiêu",
                        mood: corr.achievedAvgMood,
                        days: corr.achievedDays,
                        color: Color.appSuccess
                    )

                    moodColumn(
                        label: "Không đạt",
                        mood: corr.missedAvgMood,
                        days: corr.missedDays,
                        color: Color.appError
                    )
                }
                .frame(height: 180)

                if corr.achievedAvgMood > corr.missedAvgMood {
                    Text("Khi đạt mục tiêu, tâm trạng tốt hơn!")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(Color.appTextSecondary)
                } else {
                    Text("Tiếp tục theo dõi để thấy sự khác biệt!")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(Color.appTextSecondary)
                }
            } else {
                Spacer().frame(height: 20)
                Image(systemName: "chart.bar")
                    .font(.system(size: 48))
                    .foregroundColor(Color.appTextTertiary)
                Text("Cần thêm dữ liệu")
                    .font(AppTokens.Font.headline())
                    .foregroundColor(Color.appTextPrimary)
                Text("Cần tối thiểu 2 tuần dữ liệu")
                    .font(AppTokens.Font.subhead())
                    .foregroundColor(Color.appTextSecondary)
                Spacer().frame(height: 20)
            }
        }
        .padding()
        .background(Color.appSurfaceElevated)
    }

    private func moodColumn(label: String, mood: Float, days: Int, color: Color) -> some View {
        VStack(spacing: AppTokens.Spacing.sm) {
            Text(label)
                .font(AppTokens.Font.caption())
                .foregroundColor(Color.appTextSecondary)

            RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                .fill(color)
                .frame(width: 56, height: max(CGFloat(mood / 5.0) * 140, 16))
                .animation(AppTokens.Animation.spring, value: mood)

            Text(String(format: "%.1f", mood))
                .font(AppTokens.Font.caption(.bold))
                .foregroundColor(Color.appTextPrimary)

            Text("\(days) ngày")
                .font(AppTokens.Font.caption2())
                .foregroundColor(Color.appTextTertiary)
        }
    }
}

#Preview {
    GoalChartView(correlation: GoalCorrelation(
        achievedAvgMood: 4.2,
        missedAvgMood: 2.8,
        achievedDays: 8,
        missedDays: 6
    ))
}
