import SwiftUI

struct BentoArchiveItem: Identifiable {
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

struct BentoArchiveCard: View {
    let item: BentoArchiveItem
    let onRestore: () -> Void
    let onDelete: () -> Void

    var body: some View {
        BentoCard {
            VStack(alignment: .leading, spacing: 6) {
                HStack {
                    Text(item.title)
                        .font(BentoTheme.Typography.body)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                        .lineLimit(1)

                    Spacer()

                    Text("Archived \(item.archivedAt, style: .date)")
                        .font(.system(size: 11, weight: .regular))
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                }

                Text(item.subtitle)
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                    .lineLimit(2)

                HStack(spacing: 12) {
                    if let folder = item.folder {
                        HStack(spacing: BentoTheme.Spacing.xs) {
                            Image(systemName: "folder")
                                .font(.system(size: 10))
                            Text(folder)
                        }
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.accent)
                    }

                    Spacer()

                    Button(action: onRestore) {
                        Text("RESTORE")
                            .font(.system(size: 10, weight: .black))
                            .foregroundColor(BentoTheme.Colors.accent)
                    }
                    .buttonStyle(PlainButtonStyle())

                    Button(action: onDelete) {
                        Image(systemName: "trash")
                            .font(.system(size: 13, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.destructive)
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
            .padding(.vertical, 4)
        }
    }
}

struct BentoArchiveList: View {
    let items: [BentoArchiveItem]
    let onRestore: (String) -> Void
    let onDelete: (String) -> Void

    var body: some View {
        VStack(spacing: 12) {
            ForEach(items) { item in
                BentoArchiveCard(
                    item: item,
                    onRestore: { onRestore(item.id) },
                    onDelete: { onDelete(item.id) }
                )
            }
        }
    }
}

#Preview {
    BentoArchiveList(
        items: [
            BentoArchiveItem(title: "Old Meeting Notes", subtitle: "Q2 review with the team about roadmap and milestones.", folder: "Work", archivedAt: Date().addingTimeInterval(-86400 * 30)),
            BentoArchiveItem(title: "Shopping List", subtitle: "Weekly groceries.", folder: "Personal", archivedAt: Date().addingTimeInterval(-86400 * 60)),
            BentoArchiveItem(title: "Project Ideas", subtitle: "Brainstorming for the redesign.", archivedAt: Date().addingTimeInterval(-86400 * 15)),
        ],
        onRestore: { _ in },
        onDelete: { _ in }
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
