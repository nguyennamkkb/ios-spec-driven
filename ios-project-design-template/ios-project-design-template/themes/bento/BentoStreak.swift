import SwiftUI

struct BentoStreak: View {
    let count: Int
    let best: Int
    let unit: String

    init(count: Int, best: Int = 0, unit: String = "day") {
        self.count = count
        self.best = best
        self.unit = unit
    }

    var body: some View {
        BentoCard {
            HStack(spacing: BentoTheme.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                        .fill(BentoTheme.Colors.colorWarning)
                        .frame(width: 56, height: 56)
                        .overlay(
                            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                        )
                    Image(systemName: "flame.fill")
                        .font(.system(size: 28, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.surface)
                }

                VStack(alignment: .leading, spacing: 2) {
                    HStack(alignment: .firstTextBaseline, spacing: BentoTheme.Spacing.xs) {
                        Text("\(count)")
                            .font(.system(size: 32, weight: .black))
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                        Text(unit.uppercased())
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                            .padding(.bottom, 6)
                    }
                    Text("CURRENT STREAK")
                        .font(.system(size: 10, weight: .black))
                        .foregroundColor(BentoTheme.Colors.colorWarning)
                }

                Spacer()

                if best > 0 {
                    VStack(alignment: .trailing, spacing: 2) {
                        Text("\(best)")
                            .font(.system(size: 20, weight: .black))
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                        Text("BEST")
                            .font(.system(size: 9, weight: .black))
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                }
            }
        }
    }
}

struct BentoStreakCalendar: View {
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
                            .fill(isStreak ? BentoTheme.Colors.colorWarning : (isToday ? BentoTheme.Colors.border.opacity(0.3) : BentoTheme.Colors.border.opacity(0.1)))
                            .frame(height: 32)
                            .overlay(
                                Text("\(calendar.component(.day, from: date))")
                                    .font(.system(size: 11, weight: isStreak ? .black : .medium))
                                    .foregroundColor(isStreak ? BentoTheme.Colors.surface : BentoTheme.Colors.textSecondary)
                            )
                            .overlay(
                                RoundedRectangle(cornerRadius: 4)
                                    .stroke(isToday ? BentoTheme.Colors.border : .clear, lineWidth: 1)
                            )

                        Text(weekdayInitial(for: date))
                            .font(.system(size: 8, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                }
            }
        }
        .padding(BentoTheme.Spacing.md)
        .background(BentoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
    }

    private var calendar: Calendar { Calendar.current }

    private func weekdayInitial(for date: Date) -> String {
        let symbols = calendar.shortStandaloneWeekdaySymbols
        let weekday = calendar.component(.weekday, from: date) - 1
        return symbols[safe: weekday].map { String($0.prefix(2)).uppercased() } ?? ""
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoStreak(count: 7, best: 14)

        let today = Calendar.current.startOfDay(for: Date())
        let streakSet: Set<Date> = [
            today,
            Calendar.current.date(byAdding: .day, value: -1, to: today)!,
            Calendar.current.date(byAdding: .day, value: -2, to: today)!,
            Calendar.current.date(byAdding: .day, value: -3, to: today)!,
            Calendar.current.date(byAdding: .day, value: -5, to: today)!,
        ]
        BentoStreakCalendar(streakDays: streakSet)
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
