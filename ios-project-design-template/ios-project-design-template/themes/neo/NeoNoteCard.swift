import SwiftUI

struct NeoNoteCard: View {
    let title: String
    let content: String
    let date: Date
    let tags: [String]
    let isPinned: Bool
    let action: () -> Void

    init(
        title: String,
        content: String,
        date: Date = Date(),
        tags: [String] = [],
        isPinned: Bool = false,
        action: @escaping () -> Void = {}
    ) {
        self.title = title
        self.content = content
        self.date = date
        self.tags = tags
        self.isPinned = isPinned
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            NeoCard {
                VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                    HStack(alignment: .top, spacing: NeoTheme.Spacing.sm) {
                        Text(title)
                            .font(NeoTheme.Typography.heading)
                            .foregroundColor(NeoTheme.Colors.textPrimary)
                            .lineLimit(1)
                        Spacer()
                        if isPinned {
                            Image(systemName: "pin.fill")
                                .font(.system(size: 12, weight: .bold))
                                .foregroundColor(NeoTheme.Colors.accent)
                                .rotationEffect(.degrees(45))
                        }
                    }

                    Text(content)
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                        .lineLimit(2)

                    HStack(spacing: NeoTheme.Spacing.sm) {
                        if !tags.isEmpty {
                            HStack(spacing: NeoTheme.Spacing.xs) {
                                ForEach(tags.prefix(3), id: \.self) { tag in
                                    NeoTag(tag)
                                }
                                if tags.count > 3 {
                                    Text("+\(tags.count - 3)")
                                        .font(NeoTheme.Typography.caption)
                                        .foregroundColor(NeoTheme.Colors.muted)
                                }
                            }
                        }
                        Spacer()
                        Text(date, style: .relative)
                            .font(NeoTheme.Typography.caption)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                }
            }
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoNoteCard(
            title: "Meeting Notes",
            content: "Discuss Q3 roadmap and project timeline with the team. Action items: design review, budget approval.",
            date: Date().addingTimeInterval(-3600),
            tags: ["Work", "Urgent"],
            isPinned: true
        )

        NeoNoteCard(
            title: "Shopping List",
            content: "Milk, eggs, bread, butter, coffee beans",
            date: Date().addingTimeInterval(-86400 * 2),
            tags: ["Personal"]
        )
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
