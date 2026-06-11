import SwiftUI

struct NeoTimePicker: View {
    let title: String?
    @Binding var date: Date
    @State private var isExpanded = false

    init(
        _ title: String? = nil,
        date: Binding<Date>
    ) {
        self.title = title
        self._date = date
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

                    Text(timeString)
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                        .monospacedDigit()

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
                pickerContent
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

    private var pickerContent: some View {
        HStack(spacing: NeoTheme.Spacing.sm) {
            VStack(spacing: NeoTheme.Spacing.xs) {
                Text("HOUR")
                    .font(.system(size: 8, weight: .black))
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                Picker("Hour", selection: hour) {
                    ForEach(1...12, id: \.self) { h in
                        Text("\(h)").tag(h)
                            .font(NeoTheme.Typography.body)
                    }
                }
                .pickerStyle(.wheel)
            }

            Text(":")
                .font(NeoTheme.Typography.title)
                .foregroundColor(NeoTheme.Colors.textPrimary)
                .padding(.top, -12)

            VStack(spacing: NeoTheme.Spacing.xs) {
                Text("MIN")
                    .font(.system(size: 8, weight: .black))
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                Picker("Minute", selection: minute) {
                    ForEach(0..<60, id: \.self) { m in
                        Text(String(format: "%02d", m)).tag(m)
                            .font(NeoTheme.Typography.body)
                    }
                }
                .pickerStyle(.wheel)
            }

            VStack(spacing: NeoTheme.Spacing.xs) {
                Text("PERIOD")
                    .font(.system(size: 8, weight: .black))
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                Picker("Period", selection: period) {
                    Text("AM").tag(0)
                        .font(NeoTheme.Typography.body)
                    Text("PM").tag(1)
                        .font(NeoTheme.Typography.body)
                }
                .pickerStyle(.wheel)
            }
            .frame(width: 64)
        }
        .frame(height: 140)
        .padding(NeoTheme.Spacing.md)
    }

    private var hour: Binding<Int> {
        Binding(
            get: {
                let h = Calendar.current.component(.hour, from: date)
                return h == 0 ? 12 : (h > 12 ? h - 12 : h)
            },
            set: { newHour in
                let p = period.wrappedValue
                let actualHour: Int
                if p == 0 {
                    actualHour = newHour == 12 ? 0 : newHour
                } else {
                    actualHour = newHour == 12 ? 12 : newHour + 12
                }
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

    private var timeString: String {
        let formatter = DateFormatter()
        formatter.dateFormat = "h:mm a"
        return formatter.string(from: date)
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var time = Date()

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoTimePicker("Meeting Time", date: $time)
                NeoTimePicker(date: $time)
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
