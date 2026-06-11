import SwiftUI

struct SplashView: View {
    let onComplete: () -> Void

    @State private var opacity: Double = 0
    @State private var scale: Double = 0.8

    var body: some View {
        ZStack {
            AppTokens.Color.heroGradient
                .ignoresSafeArea()

            VStack(spacing: AppTokens.Spacing.lg) {
                ZStack {
                    RoundedRectangle(cornerRadius: AppTokens.Radius.xl, style: .continuous)
                        .fill(.white)
                        .frame(width: 88, height: 88)
                        .shadow(color: .black.opacity(0.15), radius: 20, x: 0, y: 8)

                    Text("M")
                        .font(AppTokens.Font.largeTitle(.bold))
                        .foregroundColor(Color.appAccent)
                }

                VStack(spacing: AppTokens.Spacing.xs) {
                    Text("MoodTracker")
                        .font(AppTokens.Font.title1(.bold))
                        .foregroundColor(.white)

                    Text("Hiểu cảm xúc mỗi ngày")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(.white.opacity(0.8))
                }

                ProgressView()
                    .tint(.white)
                    .padding(.top, AppTokens.Spacing.lg)
            }
            .opacity(opacity)
            .scaleEffect(scale)
        }
        .onAppear {
            withAnimation(.easeOut(duration: 0.5)) {
                opacity = 1
                scale = 1
            }
            DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) { onComplete() }
        }
    }
}

#Preview {
    SplashView(onComplete: {})
}
