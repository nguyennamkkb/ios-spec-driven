import SwiftUI

struct SkeuProgress: View {
    @State private var animating = false

    var body: some View {
        HStack(spacing: AppTokens.Spacing.sm) {
            ForEach(0..<3, id: \.self) { index in
                Circle()
                    .fill(Color.appAccent)
                    .frame(width: 6, height: 6)
                    .scaleEffect(animating ? 1.0 : 0.5)
                    .opacity(animating ? 1.0 : 0.3)
                    .animation(
                        .easeInOut(duration: 0.5)
                            .repeatForever(autoreverses: true)
                            .delay(Double(index) * 0.15),
                        value: animating
                    )
            }
        }
        .onAppear { animating = true }
    }
}

struct SkeuLoadingView: View {
    var body: some View {
        VStack(spacing: AppTokens.Spacing.md) {
            SkeuProgress()
            Text("Đang tải...")
                .font(AppTokens.Font.subhead())
                .foregroundColor(Color.appTextSecondary)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
}
