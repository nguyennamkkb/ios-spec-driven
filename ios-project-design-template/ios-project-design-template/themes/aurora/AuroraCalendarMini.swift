import SwiftUI

struct AuroraCalendarMini: View {
    @Binding var selectedDate: Date
    @State private var currentMonth: Date

    init(selectedDate: Binding<Date>) {
        self._selectedDate = selectedDate
        let calendar = Calendar.current
        let components = calendar.dateComponents([.year, .month], from: selectedDate.wrappedValue)
        self._currentMonth = State(initialValue: calendar.date(from: components) ?? selectedDate.wrappedValue)
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.sm) {
            HStack {
                Button(action: { moveMonth(-1) }) {
                    Image(systemName: "chevron.left")
                        .font(.system(size: 12, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                        .frame(width: 28, height: 28)
                    .auroraGlass()
                }

                Spacer()

                Text(monthYearString)
                    .font(.system(size: 13, weight: .bold))
                    .foregroundColor(AuroraTheme.Colors.textPrimary)

                Spacer()

                Button(action: { moveMonth(1) }) {
                    Image(systemName: "chevron.right")
                        .font(.system(size: 12, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                        .frame(width: 28, height: 28)
                    .auroraGlass()
                }
            }

            LazyVGrid(columns: Array(repeating: GridItem(.flexible()), count: 7), spacing: 4) {
                ForEach(weekdays, id: \.self) { day in
                    Text(day)
                        .font(.system(size: 8, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textTertiary)
                        .frame(maxWidth: .infinity)
                }

                ForEach(daysInGrid) { day in
                    Button(action: { selectedDate = day.date }) {
                        Text("\(day.dayNumber)")
                            .font(.system(size: 12, weight: day.isSelected ? .bold : .medium))
                            .foregroundColor(day.isSelected ? AuroraTheme.Colors.surface : (day.isCurrentMonth ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.textTertiary))
                            .frame(width: 28, height: 28)
                            .background(day.isSelected ? AuroraTheme.Colors.accent : (day.isToday ? AuroraTheme.Colors.accentSoft : Color.clear))
                            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
        }
        .padding(AuroraTheme.Spacing.sm)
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

    private func moveMonth(_ offset: Int) {
        withAnimation(.easeInOut(duration: 0.2)) {
            currentMonth = Calendar.current.date(byAdding: .month, value: offset, to: currentMonth) ?? currentMonth
        }
    }

    private var monthYearString: String {
        let f = DateFormatter()
        f.dateFormat = "MMM yyyy"
        return f.string(from: currentMonth)
    }

    private let weekdays = ["S", "M", "T", "W", "T", "F", "S"]

    private var daysInGrid: [AuroraCalendarDay] {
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
        let remaining = totalCellsPadded - leadingDays - numDays

        var days: [AuroraCalendarDay] = []

        let prevMonth = calendar.date(byAdding: .month, value: -1, to: currentMonth)!
        let prevRange = calendar.range(of: .day, in: .month, for: prevMonth)!
        let prevNumDays = prevRange.count

        for i in 0..<leadingDays {
            let dayNumber = prevNumDays - leadingDays + i + 1
            let date = calendar.date(byAdding: .day, value: -(leadingDays - i), to: firstOfMonth)!
            days.append(AuroraCalendarDay(id: "p\(i)", date: date, dayNumber: dayNumber, isCurrentMonth: false, isToday: calendar.isDate(date, inSameDayAs: today), isSelected: calendar.isDate(date, inSameDayAs: selected)))
        }

        for day in 1...numDays {
            let date = calendar.date(byAdding: .day, value: day - 1, to: firstOfMonth)!
            days.append(AuroraCalendarDay(id: "c\(day)", date: date, dayNumber: day, isCurrentMonth: true, isToday: calendar.isDate(date, inSameDayAs: today), isSelected: calendar.isDate(date, inSameDayAs: selected)))
        }

        for i in 1...remaining {
            let date = calendar.date(byAdding: .day, value: numDays - 1 + i, to: firstOfMonth)!
            days.append(AuroraCalendarDay(id: "n\(i)", date: date, dayNumber: i, isCurrentMonth: false, isToday: calendar.isDate(date, inSameDayAs: today), isSelected: calendar.isDate(date, inSameDayAs: selected)))
        }

        return days
    }
}

#Preview {
    struct Preview: View {
        @State private var date = Date()
        var body: some View {
            AuroraCalendarMini(selectedDate: $date)
                .padding()
                .background(AuroraTheme.Colors.background)
        }
    }
    return Preview()
}
