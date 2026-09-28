import SwiftUI

struct AuroraGradientView: View {
    var body: some View {
        LinearGradient(
            colors: [
                AuroraTheme.Colors.backgroundStart,
                AuroraTheme.Colors.backgroundEnd,
                AuroraTheme.Colors.blueSoft,
            ],
            startPoint: .topLeading,
            endPoint: .bottomTrailing
        )
        .ignoresSafeArea()
        .overlay(
            ZStack {
                Circle()
                    .fill(AuroraTheme.Colors.accentStart.opacity(0.15))
                    .frame(width: 300, height: 300)
                    .blur(radius: 60)
                    .offset(x: -80, y: -120)

                Circle()
                    .fill(AuroraTheme.Colors.accentEnd.opacity(0.12))
                    .frame(width: 250, height: 250)
                    .blur(radius: 50)
                    .offset(x: 120, y: 80)

                Circle()
                    .fill(AuroraTheme.Colors.bluePastel.opacity(0.1))
                    .frame(width: 200, height: 200)
                    .blur(radius: 40)
                    .offset(x: 40, y: -200)
            }
        )
    }
}

struct AuroraGradientBackground<Content: View>: View {
    @ViewBuilder let content: Content

    init(@ViewBuilder content: () -> Content) {
        self.content = content()
    }

    var body: some View {
        ZStack {
            AuroraGradientView()
            content
        }
    }
}

#Preview {
    AuroraGradientBackground {
        VStack {
            Text("Aurora Background")
                .font(AuroraTheme.Typography.heading)
                .foregroundColor(AuroraTheme.Colors.textPrimary)
        }
    }
}
