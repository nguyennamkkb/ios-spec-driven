import SwiftUI

struct NeoCarousel<Content: View>: View {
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
        VStack(spacing: NeoTheme.Spacing.md) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: NeoTheme.Spacing.md) {
                    ForEach(Array(pages.enumerated()), id: \.offset) { index, page in
                        page
                            .frame(width: pageWidth)
                            .overlay(
                                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                            )
                            .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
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
                HStack(spacing: NeoTheme.Spacing.sm) {
                    ForEach(0..<pages.count, id: \.self) { index in
                        RoundedRectangle(cornerRadius: 2)
                            .fill(currentIndex == index ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.border.opacity(0.3))
                            .frame(width: currentIndex == index ? 24 : 8, height: 8)
                            .animation(.interactiveSpring, value: currentIndex)
                    }
                }
            }
        }
    }

    private var pageWidth: CGFloat {
        let padding = cardPadding * 2 + NeoTheme.Spacing.md * 2
        return UIScreen.main.bounds.width - padding
    }
}

#Preview {
    NeoCarousel(
        pages: [
            NeoCard { Text("Swipe me →").font(NeoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 80) },
            NeoCard { Text("Page 2").font(NeoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 80) },
            NeoCard { Text("Page 3").font(NeoTheme.Typography.body).frame(maxWidth: .infinity).padding(.vertical, 80) },
        ],
        cardPadding: NeoTheme.Spacing.lg
    )
    .padding()
    .background(NeoTheme.Colors.background)
}
