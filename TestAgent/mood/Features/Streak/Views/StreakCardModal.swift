import SwiftUI

struct StreakCardModal: View {
    @Environment(\.dismiss) private var dismiss
    let currentStreak: Int
    let bestStreak: Int
    let weekDays: [DayCheckInStatus]

    @State private var animate: Bool = false

    var body: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Capsule()
                .fill(Color.appTextTertiary)
                .frame(width: 36, height: 4)
                .padding(.top, AppTokens.Spacing.sm)

            Image(systemName: "flame.fill")
                .font(.system(size: 56))
                .foregroundColor(Color.appAccent)
                .scaleEffect(animate ? 1.1 : 1.0)
                .animation(.easeInOut(duration: 0.5).repeatForever(autoreverses: true), value: animate)

            VStack(spacing: AppTokens.Spacing.xs) {
                Text("\(currentStreak)")
                    .font(AppTokens.Font.largeTitle())
                    .foregroundColor(Color.appAccent)

                Text("ngày liên tiếp")
                    .font(AppTokens.Font.title3())
                    .foregroundColor(Color.appTextSecondary)
            }

            if bestStreak > currentStreak {
                Text("Kỷ lục: \(bestStreak) ngày")
                    .font(AppTokens.Font.subhead())
                    .foregroundColor(Color.appTextSecondary)
            }

            HStack(spacing: AppTokens.Spacing.sm) {
                ForEach(weekDays) { day in
                    VStack(spacing: 4) {
                        Text(day.dayLabel)
                            .font(AppTokens.Font.caption2())
                            .foregroundColor(Color.appTextTertiary)
                        Image(systemName: day.checkedIn ? "checkmark.circle.fill" : "circle")
                            .font(.system(size: 20))
                            .foregroundColor(day.checkedIn ? Color.appSuccess : Color.appTextTertiary)
                    }
                }
            }

            SkeuButton("Chia sẻ", style: .secondary, icon: "square.and.arrow.up") {
                shareCard()
            }
            .padding(.horizontal, AppTokens.Spacing.xl)
        }
        .padding()
        .background(Color.appSurfaceElevated)
        .onAppear { animate = true }
    }

    private func shareCard() {
        let view = VStack(spacing: 16) {
            Image(systemName: "flame.fill").font(.system(size: 48)).foregroundColor(Color.appAccent)
            Text("\(currentStreak)").font(AppTokens.Font.largeTitle()).foregroundColor(Color.appAccent)
            Text("ngày liên tiếp").font(AppTokens.Font.title3())
        }
        .padding(32)
        .background(Color.appSurfaceElevated)

        let renderer = ImageRenderer(content: view)
        renderer.scale = UIScreen.main.scale
        guard let image = renderer.uiImage else { return }

        let activityVC = UIActivityViewController(activityItems: [image], applicationActivities: nil)
        guard let windowScene = UIApplication.shared.connectedScenes.first as? UIWindowScene,
              let root = windowScene.windows.first?.rootViewController else { return }
        root.present(activityVC, animated: true)
    }
}

struct DayCheckInStatus: Identifiable {
    let id: String
    let dayLabel: String
    let checkedIn: Bool
}

#Preview {
    StreakCardModal(
        currentStreak: 12,
        bestStreak: 15,
        weekDays: (0..<7).map { i in
            DayCheckInStatus(id: "\(i)", dayLabel: ["T2","T3","T4","T5","T6","T7","CN"][i], checkedIn: i < 5)
        }
    )
}
