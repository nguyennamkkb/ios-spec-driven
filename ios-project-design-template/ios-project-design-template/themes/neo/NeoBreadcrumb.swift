import SwiftUI

struct NeoBreadcrumbItem: Identifiable {
    let id: String
    let title: String

    init(id: String = UUID().uuidString, title: String) {
        self.id = id
        self.title = title
    }
}

struct NeoBreadcrumb: View {
    let items: [NeoBreadcrumbItem]
    let onSelect: (String) -> Void

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: NeoTheme.Spacing.xs) {
                ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                    Button(action: { onSelect(item.id) }) {
                        Text(item.title.uppercased())
                            .font(.system(size: 11, weight: index == items.count - 1 ? .black : .medium))
                            .foregroundColor(index == items.count - 1 ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.textSecondary)
                            .lineLimit(1)
                    }
                    .buttonStyle(PlainButtonStyle())

                    if index < items.count - 1 {
                        Image(systemName: "chevron.right")
                            .font(.system(size: 8, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.muted)
                    }
                }
            }
            .padding(.horizontal, 1)
        }
    }
}

struct NeoBreadcrumbView: View {
    let items: [NeoBreadcrumbItem]
    @Binding var currentId: String
    let onNavigate: (String) -> Void

    var body: some View {
        HStack(spacing: 0) {
            Image(systemName: "folder")
                .font(Font.system(size: 12, weight: .bold))
                .foregroundColor(NeoTheme.Colors.accent)
                .padding(.trailing, 6)

            NeoBreadcrumb(items: items) { id in
                currentId = id
                onNavigate(id)
            }

            Spacer()
        }
        .padding(.horizontal, NeoTheme.Spacing.md)
        .padding(.vertical, 10)
        .background(NeoTheme.Colors.surface)
        .overlay(
            Rectangle()
                .fill(NeoTheme.Colors.border)
                .frame(height: NeoTheme.Border.width),
            alignment: .bottom
        )
    }
}

#Preview {
    VStack(spacing: 0) {
        NeoBreadcrumbView(
            items: [
                NeoBreadcrumbItem(id: "root", title: "My Notes"),
                NeoBreadcrumbItem(id: "work", title: "Work"),
                NeoBreadcrumbItem(id: "project", title: "Project X"),
            ],
            currentId: .constant("project"),
            onNavigate: { _ in }
        )

        NeoBreadcrumb(
            items: [
                NeoBreadcrumbItem(id: "1", title: "All"),
                NeoBreadcrumbItem(id: "2", title: "Design"),
                NeoBreadcrumbItem(id: "3", title: "Components"),
                NeoBreadcrumbItem(id: "4", title: "NeoBreadcrumb"),
            ],
            onSelect: { _ in }
        )
        .padding()
    }
    .background(NeoTheme.Colors.background)
}
