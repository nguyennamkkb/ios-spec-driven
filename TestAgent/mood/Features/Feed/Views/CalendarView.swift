import SwiftUI

struct CalendarView: View {
    let entries: [MoodEntry]
    @State private var currentMonth: Date = Date()

    private let calendar = Calendar.current
    private let weekdaySymbols = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]

    private var monthInterval: DateInterval? {
        calendar.dateInterval(of: .month, for: currentMonth)
    }

    private var monthStart: Date { monthInterval?.start ?? currentMonth }

    private var monthEnd: Date {
        monthInterval?.end ?? calendar.date(byAdding: .month, value: 1, to: currentMonth)!
    }

    private var daysInMonth: [Date] {
        var days: [Date] = []
        var date = monthStart
        while date < monthEnd {
            days.append(date)
            date = calendar.date(byAdding: .day, value: 1, to: date)!
        }
        return days
    }

    private var firstWeekdayOffset: Int {
        let comp = calendar.component(.weekday, from: monthStart)
        return (comp + 5) % 7
    }

    private var averageMoodByDay: [Date: Int] {
        var dict: [Date: [Int16]] = [:]
        let start = calendar.startOfDay(for: monthStart)
        let end = calendar.startOfDay(for: monthEnd)
        for entry in entries {
            let day = calendar.startOfDay(for: entry.createdAt)
            guard day >= start && day < end else { continue }
            dict[day, default: []].append(entry.moodLevel)
        }
        var result: [Date: Int] = [:]
        for (day, moods) in dict {
            result[day] = moods.map(Int.init).reduce(0, +) / max(moods.count, 1)
        }
        return result
    }

    private var canGoNext: Bool {
        let currentMonthStart = calendar.date(from: calendar.dateComponents([.year, .month], from: currentMonth)) ?? currentMonth
        let todayMonthStart = calendar.date(from: calendar.dateComponents([.year, .month], from: Date())) ?? Date()
        return currentMonthStart < todayMonthStart
    }

    private var monthYearString: String {
        let f = DateFormatter()
        f.locale = Locale(identifier: "vi_VN")
        f.dateFormat = "MMMM yyyy"
        return f.string(from: currentMonth)
    }

    var body: some View {
        VStack(spacing: AppTokens.Spacing.md) {
            Capsule()
                .fill(Color.appTextTertiary)
                .frame(width: 36, height: 4)
                .padding(.top, AppTokens.Spacing.sm)

            HStack {
                Button(action: {
                    currentMonth = calendar.date(byAdding: .month, value: -1, to: currentMonth) ?? currentMonth
                }) {
                    Image(systemName: "chevron.left")
                        .font(.system(size: 16, weight: .medium))
                        .foregroundColor(Color.appAccent)
                }

                Spacer()

                Text(monthYearString)
                    .font(AppTokens.Font.headline())
                    .foregroundColor(Color.appTextPrimary)

                Spacer()

                Button(action: {
                    if canGoNext {
                        currentMonth = calendar.date(byAdding: .month, value: 1, to: currentMonth) ?? currentMonth
                    }
                }) {
                    Image(systemName: "chevron.right")
                        .font(.system(size: 16, weight: .medium))
                        .foregroundColor(canGoNext ? Color.appAccent : Color.appTextTertiary)
                }
                .disabled(!canGoNext)
            }
            .padding(.horizontal, AppTokens.Spacing.md)

            LazyVGrid(columns: Array(repeating: GridItem(.flexible()), count: 7), spacing: AppTokens.Spacing.sm) {
                ForEach(weekdaySymbols, id: \.self) { symbol in
                    Text(symbol)
                        .font(AppTokens.Font.caption(.medium))
                        .foregroundColor(Color.appTextTertiary)
                }
            }

            LazyVGrid(columns: Array(repeating: GridItem(.flexible()), count: 7), spacing: AppTokens.Spacing.sm) {
                ForEach(0..<firstWeekdayOffset, id: \.self) { _ in
                    Color.clear.frame(height: 40)
                }
                ForEach(daysInMonth, id: \.self) { day in
                    let mood = averageMoodByDay[calendar.startOfDay(for: day)]
                    let isToday = calendar.isDateInToday(day)
                    ZStack {
                        if let mood = mood {
                            Circle()
                                .fill(Color.appMood(mood))
                                .frame(width: 32, height: 32)
                        } else if isToday {
                            Circle()
                                .stroke(Color.appAccent, lineWidth: 1.5)
                                .frame(width: 32, height: 32)
                        }

                        Text("\(calendar.component(.day, from: day))")
                            .font(AppTokens.Font.caption(.medium))
                            .foregroundColor(mood != nil ? .white : Color.appTextPrimary)
                    }
                    .frame(height: 40)
                }
            }
        }
        .padding(AppTokens.Spacing.md)
        .background(Color.appSurfaceElevated)
        .presentationDetents([.medium, .large])
    }
}

#Preview {
    CalendarView(entries: [])
}
