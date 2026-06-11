import SwiftUI

enum AuroraDateMode {
    case date
    case time
    case dateTime
}

struct AuroraDatePicker: View {
    let title: String?
    @Binding var date: Date
    let mode: AuroraDateMode
    @State private var isExpanded = false

    init(
        _ title: String? = nil,
        date: Binding<Date>,
        mode: AuroraDateMode = .date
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
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    if let title {
                        Text(title.uppercased())
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                    }

                    Spacer()

                    Text(displayString)
                        .font(AuroraTheme.Typography.body)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                        .rotationEffect(.degrees(isExpanded ? 180 : 0))
                }
                .padding(AuroraTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .auroraGlass()

            if isExpanded {
                expandedContent
                    .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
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

    @ViewBuilder
    private var expandedContent: some View {
        switch mode {
        case .date:
            AuroraCalendar(selectedDate: $date)
                .padding(AuroraTheme.Spacing.sm)
        case .time:
            timePickerContent
                .padding(AuroraTheme.Spacing.md)
        case .dateTime:
            dateTimePickerContent
                .padding(AuroraTheme.Spacing.sm)
        }
    }

    private var timePickerContent: some View {
        HStack(spacing: AuroraTheme.Spacing.md) {
            Picker("Hour", selection: hour) {
                ForEach(hourRange, id: \.self) { h in
                    Text(String(format: "%02d", h)).tag(h)
                }
            }
            .pickerStyle(.wheel)
            .frame(width: 80)
            .clipped()

            Text(":")
                .font(AuroraTheme.Typography.heading)
                .foregroundColor(AuroraTheme.Colors.textPrimary)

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
        VStack(spacing: AuroraTheme.Spacing.md) {
            AuroraCalendar(selectedDate: $date)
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
            VStack(spacing: AuroraTheme.Spacing.md) {
                AuroraDatePicker("Date", date: $date, mode: .date)
                AuroraDatePicker("Time", date: $time, mode: .time)
                AuroraDatePicker("Date & Time", date: $dateTime, mode: .dateTime)
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
