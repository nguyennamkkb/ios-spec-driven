import SwiftUI

struct SettingsView: View {
    @StateObject private var darkModeManager = DarkModeManager.shared
    @StateObject private var premiumManager = PremiumManager.shared
    @State private var showReminders: Bool = false
    @State private var showActivityMgmt: Bool = false
    @State private var showIAP: Bool = false

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 0) {
                    // Hero Header
                    VStack(spacing: AppTokens.Spacing.sm) {
                        ZStack {
                            Circle()
                                .fill(.white.opacity(0.2))
                                .frame(width: 72, height: 72)
                            Image(systemName: "face.smiling")
                                .font(.system(size: 32))
                                .foregroundColor(.white)
                        }

                        Text("MoodTracker")
                            .font(AppTokens.Font.title2(.bold))
                            .foregroundColor(.white)

                        if premiumManager.isPremium {
                            HStack(spacing: 4) {
                                Image(systemName: "star.fill")
                                    .font(.system(size: 12))
                                Text("Premium")
                                    .font(AppTokens.Font.caption(.bold))
                            }
                            .foregroundColor(.white)
                            .padding(.horizontal, 12)
                            .padding(.vertical, 4)
                            .background(.white.opacity(0.2))
                            .clipShape(Capsule())
                        }
                    }
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, AppTokens.Spacing.xl)
                    .background(AppTokens.Color.heroGradient)

                    // Content
                    VStack(spacing: AppTokens.Spacing.md) {
                        // Premium Upgrade
                        if !premiumManager.isPremium {
                            Button(action: { showIAP = true }) {
                                HStack(spacing: AppTokens.Spacing.md) {
                                    ZStack {
                                        RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                                            .fill(AppTokens.Color.accentGradient)
                                            .frame(width: 40, height: 40)
                                        Image(systemName: "star.fill")
                                            .font(.system(size: 16))
                                            .foregroundColor(.white)
                                    }

                                    VStack(alignment: .leading, spacing: 2) {
                                        Text("Nâng cấp Premium")
                                            .font(AppTokens.Font.headline())
                                            .foregroundColor(Color.appTextPrimary)
                                        Text("Mở khóa tất cả tính năng")
                                            .font(AppTokens.Font.caption())
                                            .foregroundColor(Color.appTextSecondary)
                                    }

                                    Spacer()

                                    Image(systemName: "chevron.right")
                                        .font(.system(size: 14, weight: .medium))
                                        .foregroundColor(Color.appTextTertiary)
                                }
                                .padding(AppTokens.Spacing.md)
                                .background(Color.appSurfaceElevated)
                                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                                .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
                            }
                            .buttonStyle(.plain)
                        }

                        // Settings Groups
                        settingsGroup {
                            settingsRow(icon: "globe", iconColor: Color.appInfo, label: "Ngôn ngữ") {
                                Text("Tiếng Việt")
                                    .font(AppTokens.Font.subhead())
                                    .foregroundColor(Color.appTextSecondary)
                            }

                            Divider().padding(.leading, 48)

                            settingsRow(icon: "bell", iconColor: Color.appWarning, label: "Nhắc nhở") {
                                Image(systemName: "chevron.right")
                                    .font(.system(size: 14, weight: .medium))
                                    .foregroundColor(Color.appTextTertiary)
                            }
                            .onTapGesture { showReminders = true }
                        }

                        // Dark Mode
                        VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                            HStack(spacing: AppTokens.Spacing.md) {
                                ZStack {
                                    RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                                        .fill(Color.appAccent.opacity(0.12))
                                        .frame(width: 32, height: 32)
                                    Image(systemName: "moon.fill")
                                        .font(.system(size: 14))
                                        .foregroundColor(Color.appAccent)
                                }

                                Text("Chế độ tối")
                                    .font(AppTokens.Font.body())
                                    .foregroundColor(Color.appTextPrimary)
                            }

                            Picker("Chế độ", selection: $darkModeManager.mode) {
                                ForEach(DarkMode.allCases, id: \.self) { mode in
                                    Text(mode.displayName).tag(mode)
                                }
                            }
                            .pickerStyle(.segmented)
                            .onChange(of: darkModeManager.mode) { newMode in
                                darkModeManager.setMode(newMode)
                            }
                        }
                        .padding(AppTokens.Spacing.md)
                        .background(Color.appSurfaceElevated)
                        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))

                        settingsGroup {
                            settingsRow(icon: "square.grid.2x2", iconColor: Color.appAccent, label: "Quản lý hoạt động") {
                                Image(systemName: "chevron.right")
                                    .font(.system(size: 14, weight: .medium))
                                    .foregroundColor(Color.appTextTertiary)
                            }
                            .onTapGesture { showActivityMgmt = true }
                        }

                        settingsGroup {
                            NavigationLink {
                                VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                                    Text("MoodTracker v1.0")
                                        .font(AppTokens.Font.headline())
                                    Text("Ứng dụng theo dõi tâm trạng cho giới trẻ Việt Nam.")
                                        .font(AppTokens.Font.subhead())
                                        .foregroundColor(Color.appTextSecondary)
                                }
                                .padding()
                                .navigationTitle("Giới thiệu")
                            } label: {
                                settingsRowLabel(icon: "info.circle", iconColor: Color.appInfo, label: "Giới thiệu") {
                                    Image(systemName: "chevron.right")
                                        .font(.system(size: 14, weight: .medium))
                                        .foregroundColor(Color.appTextTertiary)
                                }
                            }

                            Divider().padding(.leading, 48)

                            Button(action: rateApp) {
                                settingsRowLabel(icon: "star.bubble", iconColor: Color.appWarning, label: "Đánh giá app") {
                                    Image(systemName: "chevron.right")
                                        .font(.system(size: 14, weight: .medium))
                                        .foregroundColor(Color.appTextTertiary)
                                }
                            }
                        }
                    }
                    .padding()
                    .offset(y: -AppTokens.Spacing.lg)
                }
            }
            .background(Color.appBackground)
            .ignoresSafeArea(edges: .top)
            .navigationTitle("")
            .navigationBarHidden(true)
            .navigationDestination(isPresented: $showReminders) { RemindersView() }
            .navigationDestination(isPresented: $showActivityMgmt) { ActivityManagementView() }
            .sheet(isPresented: $showIAP) { NavigationStack { IAPShopView() } }
        }
    }

    private func settingsGroup<Content: View>(@ViewBuilder content: () -> Content) -> some View {
        VStack(spacing: 0) { content() }
            .background(Color.appSurfaceElevated)
            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
    }

    private func settingsRow<Trailing: View>(
        icon: String, iconColor: Color, label: String,
        @ViewBuilder trailing: () -> Trailing
    ) -> some View {
        settingsRowLabel(icon: icon, iconColor: iconColor, label: label, trailing: trailing)
            .padding(.vertical, 2)
    }

    private func settingsRowLabel<Trailing: View>(
        icon: String, iconColor: Color, label: String,
        @ViewBuilder trailing: () -> Trailing
    ) -> some View {
        HStack(spacing: AppTokens.Spacing.md) {
            ZStack {
                RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                    .fill(iconColor.opacity(0.12))
                    .frame(width: 32, height: 32)
                Image(systemName: icon)
                    .font(.system(size: 14, weight: .medium))
                    .foregroundColor(iconColor)
            }

            Text(label)
                .font(AppTokens.Font.body())
                .foregroundColor(Color.appTextPrimary)

            Spacer()

            trailing()
        }
        .padding(AppTokens.Spacing.md)
    }

    private func rateApp() {
        guard let url = URL(string: "itms-apps://apple.com/app/id0000000000") else { return }
        UIApplication.shared.open(url)
    }
}

#Preview {
    SettingsView()
}
