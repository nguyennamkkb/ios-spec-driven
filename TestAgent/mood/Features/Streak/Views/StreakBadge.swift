import SwiftUI

struct StreakBadge: View {
    let streak: Int
    let warning: StreakWarning
    let onTap: () -> Void

    @State private var animateFire: Bool = false

    var body: some View {
        Button(action: onTap) {
            HStack(spacing: AppTokens.Spacing.md) {
                ZStack {
                    RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                        .fill(Color.appWarning.opacity(0.15))
                        .frame(width: 44, height: 44)

                    Image(systemName: "flame.fill")
                        .font(.system(size: 20))
                        .foregroundColor(Color.appWarning)
                        .scaleEffect(animateFire ? 1.2 : 1.0)
                }

                VStack(alignment: .leading, spacing: 2) {
                    Text("\(streak) ngày liên tiếp")
                        .font(AppTokens.Font.headline())
                        .foregroundColor(Color.appTextPrimary)

                    if warning == .willLose {
                        Text("Check-in ngay kẻo mất streak!")
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appError)
                    } else if warning == .onFire {
                        Text("Đang bùng cháy!")
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appWarning)
                    } else {
                        Text("Tiếp tục phát huy!")
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appTextSecondary)
                    }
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
            .overlay(
                RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous)
                    .stroke(warning == .willLose ? Color.appError.opacity(0.3) : Color.clear, lineWidth: 1.5)
            )
        }
        .buttonStyle(.plain)
        .onAppear {
            guard warning == .onFire else { return }
            animateFire = true
        }
        .animation(
            warning == .onFire
                ? .easeInOut(duration: 0.6).repeatForever(autoreverses: true)
                : .default,
            value: animateFire
        )
    }
}

#Preview {
    VStack(spacing: 16) {
        StreakBadge(streak: 3, warning: .none, onTap: {})
        StreakBadge(streak: 7, warning: .onFire, onTap: {})
        StreakBadge(streak: 5, warning: .willLose, onTap: {})
    }
    .padding()
}
