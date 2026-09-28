import SwiftUI

struct AuroraPageControl: View {
    let count: Int
    @Binding var currentIndex: Int
    let activeColor: Color
    let inactiveColor: Color
    let size: CGFloat
    let spacing: CGFloat

    init(
        count: Int,
        currentIndex: Binding<Int>,
        activeColor: Color = AuroraTheme.Colors.accent,
        inactiveColor: Color = AuroraTheme.Colors.border.opacity(0.3),
        size: CGFloat = 8,
        spacing: CGFloat = 6
    ) {
        self.count = count
        self._currentIndex = currentIndex
        self.activeColor = activeColor
        self.inactiveColor = inactiveColor
        self.size = size
        self.spacing = spacing
    }

    var body: some View {
        HStack(spacing: spacing) {
            ForEach(0..<count, id: \.self) { index in
                Capsule()
                    .fill(currentIndex == index ? activeColor : inactiveColor)
                    .frame(
                        width: currentIndex == index ? size * 2.5 : size,
                        height: size
                    )
                    .animation(.interactiveSpring(), value: currentIndex)
                    .onTapGesture {
                        withAnimation(.interactiveSpring()) { currentIndex = index }
                    }
            }
        }
    }
}

struct AuroraPageControlCompact: View {
    let count: Int
    @Binding var currentIndex: Int

    var body: some View {
        HStack(spacing: AuroraTheme.Spacing.xs) {
            ForEach(0..<count, id: \.self) { index in
                Circle()
                    .fill(currentIndex == index ? AuroraTheme.Colors.accent : AuroraTheme.Colors.border.opacity(0.25))
                    .frame(width: currentIndex == index ? 8 : 6, height: currentIndex == index ? 8 : 6)
                    .animation(.interactiveSpring(), value: currentIndex)
            }
        }
        .padding(.horizontal, 10)
        .padding(.vertical, 6)
        .background(
            Capsule()
                .fill(AuroraTheme.Colors.glassBackground)
                .background(
                    Capsule()
                        .fill(.ultraThinMaterial)
                )
        )
        .overlay(
            Capsule()
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
        .clipShape(Capsule())
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var page = 0

        var body: some View {
            VStack(spacing: AuroraTheme.Spacing.lg) {
                AuroraPageControl(count: 5, currentIndex: $page)

                AuroraPageControlCompact(count: 5, currentIndex: $page)

                Text("Page \(page + 1) of 5")
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
