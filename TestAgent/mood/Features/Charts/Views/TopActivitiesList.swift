import SwiftUI

struct TopActivitiesList: View {
    let data: TopActivities?

    var body: some View {
        VStack(alignment: .leading, spacing: AppTokens.Spacing.md) {
            Text("Top hoạt động")
                .font(AppTokens.Font.headline())
                .foregroundColor(Color.appTextPrimary)

            if let data = data {
                if !data.topPositives.isEmpty {
                    Text("Tích cực nhất")
                        .font(AppTokens.Font.caption(.medium))
                        .foregroundColor(Color.appSuccess)
                    ForEach(data.topPositives) { item in
                        ActivityRankRow(item: item)
                    }
                }

                if !data.topPositives.isEmpty && !data.topNegatives.isEmpty {
                    Divider()
                        .padding(.vertical, AppTokens.Spacing.xs)
                }

                if !data.topNegatives.isEmpty {
                    Text("Tiêu cực nhất")
                        .font(AppTokens.Font.caption(.medium))
                        .foregroundColor(Color.appError)
                    ForEach(data.topNegatives) { item in
                        ActivityRankRow(item: item)
                    }
                }
            }
        }
    }
}

struct ActivityRankRow: View {
    let item: ActivityCorrelation

    var body: some View {
        HStack(spacing: AppTokens.Spacing.sm) {
            Text(item.emoji)
                .font(.system(size: 16))
                .frame(width: 28)

            Text(item.activityName)
                .font(AppTokens.Font.subhead())
                .foregroundColor(Color.appTextPrimary)

            Spacer()

            HStack(spacing: 2) {
                ForEach(0..<5) { i in
                    Image(systemName: i < lroundf(item.averageMood) ? "star.fill" : "star")
                        .font(.system(size: 10))
                        .foregroundColor(Color.appWarning)
                }
                Text(String(format: "%.1f", item.averageMood))
                    .font(AppTokens.Font.caption2())
                    .foregroundColor(Color.appTextTertiary)
                    .padding(.leading, 2)
            }
        }
        .padding(.vertical, 2)
    }
}

#Preview {
    TopActivitiesList(data: TopActivities(
        topPositives: [
            ActivityCorrelation(id: "gym", activityName: "Tập gym", emoji: "🏋️", averageMood: 4.8, entryCount: 5, color: .green),
        ],
        topNegatives: [
            ActivityCorrelation(id: "study", activityName: "Học bài", emoji: "📚", averageMood: 2.1, entryCount: 4, color: .red),
        ]
    ))
    .padding()
}
