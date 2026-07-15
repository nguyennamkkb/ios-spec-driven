import SwiftUI

struct BentoTimePicker: View {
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
                HStack(spacing: BentoTheme.Spacing.sm) {
                    if let title {
                        Text(title.uppercased())
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }

                    Spacer()

                    Text(timeString)
                        .font(BentoTheme.Typography.body)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                        .monospacedDigit()

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                        .rotationEffect(.degrees(isExpanded ? 180 : 0))
                }
                .padding(BentoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .background(BentoTheme.Colors.surface)

            if isExpanded {
                pickerContent
                    .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
        .background(BentoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
    }

    private var pickerContent: some View {
        HStack(spacing: BentoTheme.Spacing.sm) {
            VStack(spacing: BentoTheme.Spacing.xs) {
                Text("HOUR")
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                Picker("Hour", selection: hour) {
                    ForEach(1...12, id: \.self) { h in
                        Text("\(h)").tag(h)
                            .font(BentoTheme.Typography.body)
                    }
                }
                .pickerStyle(.wheel)
            }

            Text(":")
                .font(BentoTheme.Typography.title)
                .foregroundColor(BentoTheme.Colors.textPrimary)
                .padding(.top, -12)

            VStack(spacing: BentoTheme.Spacing.xs) {
                Text("MIN")
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                Picker("Minute", selection: minute) {
                    ForEach(0..<60, id: \.self) { m in
                        Text(String(format: "%02d", m)).tag(m)
                            .font(BentoTheme.Typography.body)
                    }
                }
                .pickerStyle(.wheel)
            }

            VStack(spacing: BentoTheme.Spacing.xs) {
                Text("PERIOD")
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                Picker("Period", selection: period) {
                    Text("AM").tag(0)
                        .font(BentoTheme.Typography.body)
                    Text("PM").tag(1)
                        .font(BentoTheme.Typography.body)
                }
                .pickerStyle(.wheel)
            }
            .frame(width: 64)
        }
        .frame(height: 140)
        .padding(BentoTheme.Spacing.md)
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
            VStack(spacing: BentoTheme.Spacing.md) {
                BentoTimePicker("Meeting Time", date: $time)
                BentoTimePicker(date: $time)
            }
            .padding()
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
