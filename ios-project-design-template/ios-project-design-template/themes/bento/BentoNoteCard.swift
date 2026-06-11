import SwiftUI

struct BentoNoteCard: View {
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
            BentoCard {
                VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                    HStack(alignment: .top, spacing: BentoTheme.Spacing.sm) {
                        Text(title)
                            .font(BentoTheme.Typography.heading)
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                            .lineLimit(1)
                        Spacer()
                        if isPinned {
                            Image(systemName: "pin.fill")
                                .font(BentoTheme.Typography.caption)
                                .foregroundColor(BentoTheme.Colors.accent)
                                .rotationEffect(.degrees(45))
                        }
                    }

                    Text(content)
                        .font(BentoTheme.Typography.body)
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                        .lineLimit(2)

                    HStack(spacing: BentoTheme.Spacing.sm) {
                        if !tags.isEmpty {
                            HStack(spacing: BentoTheme.Spacing.xs) {
                                ForEach(tags.prefix(3), id: \.self) { tag in
                                    BentoTag(tag)
                                }
                                if tags.count > 3 {
                                    Text("+\(tags.count - 3)")
                                        .font(BentoTheme.Typography.caption)
                                        .foregroundColor(BentoTheme.Colors.muted)
                                }
                            }
                        }
                        Spacer()
                        Text(date, style: .relative)
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                }
            }
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoNoteCard(
            title: "Meeting Notes",
            content: "Discuss Q3 roadmap and project timeline with the team. Action items: design review, budget approval.",
            date: Date().addingTimeInterval(-3600),
            tags: ["Work", "Urgent"],
            isPinned: true
        )

        BentoNoteCard(
            title: "Shopping List",
            content: "Milk, eggs, bread, butter, coffee beans",
            date: Date().addingTimeInterval(-86400 * 2),
            tags: ["Personal"]
        )
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
