import SwiftUI

struct BentoCalendar: View {
    @Binding var selectedDate: Date
    @State private var currentMonth: Date

    init(selectedDate: Binding<Date>) {
        self._selectedDate = selectedDate
        let calendar = Calendar.current
        let components = calendar.dateComponents([.year, .month], from: selectedDate.wrappedValue)
        self._currentMonth = State(initialValue: calendar.date(from: components) ?? selectedDate.wrappedValue)
    }

    var body: some View {
        VStack(spacing: 0) {
            monthHeader
                .padding(.bottom, BentoTheme.Spacing.md)
            weekdayHeader
            dayGrid
        }
    }

    private var monthHeader: some View {
        HStack {
            Button(action: { moveMonth(by: -1) }) {
                Image(systemName: "chevron.left")
                    .font(.system(size: 16, weight: .bold))
                    .foregroundColor(BentoTheme.Colors.textPrimary)
                    .frame(width: 40, height: 40)
                    .overlay(
                        RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                            .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                    )
            }

            Spacer()

            Text(monthYearString.uppercased())
                .font(BentoTheme.Typography.heading)
                .foregroundColor(BentoTheme.Colors.textPrimary)

            Spacer()

            Button(action: { moveMonth(by: 1) }) {
                Image(systemName: "chevron.right")
                    .font(.system(size: 16, weight: .bold))
                    .foregroundColor(BentoTheme.Colors.textPrimary)
                    .frame(width: 40, height: 40)
                    .overlay(
                        RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                            .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                    )
            }
        }
        .padding(.horizontal, BentoTheme.Spacing.sm)
    }

    private var weekdayHeader: some View {
        HStack(spacing: 0) {
            ForEach(weekdays, id: \.self) { day in
                Text(day)
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, BentoTheme.Spacing.sm)
            }
        }
        .overlay(
            Rectangle()
                .fill(BentoTheme.Colors.border)
                .frame(height: BentoTheme.Border.width),
            alignment: .bottom
        )
        .overlay(
            Rectangle()
                .fill(BentoTheme.Colors.border)
                .frame(height: BentoTheme.Border.width),
            alignment: .top
        )
    }

    private var dayGrid: some View {
        LazyVGrid(columns: Array(repeating: GridItem(.flexible(), spacing: 0), count: 7), spacing: 0) {
            ForEach(daysInGrid) { day in
                dayCell(day)
            }
        }
    }

    private func dayCell(_ day: BentoCalendarDay) -> some View {
        Button(action: {
            selectedDate = day.date
            withAnimation(.interactiveSpring()) {
                if !day.isCurrentMonth {
                    currentMonth = Self.startOfMonth(for: day.date)
                }
            }
        }) {
            ZStack {
                RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                    .fill(day.isSelected ? BentoTheme.Colors.accent : Color.clear)
                    .frame(width: 36, height: 36)

                if day.isToday && !day.isSelected {
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                        .stroke(BentoTheme.Colors.accentSoft, lineWidth: 2)
                        .frame(width: 36, height: 36)
                }

                Text("\(day.dayNumber)")
                    .font(.system(size: 14, weight: day.isSelected ? .black : .medium))
                    .foregroundColor(day.isSelected ? BentoTheme.Colors.surface : (day.isCurrentMonth ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.textSecondary))
            }
            .frame(height: 40)
            .frame(maxWidth: .infinity)
        }
        .buttonStyle(PlainButtonStyle())
    }

    private func moveMonth(by value: Int) {
        withAnimation(.interactiveSpring()) {
            currentMonth = Calendar.current.date(byAdding: .month, value: value, to: currentMonth) ?? currentMonth
        }
    }

    private static func startOfMonth(for date: Date) -> Date {
        let calendar = Calendar.current
        let components = calendar.dateComponents([.year, .month], from: date)
        return calendar.date(from: components) ?? date
    }

    private var monthYearString: String {
        let formatter = DateFormatter()
        formatter.dateFormat = "MMMM yyyy"
        return formatter.string(from: currentMonth)
    }

    private let weekdays = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]

    private var daysInGrid: [BentoCalendarDay] {
        let calendar = Calendar.current
        let today = calendar.startOfDay(for: Date())
        let selected = calendar.startOfDay(for: selectedDate)

        let firstOfMonth = currentMonth
        let range = calendar.range(of: .day, in: .month, for: currentMonth)!
        let numDays = range.count
        let firstWeekday = calendar.component(.weekday, from: firstOfMonth)
        let leadingDays = firstWeekday - 1

        let totalCells = leadingDays + numDays
        let rows = Int(ceil(Double(totalCells) / 7.0))
        let totalCellsPadded = rows * 7

        var days: [BentoCalendarDay] = []

        let prevMonth = calendar.date(byAdding: .month, value: -1, to: currentMonth)!
        let prevRange = calendar.range(of: .day, in: .month, for: prevMonth)!
        let prevNumDays = prevRange.count

        for i in 0..<leadingDays {
            let dayNumber = prevNumDays - leadingDays + i + 1
            let offset = -(leadingDays - i)
            let date = calendar.date(byAdding: .day, value: offset, to: firstOfMonth)!
            days.append(BentoCalendarDay(
                id: "prev-\(i)",
                date: date,
                dayNumber: dayNumber,
                isCurrentMonth: false,
                isToday: calendar.isDate(date, inSameDayAs: today),
                isSelected: calendar.isDate(date, inSameDayAs: selected)
            ))
        }

        for day in 1...numDays {
            let offset = day - 1
            let date = calendar.date(byAdding: .day, value: offset, to: firstOfMonth)!
            days.append(BentoCalendarDay(
                id: "current-\(day)",
                date: date,
                dayNumber: day,
                isCurrentMonth: true,
                isToday: calendar.isDate(date, inSameDayAs: today),
                isSelected: calendar.isDate(date, inSameDayAs: selected)
            ))
        }

        let remaining = totalCellsPadded - leadingDays - numDays
        for i in 1...remaining {
            let offset = numDays - 1 + i
            let date = calendar.date(byAdding: .day, value: offset, to: firstOfMonth)!
            days.append(BentoCalendarDay(
                id: "next-\(i)",
                date: date,
                dayNumber: i,
                isCurrentMonth: false,
                isToday: calendar.isDate(date, inSameDayAs: today),
                isSelected: calendar.isDate(date, inSameDayAs: selected)
            ))
        }

        return days
    }
}

struct BentoCalendarDay: Identifiable {
    let id: String
    let date: Date
    let dayNumber: Int
    let isCurrentMonth: Bool
    let isToday: Bool
    let isSelected: Bool
}

#Preview {
    struct PreviewContainer: View {
        @State private var date = Date()

        var body: some View {
            VStack(spacing: BentoTheme.Spacing.md) {
                BentoCalendar(selectedDate: $date)
                    .padding()
                    .background(BentoTheme.Colors.surface)
                    .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
                    .overlay(
                        RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                            .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                    )
            }
            .padding()
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
