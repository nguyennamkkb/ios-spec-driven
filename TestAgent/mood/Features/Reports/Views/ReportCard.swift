import SwiftUI

struct ReportCard: View {
    let data: ReportCardData
    let onTap: () -> Void

    var body: some View {
        Button(action: onTap) {
            HStack(spacing: AppTokens.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                        .fill(Color.appAccentSoft)
                        .frame(width: 48, height: 48)

                    Text(data.averageMoodEmoji)
                        .font(.system(size: 24))
                }

                VStack(alignment: .leading, spacing: 2) {
                    Text("Báo cáo tuần này")
                        .font(AppTokens.Font.subhead(.semibold))
                        .foregroundColor(Color.appTextPrimary)

                    Text("\(data.daysCheckedIn)/\(data.totalDays) ngày · \(data.weekLabel)")
                        .font(AppTokens.Font.caption())
                        .foregroundColor(Color.appTextSecondary)
                }

                Spacer()

                Image(systemName: "chevron.right")
                    .font(.system(size: 14, weight: .medium))
                    .foregroundColor(Color.appTextTertiary)
            }
            .padding(AppTokens.Spacing.md)
            .background(Color.appSurfaceElevated)
            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
        }
        .buttonStyle(.plain)
    }
}

#Preview {
    ReportCard(
        data: ReportCardData(averageMoodEmoji: "😊", mostFrequentMoodEmoji: "😊", daysCheckedIn: 5, totalDays: 7, weekLabel: "5/6 - 11/6"),
        onTap: {}
    )
    .padding()
}
