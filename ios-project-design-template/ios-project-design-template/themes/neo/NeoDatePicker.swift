import SwiftUI

enum NeoDateMode {
    case date
    case time
    case dateTime
}

struct NeoDatePicker: View {
    let title: String?
    @Binding var date: Date
    let mode: NeoDateMode
    @State private var isExpanded = false

    init(
        _ title: String? = nil,
        date: Binding<Date>,
        mode: NeoDateMode = .date
    ) {
        self.title = title
        self._date = date
        self.mode = mode
    }

    var body: some View {
        VStack(spacing: 0) {
            Button(action: {
                withAnimation(.interactiveSpring()) { isExpanded.toggle() }
            }) {
                HStack(spacing: NeoTheme.Spacing.sm) {
                    if let title {
                        Text(title.uppercased())
                            .font(NeoTheme.Typography.caption)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }

                    Spacer()

                    Text(displayString)
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textPrimary)

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                        .rotationEffect(.degrees(isExpanded ? 180 : 0))
                }
                .padding(NeoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .background(NeoTheme.Colors.surface)

            if isExpanded {
                expandedContent
                    .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }

    @ViewBuilder
    private var expandedContent: some View {
        switch mode {
        case .date:
            NeoCalendar(selectedDate: $date)
                .padding(NeoTheme.Spacing.sm)
        case .time:
            timePickerContent
                .padding(NeoTheme.Spacing.md)
        case .dateTime:
            dateTimePickerContent
                .padding(NeoTheme.Spacing.sm)
        }
    }

    private var timePickerContent: some View {
        HStack(spacing: NeoTheme.Spacing.md) {
            Picker("Hour", selection: hour) {
                ForEach(hourRange, id: \.self) { h in
                    Text(String(format: "%02d", h)).tag(h)
                }
            }
            .pickerStyle(.wheel)
            .frame(width: 80)
            .clipped()

            Text(":")
                .font(NeoTheme.Typography.heading)
                .foregroundColor(NeoTheme.Colors.textPrimary)

            Picker("Minute", selection: minute) {
                ForEach(minuteRange, id: \.self) { m in
                    Text(String(format: "%02d", m)).tag(m)
                }
            }
            .pickerStyle(.wheel)
            .frame(width: 80)
            .clipped()

            Picker("Period", selection: period) {
                Text("AM").tag(0)
                Text("PM").tag(1)
            }
            .pickerStyle(.wheel)
            .frame(width: 64)
            .clipped()
        }
        .frame(height: 140)
    }

    private var dateTimePickerContent: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            NeoCalendar(selectedDate: $date)
            timePickerContent
        }
    }

    private var hour: Binding<Int> {
        Binding(
            get: {
                let h = Calendar.current.component(.hour, from: date)
                return h == 0 ? 12 : (h > 12 ? h - 12 : h)
            },
            set: { newHour in
                let p = period.wrappedValue
                let actualHour = p == 0 ? (newHour == 12 ? 0 : newHour) : (newHour == 12 ? 12 : newHour + 12)
                var components = Calendar.current.dateComponents([.year, .month, .day, .hour, .minute], from: date)
                components.hour = actualHour
                if let newDate = Calendar.current.date(from: components) {
                    date = newDate
                }
            }
        )
    }

    private var minute: Binding<Int> {
        Binding(
            get: { Calendar.current.component(.minute, from: date) },
            set: { newMinute in
                var components = Calendar.current.dateComponents([.year, .month, .day, .hour, .minute], from: date)
                components.minute = newMinute
                if let newDate = Calendar.current.date(from: components) {
                    date = newDate
                }
            }
        )
    }

    private var period: Binding<Int> {
        Binding(
            get: { Calendar.current.component(.hour, from: date) >= 12 ? 1 : 0 },
            set: { newPeriod in
                let currentHour = Calendar.current.component(.hour, from: date)
                let isCurrentlyPM = currentHour >= 12
                let newIsPM = newPeriod == 1
                guard isCurrentlyPM != newIsPM else { return }
                var components = Calendar.current.dateComponents([.year, .month, .day, .hour, .minute], from: date)
                components.hour = currentHour + (newIsPM ? 12 : -12)
                if let newDate = Calendar.current.date(from: components) {
                    date = newDate
                }
            }
        )
    }

    private var hourRange: [Int] {
        Array(1...12)
    }

    private var minuteRange: [Int] {
        Array(0...59)
    }

    private var displayString: String {
        let formatter = DateFormatter()
        switch mode {
        case .date:
            formatter.dateFormat = "MMM d, yyyy"
        case .time:
            formatter.dateFormat = "h:mm a"
        case .dateTime:
            formatter.dateFormat = "MMM d, yyyy  h:mm a"
        }
        return formatter.string(from: date)
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var date = Date()
        @State private var time = Date()
        @State private var dateTime = Date()

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoDatePicker("Date", date: $date, mode: .date)
                NeoDatePicker("Time", date: $time, mode: .time)
                NeoDatePicker("Date & Time", date: $dateTime, mode: .dateTime)
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
