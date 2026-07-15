import SwiftUI

struct NeoListView<Data: Identifiable, Content: View>: View {
    let data: [Data]
    let showsDividers: Bool
    @ViewBuilder let content: (Data) -> Content

    init(
        _ data: [Data],
        showsDividers: Bool = true,
        @ViewBuilder content: @escaping (Data) -> Content
    ) {
        self.data = data
        self.showsDividers = showsDividers
        self.content = content
    }

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array(data.enumerated()), id: \.offset) { index, item in
                content(item)
                    .padding(.vertical, NeoTheme.Spacing.sm)

                if showsDividers && index < data.count - 1 {
                    NeoDivider()
                }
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
        PreviewItem(title: "Meeting Notes", subtitle: "Q3 roadmap discussion"),
        PreviewItem(title: "Shopping List", subtitle: "Milk, eggs, bread"),
        PreviewItem(title: "Project Ideas", subtitle: "Brainstorming session"),
    ]

    return ScrollView {
        NeoListView(items) { item in
            NeoCard {
                HStack {
                    VStack(alignment: .leading, spacing: NeoTheme.Spacing.xs) {
                        Text(item.title).font(NeoTheme.Typography.body)
                        Text(item.subtitle).font(NeoTheme.Typography.caption).foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                    Spacer()
                    Image(systemName: "chevron.right").foregroundColor(NeoTheme.Colors.muted)
                }
            }
        }
        .padding()
    }
    .background(NeoTheme.Colors.background)
}
