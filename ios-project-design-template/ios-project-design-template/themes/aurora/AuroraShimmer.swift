import SwiftUI

struct AuroraShimmer: View {
    @State private var phase: CGFloat = -1

    var body: some View {
        GeometryReader { geo in
            Rectangle()
                .fill(AuroraTheme.Colors.border.opacity(0.1))
                .overlay(
                    Rectangle()
                        .fill(
                            LinearGradient(
                                gradient: Gradient(stops: [
                                    .init(color: .clear, location: 0),
                                    .init(color: AuroraTheme.Colors.border.opacity(0.2), location: 0.3),
                                    .init(color: AuroraTheme.Colors.border.opacity(0.3), location: 0.5),
                                    .init(color: AuroraTheme.Colors.border.opacity(0.2), location: 0.7),
                                    .init(color: .clear, location: 1),
                                ]),
                                startPoint: .leading,
                                endPoint: .trailing
                            )
                        )
                        .frame(width: geo.size.width * 0.5)
                        .offset(x: geo.size.width * phase)
                )
                .clipped()
        }
        .onAppear {
            withAnimation(.linear(duration: 1.5).repeatForever(autoreverses: false)) {
                phase = 1
            }
        }
    }
}

struct AuroraShimmerCard: View {
    var body: some View {
        AuroraCard {
            VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
                AuroraShimmer()
                    .frame(height: 20)
                    .frame(width: 160)

                AuroraShimmer()
                    .frame(height: 14)

                AuroraShimmer()
                    .frame(height: 14)
                    .frame(width: 200)

                HStack {
                    AuroraShimmer()
                        .frame(height: 18)
                        .frame(width: 50)
                    AuroraShimmer()
                        .frame(height: 18)
                        .frame(width: 60)
                    Spacer()
                    AuroraShimmer()
                        .frame(height: 18)
                        .frame(width: 80)
                }
            }
        }
    }
}

struct AuroraShimmerList: View {
    let count: Int

    init(count: Int = 3) {
        self.count = count
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.md) {
            ForEach(0..<count, id: \.self) { _ in
                AuroraShimmerCard()
            }
        }
    }
}

#Preview {
    AuroraShimmerList(count: 3)
        .padding()
        .background(AuroraTheme.Colors.background)
}
