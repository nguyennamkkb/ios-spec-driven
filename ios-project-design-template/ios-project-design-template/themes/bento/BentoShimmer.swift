import SwiftUI

struct BentoShimmer: View {
    @State private var phase: CGFloat = -1

    var body: some View {
        GeometryReader { geo in
            Rectangle()
                .fill(BentoTheme.Colors.border.opacity(0.1))
                .overlay(
                    Rectangle()
                        .fill(
                            LinearGradient(
                                gradient: Gradient(stops: [
                                    .init(color: .clear, location: 0),
                                    .init(color: BentoTheme.Colors.border.opacity(0.2), location: 0.3),
                                    .init(color: BentoTheme.Colors.border.opacity(0.3), location: 0.5),
                                    .init(color: BentoTheme.Colors.border.opacity(0.2), location: 0.7),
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

struct BentoShimmerCard: View {
    var body: some View {
        BentoCard {
            VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                BentoShimmer()
                    .frame(height: 20)
                    .frame(width: 160)

                BentoShimmer()
                    .frame(height: 14)

                BentoShimmer()
                    .frame(height: 14)
                    .frame(width: 200)

                HStack {
                    BentoShimmer()
                        .frame(height: 18)
                        .frame(width: 50)
                    BentoShimmer()
                        .frame(height: 18)
                        .frame(width: 60)
                    Spacer()
                    BentoShimmer()
                        .frame(height: 18)
                        .frame(width: 80)
                }
            }
        }
    }
}

struct BentoShimmerList: View {
    let count: Int

    init(count: Int = 3) {
        self.count = count
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            ForEach(0..<count, id: \.self) { _ in
                BentoShimmerCard()
            }
        }
    }
}

#Preview {
    BentoShimmerList(count: 3)
        .padding()
        .background(BentoTheme.Colors.background)
}
