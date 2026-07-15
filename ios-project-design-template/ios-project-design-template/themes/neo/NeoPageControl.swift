import SwiftUI

struct NeoPageControl: View {
    let count: Int
    @Binding var currentIndex: Int
    let activeColor: Color
    let inactiveColor: Color
    let size: CGFloat
    let spacing: CGFloat

    init(
        count: Int,
        currentIndex: Binding<Int>,
        activeColor: Color = NeoTheme.Colors.textPrimary,
        inactiveColor: Color = NeoTheme.Colors.border.opacity(0.3),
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

struct NeoPageControlCompact: View {
    let count: Int
    @Binding var currentIndex: Int

    var body: some View {
        HStack(spacing: NeoTheme.Spacing.xs) {
            ForEach(0..<count, id: \.self) { index in
                Circle()
                    .fill(currentIndex == index ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.border.opacity(0.25))
                    .frame(width: currentIndex == index ? 8 : 6, height: currentIndex == index ? 8 : 6)
                    .animation(.interactiveSpring(), value: currentIndex)
            }
        }
        .padding(.horizontal, 10)
        .padding(.vertical, 6)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: 20)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(Capsule())
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var page = 0

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.lg) {
                NeoPageControl(count: 5, currentIndex: $page)

                NeoPageControlCompact(count: 5, currentIndex: $page)

                Text("Page \(page + 1) of 5")
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
