import SwiftUI

struct NeoStreak: View {
    let count: Int
    let best: Int
    let unit: String

    init(count: Int, best: Int = 0, unit: String = "day") {
        self.count = count
        self.best = best
        self.unit = unit
    }

    var body: some View {
        NeoCard {
            HStack(spacing: NeoTheme.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .fill(NeoTheme.Colors.colorWarning)
                        .frame(width: 56, height: 56)
                        .overlay(
                            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                        )
                    Image(systemName: "flame.fill")
                        .font(.system(size: 28, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.surface)
                }

                VStack(alignment: .leading, spacing: 2) {
                    HStack(alignment: .firstTextBaseline, spacing: NeoTheme.Spacing.xs) {
                        Text("\(count)")
                            .font(.system(size: 32, weight: .black))
                            .foregroundColor(NeoTheme.Colors.textPrimary)
                        Text(unit.uppercased())
                            .font(NeoTheme.Typography.caption)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                            .padding(.bottom, 6)
                    }
                    Text("CURRENT STREAK")
                        .font(.system(size: 10, weight: .black))
                        .foregroundColor(NeoTheme.Colors.colorWarning)
                }

                Spacer()

                if best > 0 {
                    VStack(alignment: .trailing, spacing: 2) {
                        Text("\(best)")
                            .font(.system(size: 20, weight: .black))
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                        Text("BEST")
                            .font(.system(size: 9, weight: .black))
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                }
            }
        }
    }
}

struct NeoStreakCalendar: View {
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
                            .fill(isStreak ? NeoTheme.Colors.colorWarning : (isToday ? NeoTheme.Colors.border.opacity(0.3) : NeoTheme.Colors.border.opacity(0.1)))
                            .frame(height: 32)
                            .overlay(
                                Text("\(calendar.component(.day, from: date))")
                                    .font(.system(size: 11, weight: isStreak ? .black : .medium))
                                    .foregroundColor(isStreak ? NeoTheme.Colors.surface : NeoTheme.Colors.textSecondary)
                            )
                            .overlay(
                                RoundedRectangle(cornerRadius: 4)
                                    .stroke(isToday ? NeoTheme.Colors.border : .clear, lineWidth: 1)
                            )

                        Text(weekdayInitial(for: date))
                            .font(.system(size: 8, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                }
            }
        }
        .padding(NeoTheme.Spacing.md)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }

    private var calendar: Calendar { Calendar.current }

    private func weekdayInitial(for date: Date) -> String {
        let symbols = calendar.shortStandaloneWeekdaySymbols
        let weekday = calendar.component(.weekday, from: date) - 1
        return symbols[safe: weekday].map { String($0.prefix(2)).uppercased() } ?? ""
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoStreak(count: 7, best: 14)

        let today = Calendar.current.startOfDay(for: Date())
        let streakSet: Set<Date> = [
            today,
            Calendar.current.date(byAdding: .day, value: -1, to: today)!,
            Calendar.current.date(byAdding: .day, value: -2, to: today)!,
            Calendar.current.date(byAdding: .day, value: -3, to: today)!,
            Calendar.current.date(byAdding: .day, value: -5, to: today)!,
        ]
        NeoStreakCalendar(streakDays: streakSet)
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
