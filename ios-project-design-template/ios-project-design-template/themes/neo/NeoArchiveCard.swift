import SwiftUI

struct NeoArchiveItem: Identifiable {
    let id: String
    let title: String
    let subtitle: String
    let folder: String?
    let archivedAt: Date

    init(id: String = UUID().uuidString, title: String, subtitle: String, folder: String? = nil, archivedAt: Date = Date()) {
        self.id = id
        self.title = title
        self.subtitle = subtitle
        self.folder = folder
        self.archivedAt = archivedAt
    }
}

struct NeoArchiveCard: View {
    let item: NeoArchiveItem
    let onRestore: () -> Void
    let onDelete: () -> Void

    var body: some View {
        NeoCard {
            VStack(alignment: .leading, spacing: 6) {
                HStack {
                    Text(item.title)
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                        .lineLimit(1)

                    Spacer()

                    Text("Archived \(item.archivedAt, style: .date)")
                        .font(.system(size: 11, weight: .regular))
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                }

                Text(item.subtitle)
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                    .lineLimit(2)

                HStack(spacing: 12) {
                    if let folder = item.folder {
                        HStack(spacing: NeoTheme.Spacing.xs) {
                            Image(systemName: "folder")
                                .font(.system(size: 10))
                            Text(folder)
                        }
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.accent)
                    }

                    Spacer()

                    Button(action: onRestore) {
                        Text("RESTORE")
                            .font(.system(size: 10, weight: .black))
                            .foregroundColor(NeoTheme.Colors.accent)
                    }
                    .buttonStyle(PlainButtonStyle())

                    Button(action: onDelete) {
                        Image(systemName: "trash")
                            .font(.system(size: 13, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.destructive)
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
            .padding(.vertical, 4)
        }
    }
}

struct NeoArchiveList: View {
    let items: [NeoArchiveItem]
    let onRestore: (String) -> Void
    let onDelete: (String) -> Void

    var body: some View {
        VStack(spacing: 12) {
            ForEach(items) { item in
                NeoArchiveCard(
                    item: item,
                    onRestore: { onRestore(item.id) },
                    onDelete: { onDelete(item.id) }
                )
            }
        }
    }
}

#Preview {
    NeoArchiveList(
        items: [
            NeoArchiveItem(title: "Old Meeting Notes", subtitle: "Q2 review with the team about roadmap and milestones.", folder: "Work", archivedAt: Date().addingTimeInterval(-86400 * 30)),
            NeoArchiveItem(title: "Shopping List", subtitle: "Weekly groceries.", folder: "Personal", archivedAt: Date().addingTimeInterval(-86400 * 60)),
            NeoArchiveItem(title: "Project Ideas", subtitle: "Brainstorming for the redesign.", archivedAt: Date().addingTimeInterval(-86400 * 15)),
        ],
        onRestore: { _ in },
        onDelete: { _ in }
    )
    .padding()
    .background(NeoTheme.Colors.background)
}
