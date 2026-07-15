import SwiftUI

struct AuroraBreadcrumbItem: Identifiable {
    let id: String
    let title: String

    init(id: String = UUID().uuidString, title: String) {
        self.id = id
        self.title = title
    }
}

struct AuroraBreadcrumb: View {
    let items: [AuroraBreadcrumbItem]
    let onSelect: (String) -> Void

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: AuroraTheme.Spacing.xs) {
                ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                    Button(action: { onSelect(item.id) }) {
                        Text(item.title.uppercased())
                            .font(.system(size: 11, weight: index == items.count - 1 ? .black : .medium))
                            .foregroundColor(index == items.count - 1 ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.textSecondary)
                            .lineLimit(1)
                    }
                    .buttonStyle(PlainButtonStyle())

                    if index < items.count - 1 {
                        Image(systemName: "chevron.right")
                            .font(.system(size: 8, weight: .bold))
                            .foregroundColor(AuroraTheme.Colors.muted)
                    }
                }
            }
            .padding(.horizontal, 1)
        }
    }
}

struct AuroraBreadcrumbView: View {
    let items: [AuroraBreadcrumbItem]
    @Binding var currentId: String
    let onNavigate: (String) -> Void

    var body: some View {
        HStack(spacing: 0) {
            Image(systemName: "folder")
                .font(Font.system(size: 12, weight: .bold))
                .foregroundColor(AuroraTheme.Colors.accent)
                .padding(.trailing, 6)

            AuroraBreadcrumb(items: items) { id in
                currentId = id
                onNavigate(id)
            }

            Spacer()
        }
        .padding(.horizontal, AuroraTheme.Spacing.md)
        .padding(.vertical, 10)
        .background(.ultraThinMaterial)
        .overlay(
            Rectangle()
                .fill(AuroraTheme.Colors.glassBorder)
                .frame(height: AuroraTheme.Border.width),
            alignment: .bottom
        )
    }
}

#Preview {
    VStack(spacing: 0) {
        AuroraBreadcrumbView(
            items: [
                AuroraBreadcrumbItem(id: "root", title: "My Notes"),
                AuroraBreadcrumbItem(id: "work", title: "Work"),
                AuroraBreadcrumbItem(id: "project", title: "Project X"),
            ],
            currentId: .constant("project"),
            onNavigate: { _ in }
        )

        AuroraBreadcrumb(
            items: [
                AuroraBreadcrumbItem(id: "1", title: "All"),
                AuroraBreadcrumbItem(id: "2", title: "Design"),
                AuroraBreadcrumbItem(id: "3", title: "Components"),
                AuroraBreadcrumbItem(id: "4", title: "AuroraBreadcrumb"),
            ],
            onSelect: { _ in }
        )
        .padding()
    }
    .background(AuroraTheme.Colors.background)
}
