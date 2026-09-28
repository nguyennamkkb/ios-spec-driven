import SwiftUI

struct AuroraNoteCard: View {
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
            AuroraCard {
                VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
                    HStack(alignment: .top, spacing: AuroraTheme.Spacing.sm) {
                        Text(title)
                            .font(AuroraTheme.Typography.heading)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                            .lineLimit(1)
                        Spacer()
                        if isPinned {
                            Image(systemName: "pin.fill")
                                .font(AuroraTheme.Typography.caption)
                                .foregroundColor(AuroraTheme.Colors.accent)
                                .rotationEffect(.degrees(45))
                        }
                    }

                    Text(content)
                        .font(AuroraTheme.Typography.body)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                        .lineLimit(2)

                    HStack(spacing: AuroraTheme.Spacing.sm) {
                        if !tags.isEmpty {
                            HStack(spacing: AuroraTheme.Spacing.xs) {
                                ForEach(tags.prefix(3), id: \.self) { tag in
                                    AuroraTag(tag)
                                }
                                if tags.count > 3 {
                                    Text("+\(tags.count - 3)")
                                        .font(AuroraTheme.Typography.caption)
                                        .foregroundColor(AuroraTheme.Colors.muted)
                                }
                            }
                        }
                        Spacer()
                        Text(date, style: .relative)
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                    }
                }
            }
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraNoteCard(
            title: "Meeting Notes",
            content: "Discuss Q3 roadmap and project timeline with the team. Action items: design review, budget approval.",
            date: Date().addingTimeInterval(-3600),
            tags: ["Work", "Urgent"],
            isPinned: true
        )

        AuroraNoteCard(
            title: "Shopping List",
            content: "Milk, eggs, bread, butter, coffee beans",
            date: Date().addingTimeInterval(-86400 * 2),
            tags: ["Personal"]
        )
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
