import SwiftUI

enum BentoCellSize {
    case small
    case wide
    case tall
    case full

    var gridColumns: Int {
        switch self {
        case .small, .tall: return 1
        case .wide, .full: return 2
        }
    }
}

struct BentoCell<Content: View>: View {
    let size: BentoCellSize
    let content: Content

    init(size: BentoCellSize = .small, @ViewBuilder content: () -> Content) {
        self.size = size
        self.content = content()
    }

    var body: some View {
        content
            .gridCellColumns(size.gridColumns)
    }
}

struct BentoGridLayout<Content: View>: View {
    let spacing: CGFloat
    let content: Content

    init(spacing: CGFloat = BentoTheme.Spacing.sm, @ViewBuilder content: () -> Content) {
        self.spacing = spacing
        self.content = content()
    }

    var body: some View {
        LazyVGrid(
            columns: Array(repeating: GridItem(.flexible(), spacing: spacing), count: 2),
            spacing: spacing
        ) {
            content
        }
    }
}
