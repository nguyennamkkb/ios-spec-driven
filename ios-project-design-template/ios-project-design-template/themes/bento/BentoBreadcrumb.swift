import SwiftUI

struct BentoBreadcrumbItem: Identifiable {
    let id: String
    let title: String

    init(id: String = UUID().uuidString, title: String) {
        self.id = id
        self.title = title
    }
}

struct BentoBreadcrumb: View {
    let items: [BentoBreadcrumbItem]
    let onSelect: (String) -> Void

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: BentoTheme.Spacing.xs) {
                ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                    Button(action: { onSelect(item.id) }) {
                        Text(item.title.uppercased())
                            .font(.system(size: 11, weight: index == items.count - 1 ? .black : .medium))
                            .foregroundColor(index == items.count - 1 ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.textSecondary)
                            .lineLimit(1)
                    }
                    .buttonStyle(PlainButtonStyle())

                    if index < items.count - 1 {
                        Image(systemName: "chevron.right")
                            .font(.system(size: 8, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.muted)
                    }
                }
            }
            .padding(.horizontal, 1)
        }
    }
}

struct BentoBreadcrumbView: View {
    let items: [BentoBreadcrumbItem]
    @Binding var currentId: String
    let onNavigate: (String) -> Void

    var body: some View {
        HStack(spacing: 0) {
            Image(systemName: "folder")
                .font(Font.system(size: 12, weight: .bold))
                .foregroundColor(BentoTheme.Colors.accent)
                .padding(.trailing, 6)

            BentoBreadcrumb(items: items) { id in
                currentId = id
                onNavigate(id)
            }

            Spacer()
        }
        .padding(.horizontal, BentoTheme.Spacing.md)
        .padding(.vertical, 10)
        .background(BentoTheme.Colors.surface)
        .overlay(
            Rectangle()
                .fill(BentoTheme.Colors.border)
                .frame(height: BentoTheme.Border.width),
            alignment: .bottom
        )
    }
}

#Preview {
    VStack(spacing: 0) {
        BentoBreadcrumbView(
            items: [
                BentoBreadcrumbItem(id: "root", title: "My Notes"),
                BentoBreadcrumbItem(id: "work", title: "Work"),
                BentoBreadcrumbItem(id: "project", title: "Project X"),
            ],
            currentId: .constant("project"),
            onNavigate: { _ in }
        )

        BentoBreadcrumb(
            items: [
                BentoBreadcrumbItem(id: "1", title: "All"),
                BentoBreadcrumbItem(id: "2", title: "Design"),
                BentoBreadcrumbItem(id: "3", title: "Components"),
                BentoBreadcrumbItem(id: "4", title: "BentoBreadcrumb"),
            ],
            onSelect: { _ in }
        )
        .padding()
    }
    .background(BentoTheme.Colors.background)
}
