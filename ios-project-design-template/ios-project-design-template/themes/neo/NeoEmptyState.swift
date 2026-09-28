import SwiftUI

struct NeoEmptyState: View {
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
        VStack(spacing: NeoTheme.Spacing.lg) {
            Image(systemName: icon)
                .font(.system(size: 52, weight: .bold))
                .foregroundColor(NeoTheme.Colors.textSecondary)

            Text(title.uppercased())
                .font(NeoTheme.Typography.title)
                .foregroundColor(NeoTheme.Colors.textPrimary)
                .multilineTextAlignment(.center)

            if let message {
                Text(message)
                    .font(NeoTheme.Typography.body)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                    .multilineTextAlignment(.center)
            }

            if let actionTitle, let action {
                NeoButton(actionTitle, variant: .secondary, action: action)
                    .frame(maxWidth: 280)
            }
        }
        .padding(NeoTheme.Spacing.xl)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
}

#Preview {
    NeoEmptyState(
        icon: "note.text",
        title: "No Notes Yet",
        message: "Tap the + button to create your first note.",
        actionTitle: "Create Note",
        action: {}
    )
    .background(NeoTheme.Colors.background)
}
