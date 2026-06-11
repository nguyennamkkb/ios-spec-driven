import SwiftUI

struct NeoShimmer: View {
    @State private var phase: CGFloat = -1

    var body: some View {
        GeometryReader { geo in
            Rectangle()
                .fill(NeoTheme.Colors.border.opacity(0.1))
                .overlay(
                    Rectangle()
                        .fill(
                            LinearGradient(
                                gradient: Gradient(stops: [
                                    .init(color: .clear, location: 0),
                                    .init(color: NeoTheme.Colors.border.opacity(0.2), location: 0.3),
                                    .init(color: NeoTheme.Colors.border.opacity(0.3), location: 0.5),
                                    .init(color: NeoTheme.Colors.border.opacity(0.2), location: 0.7),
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

struct NeoShimmerCard: View {
    var body: some View {
        NeoCard {
            VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                NeoShimmer()
                    .frame(height: 20)
                    .frame(width: 160)

                NeoShimmer()
                    .frame(height: 14)

                NeoShimmer()
                    .frame(height: 14)
                    .frame(width: 200)

                HStack {
                    NeoShimmer()
                        .frame(height: 18)
                        .frame(width: 50)
                    NeoShimmer()
                        .frame(height: 18)
                        .frame(width: 60)
                    Spacer()
                    NeoShimmer()
                        .frame(height: 18)
                        .frame(width: 80)
                }
            }
        }
    }
}

struct NeoShimmerList: View {
    let count: Int

    init(count: Int = 3) {
        self.count = count
    }

    var body: some View {
        VStack(spacing: NeoTheme.Spacing.md) {
            ForEach(0..<count, id: \.self) { _ in
                NeoShimmerCard()
            }
        }
    }
}

#Preview {
    NeoShimmerList(count: 3)
        .padding()
        .background(NeoTheme.Colors.background)
}
