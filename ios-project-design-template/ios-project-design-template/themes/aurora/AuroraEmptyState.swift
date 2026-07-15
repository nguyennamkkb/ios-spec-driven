import SwiftUI

struct AuroraEmptyState: View {
    let icon: String
    let title: String
    let message: String?
    let actionTitle: String?
    let action: (() -> Void)?

    init(
        icon: String,
        title: String,
        message: String? = nil,
        actionTitle: String? = nil,
        action: (() -> Void)? = nil
    ) {
        self.icon = icon
        self.title = title
        self.message = message
        self.actionTitle = actionTitle
        self.action = action
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.lg) {
            Image(systemName: icon)
                .font(.system(size: 52, weight: .bold))
                .foregroundColor(AuroraTheme.Colors.textSecondary)

            Text(title.uppercased())
                .font(AuroraTheme.Typography.title)
                .foregroundColor(AuroraTheme.Colors.textPrimary)
                .multilineTextAlignment(.center)

            if let message {
                Text(message)
                    .font(AuroraTheme.Typography.body)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
                    .multilineTextAlignment(.center)
            }

            if let actionTitle, let action {
                AuroraButton(actionTitle, action: action)
                    .frame(maxWidth: 280)
            }
        }
        .padding(AuroraTheme.Spacing.xl)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
}

#Preview {
    AuroraEmptyState(
        icon: "note.text",
        title: "No Notes Yet",
        message: "Tap the + button to create your first note.",
        actionTitle: "Create Note",
        action: {}
    )
    .background(AuroraTheme.Colors.background)
}
