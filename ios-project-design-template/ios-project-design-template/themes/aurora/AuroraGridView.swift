import SwiftUI

struct AuroraGridView<Data: Identifiable, Content: View>: View {
    let data: [Data]
    let columns: Int
    let spacing: CGFloat
    @ViewBuilder let content: (Data) -> Content

    init(
        _ data: [Data],
        columns: Int = 2,
        spacing: CGFloat = AuroraTheme.Spacing.md,
        @ViewBuilder content: @escaping (Data) -> Content
    ) {
        self.data = data
        self.columns = max(1, columns)
        self.spacing = spacing
        self.content = content
    }

    var body: some View {
        LazyVGrid(
            columns: Array(repeating: GridItem(.flexible(), spacing: spacing), count: columns),
            spacing: spacing
        ) {
            ForEach(data) { item in
                content(item)
            }
        }
    }
}

#Preview {
    struct PreviewItem: Identifiable {
        let id = UUID()
        let title: String
        let subtitle: String
    }

    let items = [
        PreviewItem(title: "Meeting", subtitle: "Q3 roadmap"),
        PreviewItem(title: "Shopping", subtitle: "Groceries"),
        PreviewItem(title: "Ideas", subtitle: "Brainstorm"),
        PreviewItem(title: "Journal", subtitle: "Daily entry"),
        PreviewItem(title: "Tasks", subtitle: "Todo list"),
        PreviewItem(title: "Notes", subtitle: "Random thoughts"),
    ]

    return ScrollView {
        AuroraGridView(items, columns: 2) { item in
            AuroraCard {
                    VStack(alignment: .leading, spacing: AuroraTheme.Spacing.xs) {
                    Text(item.title).font(AuroraTheme.Typography.body)
                    Text(item.subtitle).font(AuroraTheme.Typography.caption).foregroundColor(AuroraTheme.Colors.textSecondary)
                }
                .frame(maxWidth: .infinity, alignment: .leading)
            }
        }
        .padding()
    }
    .background(AuroraTheme.Colors.background)
}
