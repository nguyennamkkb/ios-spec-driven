import SwiftUI

struct AuroraStreak: View {
    let count: Int
    let best: Int
    let unit: String

    init(count: Int, best: Int = 0, unit: String = "day") {
        self.count = count
        self.best = best
        self.unit = unit
    }

    var body: some View {
        AuroraCard {
            HStack(spacing: AuroraTheme.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .fill(
                            LinearGradient(colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd], startPoint: .topLeading, endPoint: .bottomTrailing)
                        )
                        .frame(width: 56, height: 56)
                        .overlay(
                            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                        )
                    Image(systemName: "flame.fill")
                        .font(.system(size: 28, weight: .bold))
                        .foregroundColor(.white)
                }

                VStack(alignment: .leading, spacing: 2) {
                    HStack(alignment: .firstTextBaseline, spacing: AuroraTheme.Spacing.xs) {
                        Text("\(count)")
                            .font(AuroraDesignTokens.Typography.largeNumber)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text(unit.uppercased())
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                            .padding(.bottom, 6)
                    }
                    Text("CURRENT STREAK")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.colorWarning)
                }

                Spacer()

                if best > 0 {
                    VStack(alignment: .trailing, spacing: 2) {
                        Text("\(best)")
                            .font(AuroraTheme.Typography.title)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                            Text("BEST")
                                .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                    }
                }
            }
        }
    }
}

struct AuroraStreakCalendar: View {
    let streakDays: Set<Date>
    let totalDays: Int
    let columns: Int

    init(streakDays: Set<Date>, totalDays: Int = 7, columns: Int = 7) {
        self.streakDays = streakDays
        self.totalDays = totalDays
        self.columns = columns
    }

    private var dates: [Date] {
        let calendar = Calendar.current
        let today = calendar.startOfDay(for: Date())
        return (0..<totalDays).compactMap { calendar.date(byAdding: .day, value: -$0, to: today) }.reversed()
    }

    var body: some View {
        VStack(spacing: 6) {
            LazyVGrid(columns: Array(repeating: GridItem(.flexible()), count: columns), spacing: 6) {
                ForEach(dates, id: \.timeIntervalSince1970) { date in
                    let isStreak = streakDays.contains(calendar.startOfDay(for: date))
                    let isToday = calendar.isDateInToday(date)

                    VStack(spacing: 2) {
                        RoundedRectangle(cornerRadius: 4)
                            .fill(isStreak ? AuroraTheme.Colors.colorWarning : (isToday ? AuroraTheme.Colors.border.opacity(0.3) : AuroraTheme.Colors.border.opacity(0.1)))
                            .frame(height: 32)
                            .overlay(
                                Text("\(calendar.component(.day, from: date))")
                                    .font(.system(size: 11, weight: isStreak ? .black : .medium))
                                    .foregroundColor(isStreak ? AuroraTheme.Colors.surface : AuroraTheme.Colors.textSecondary)
                            )
                            .overlay(
                                RoundedRectangle(cornerRadius: 4)
                                    .stroke(isToday ? AuroraTheme.Colors.glassBorder : .clear, lineWidth: 1)
                            )

                        Text(weekdayInitial(for: date))
                            .font(.system(size: 8, weight: .bold))
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                    }
                }
            }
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

    private var calendar: Calendar { Calendar.current }

    private func weekdayInitial(for date: Date) -> String {
        let symbols = calendar.shortStandaloneWeekdaySymbols
        let weekday = calendar.component(.weekday, from: date) - 1
        return symbols[safe: weekday].map { String($0.prefix(2)).uppercased() } ?? ""
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraStreak(count: 7, best: 14)

        let today = Calendar.current.startOfDay(for: Date())
        let streakSet: Set<Date> = [
            today,
            Calendar.current.date(byAdding: .day, value: -1, to: today)!,
            Calendar.current.date(byAdding: .day, value: -2, to: today)!,
            Calendar.current.date(byAdding: .day, value: -3, to: today)!,
            Calendar.current.date(byAdding: .day, value: -5, to: today)!,
        ]
        AuroraStreakCalendar(streakDays: streakSet)
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
