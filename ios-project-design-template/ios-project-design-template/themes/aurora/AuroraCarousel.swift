import SwiftUI

struct AuroraCarousel<Content: View>: View {
    let pages: [Content]
    let showsIndicator: Bool
    let cardPadding: CGFloat
    @State private var currentIndex: Int = 0

    init(
        pages: [Content],
        showsIndicator: Bool = true,
        cardPadding: CGFloat = 0
    ) {
        self.pages = pages
        self.showsIndicator = showsIndicator
        self.cardPadding = cardPadding
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.md) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: AuroraTheme.Spacing.md) {
                    ForEach(Array(pages.enumerated()), id: \.offset) { index, page in
                        page
                            .frame(width: pageWidth)
                            .overlay(
                                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                            )
                            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
                            .scrollTransition(.interactive, axis: .horizontal) { content, phase in
                                content
                                    .scaleEffect(phase.isIdentity ? 1 : 0.92)
                                    .opacity(phase.isIdentity ? 1 : 0.7)
                            }
                    }
                }
                .scrollTargetLayout()
                .padding(.horizontal, cardPadding)
            }
            .scrollTargetBehavior(.viewAligned)
            .scrollPosition(id: Binding(
                get: { currentIndex },
                set: { newValue in
                    if let newValue { currentIndex = newValue }
                }
            ), anchor: .center)

            if showsIndicator && pages.count > 1 {
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    ForEach(0..<pages.count, id: \.self) { index in
                        RoundedRectangle(cornerRadius: 2)
                            .fill(currentIndex == index ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.border.opacity(0.3))
                            .frame(width: currentIndex == index ? 24 : 8, height: 8)
                            .animation(.interactiveSpring, value: currentIndex)
                    }
                }
            }
        }
    }

    private var pageWidth: CGFloat {
        let padding = cardPadding * 2 + AuroraTheme.Spacing.md * 2
        return UIScreen.main.bounds.width - padding
    }
}

#Preview {
    AuroraCarousel(
        pages: [
            AuroraCard { Text("Swipe me →").font(AuroraTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 80) },
            AuroraCard { Text("Page 2").font(AuroraTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 80) },
            AuroraCard { Text("Page 3").font(AuroraTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 80) },
        ],
        cardPadding: AuroraTheme.Spacing.lg
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
