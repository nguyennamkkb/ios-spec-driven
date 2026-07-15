import SwiftUI
import UserNotifications

struct OnboardingView: View {
    let onComplete: () -> Void

    @State private var currentPage: Int = 0
    @AppStorage("hasSeenOnboarding") private var hasSeenOnboarding: Bool = false

    private var isLastPage: Bool { currentPage == 2 }

    var body: some View {
        ZStack(alignment: .bottom) {
            TabView(selection: $currentPage) {
                Page1_Intro().tag(0)
                Page2_Notification().tag(1)
                Page3_FirstCheckin(onComplete: {
                    hasSeenOnboarding = true
                    onComplete()
                }).tag(2)
            }
            .tabViewStyle(.page(indexDisplayMode: .always))
            .ignoresSafeArea()

            if !isLastPage {
                SkeuButton("Bỏ qua", style: .ghost) {
                    hasSeenOnboarding = true
                    onComplete()
                }
                .padding(.horizontal, AppTokens.Spacing.xl)
                .padding(.bottom, 40)
            }
        }
    }
}

private struct Page1_Intro: View {
    var body: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Spacer()

            Image(systemName: "face.smiling")
                .font(.system(size: 64))
                .foregroundColor(Color.appAccent)

            VStack(spacing: AppTokens.Spacing.sm) {
                Text("Theo dõi tâm trạng\nmỗi ngày")
                    .font(AppTokens.Font.title1(.bold))
                    .foregroundColor(Color.appTextPrimary)
                    .multilineTextAlignment(.center)

                Text("Chỉ một chạm mỗi ngày để hiểu\ncảm xúc và thói quen của bạn")
                    .font(AppTokens.Font.body())
                    .foregroundColor(Color.appTextSecondary)
                    .multilineTextAlignment(.center)
            }

            Spacer()
        }
        .padding(AppTokens.Spacing.xl)
    }
}

private struct Page2_Notification: View {
    @State private var permissionGranted: Bool = false
    @State private var showGuidance: Bool = false

    var body: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Spacer()

            Image(systemName: "bell.badge")
                .font(.system(size: 64))
                .foregroundColor(Color.appAccent)

            VStack(spacing: AppTokens.Spacing.sm) {
                Text("Nhận nhắc nhở hàng ngày")
                    .font(AppTokens.Font.title1(.bold))
                    .foregroundColor(Color.appTextPrimary)
                    .multilineTextAlignment(.center)

                Text("Chúng tôi sẽ nhắc bạn check-in\nmỗi ngày vào giờ bạn chọn")
                    .font(AppTokens.Font.body())
                    .foregroundColor(Color.appTextSecondary)
                    .multilineTextAlignment(.center)
            }

            Spacer()

            if showGuidance {
                Text("Bạn có thể bật thông báo sau trong Cài đặt")
                    .font(AppTokens.Font.caption())
                    .foregroundColor(Color.appTextSecondary)
            }

            if !permissionGranted {
                VStack(spacing: AppTokens.Spacing.sm) {
                    SkeuButton("Cho phép thông báo", style: .primary) {
                        UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .badge, .sound]) { granted, _ in
                            DispatchQueue.main.async {
                                permissionGranted = granted
                                if !granted { showGuidance = true }
                            }
                        }
                    }

                    SkeuButton("Để sau", style: .ghost) {
                        showGuidance = false
                    }
                }
                .padding(.bottom, 60)
            }
        }
        .padding(AppTokens.Spacing.xl)
    }
}

private struct Page3_FirstCheckin: View {
    let onComplete: () -> Void

    @State private var selectedMood: Int? = nil

    private let emojis: [(level: Int, emoji: String)] = [
        (1, "😭"), (2, "😢"), (3, "😐"), (4, "😊"), (5, "😍")
    ]

    var body: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Spacer()

            Text("Hôm nay bạn thế nào?")
                .font(AppTokens.Font.title2())
                .foregroundColor(Color.appTextPrimary)

            HStack(spacing: AppTokens.Spacing.lg) {
                ForEach(emojis, id: \.level) { item in
                    Text(item.emoji)
                        .font(.system(size: 40))
                        .scaleEffect(selectedMood == item.level ? 1.15 : 1.0)
                        .opacity(selectedMood == item.level ? 1.0 : 0.6)
                        .animation(AppTokens.Animation.spring, value: selectedMood)
                        .onTapGesture {
                            selectedMood = item.level
                            UIImpactFeedbackGenerator(style: .light).impactOccurred()
                        }
                }
            }
            .padding(.vertical, AppTokens.Spacing.md)

            Text("Chạm vào mặt cười để chọn")
                .font(AppTokens.Font.caption())
                .foregroundColor(Color.appTextSecondary)

            Spacer()

            SkeuButton("Bắt đầu!", style: .primary, isEnabled: selectedMood != nil, action: onComplete)
                .padding(.horizontal, AppTokens.Spacing.xl)
                .padding(.bottom, 40)
        }
        .padding(AppTokens.Spacing.xl)
    }
}

#Preview {
    OnboardingView(onComplete: {})
}
