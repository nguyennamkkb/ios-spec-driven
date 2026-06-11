import SwiftUI

struct BentoPageControl: View {
    let count: Int
    @Binding var currentIndex: Int
    let activeColor: Color
    let inactiveColor: Color
    let size: CGFloat
    let spacing: CGFloat

    init(
        count: Int,
        currentIndex: Binding<Int>,
        activeColor: Color = BentoTheme.Colors.textPrimary,
        inactiveColor: Color = BentoTheme.Colors.border.opacity(0.3),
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

struct BentoPageControlCompact: View {
    let count: Int
    @Binding var currentIndex: Int

    var body: some View {
        HStack(spacing: BentoTheme.Spacing.xs) {
            ForEach(0..<count, id: \.self) { index in
                Circle()
                    .fill(currentIndex == index ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.border.opacity(0.25))
                    .frame(width: currentIndex == index ? 8 : 6, height: currentIndex == index ? 8 : 6)
                    .animation(.interactiveSpring(), value: currentIndex)
            }
        }
        .padding(.horizontal, 10)
        .padding(.vertical, 6)
        .background(BentoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: 20)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
        .clipShape(Capsule())
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var page = 0

        var body: some View {
            VStack(spacing: BentoTheme.Spacing.lg) {
                BentoPageControl(count: 5, currentIndex: $page)

                BentoPageControlCompact(count: 5, currentIndex: $page)

                Text("Page \(page + 1) of 5")
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }
            .padding()
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
