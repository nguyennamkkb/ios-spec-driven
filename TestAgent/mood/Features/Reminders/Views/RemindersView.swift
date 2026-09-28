import SwiftUI

struct RemindersView: View {
    @AppStorage("reminderEnabled") private var isEnabled: Bool = false
    @AppStorage("reminderHour") private var hour: Int = 21
    @AppStorage("reminderMinute") private var minute: Int = 0

    @State private var showTimePicker: Bool = false
    @State private var permissionDenied: Bool = false

    private let notificationService = NotificationService()

    var body: some View {
        ScrollView {
            VStack(spacing: AppTokens.Spacing.md) {
                // Toggle
                HStack {
                    Image(systemName: "bell")
                        .font(.system(size: 16))
                        .foregroundColor(Color.appAccent)
                        .frame(width: 24)

                    Text("Nhắc nhở hàng ngày")
                        .font(AppTokens.Font.body())
                        .foregroundColor(Color.appTextPrimary)

                    Spacer()

                    Toggle("", isOn: $isEnabled)
                        .tint(Color.appAccent)
                        .labelsHidden()
                        .onChange(of: isEnabled) { newValue in
                            if newValue {
                                Task {
                                    let (granted, _) = await notificationService.requestPermission()
                                    if granted {
                                        notificationService.scheduleDaily(hour: hour, minute: minute)
                                        permissionDenied = false
                                    } else {
                                        isEnabled = false
                                        permissionDenied = true
                                    }
                                }
                            } else {
                                notificationService.cancelAll()
                            }
                        }
                }
                .padding(AppTokens.Spacing.md)
                .background(Color.appSurfaceElevated)
                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))

                // Time
                HStack {
                    Image(systemName: "clock")
                        .font(.system(size: 16))
                        .foregroundColor(Color.appAccent)
                        .frame(width: 24)

                    Text("Giờ nhắc nhở")
                        .font(AppTokens.Font.body())
                        .foregroundColor(Color.appTextPrimary)

                    Spacer()

                    Button(action: { showTimePicker = true }) {
                        Text(String(format: "%02d:%02d", hour, minute))
                            .font(AppTokens.Font.body(.medium))
                            .foregroundColor(Color.appAccent)
                    }
                }
                .padding(AppTokens.Spacing.md)
                .background(Color.appSurfaceElevated)
                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))

                if isEnabled {
                    Text("Bạn sẽ nhận được thông báo mỗi ngày vào \(String(format: "%02d:%02d", hour, minute))")
                        .font(AppTokens.Font.caption())
                        .foregroundColor(Color.appTextSecondary)
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .padding(AppTokens.Spacing.md)
                        .background(Color.appSurfaceElevated)
                        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                }

                if permissionDenied {
                    HStack(spacing: AppTokens.Spacing.sm) {
                        Image(systemName: "exclamationmark.triangle.fill")
                            .foregroundColor(Color.appError)
                        Text("Vào Cài đặt > MoodTracker > Thông báo để bật")
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appError)
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(AppTokens.Spacing.md)
                    .background(Color.appError.opacity(0.1))
                    .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                }
            }
            .padding()
        }
        .background(Color.appBackground)
        .navigationTitle("Nhắc nhở")
        .sheet(isPresented: $showTimePicker) {
            timePickerSheet
        }
    }

    private var timePickerSheet: some View {
        NavigationStack {
            DatePicker(
                "",
                selection: Binding(
                    get: {
                        Calendar.current.date(from: DateComponents(hour: hour, minute: minute)) ?? Date()
                    },
                    set: { newValue in
                        let comps = Calendar.current.dateComponents([.hour, .minute], from: newValue)
                        hour = comps.hour ?? 21
                        minute = comps.minute ?? 0
                        if isEnabled {
                            notificationService.scheduleDaily(hour: hour, minute: minute)
                        }
                        showTimePicker = false
                    }
                ),
                displayedComponents: .hourAndMinute
            )
            .datePickerStyle(.wheel)
            .labelsHidden()
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    SkeuButton("Xong", style: .ghost) {
                        showTimePicker = false
                    }
                    .frame(width: 70)
                }
            }
        }
        .presentationDetents([.height(250)])
    }
}

#Preview {
    NavigationStack { RemindersView() }
}
