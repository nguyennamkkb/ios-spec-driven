import SwiftUI

struct SkeuTabItem: Identifiable {
    let id = UUID()
    let title: String
    let icon: String
    var badge: Int? = nil
}

struct SkeuTabBar: View {
    @Binding var selectedTab: Int
    let tabs: [SkeuTabItem]

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(tabs.enumerated()), id: \.element.id) { index, tab in
                Button(action: {
                    withAnimation(AppTokens.Animation.easeOut) {
                        selectedTab = index
                    }
                }) {
                    VStack(spacing: 2) {
                        ZStack(alignment: .topTrailing) {
                            Image(systemName: tab.icon)
                                .font(.system(size: 22, weight: .medium))
                                .foregroundColor(selectedTab == index ? Color.appAccent : Color.appTextTertiary)
                                .frame(height: 24)

                            if let badge = tab.badge, badge > 0 {
                                Text("\(badge)")
                                    .font(.system(size: 10, weight: .bold))
                                    .foregroundColor(.white)
                                    .frame(width: 16, height: 16)
                                    .background(Color.appError)
                                    .clipShape(Circle())
                                    .offset(x: 8, y: -6)
                            }
                        }

                        Text(tab.title)
                            .font(AppTokens.Font.caption2(.medium))
                            .foregroundColor(selectedTab == index ? Color.appAccent : Color.appTextTertiary)
                    }
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, AppTokens.Spacing.sm)
                }
                .buttonStyle(.plain)
            }
        }
        .padding(.horizontal, AppTokens.Spacing.xs)
        .padding(.top, AppTokens.Spacing.sm)
        .padding(.bottom, 20)
        .background(
            Rectangle()
                .fill(Color.appBackground.opacity(0.95))
                .overlay(
                    VStack(spacing: 0) {
                        Color.appBorder
                            .frame(height: 0.5)
                        Spacer(minLength: 0)
                    }
                )
        )
    }
}
