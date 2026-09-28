import SwiftUI

struct BentoEmptyState: View {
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
        VStack(spacing: BentoTheme.Spacing.lg) {
            Image(systemName: icon)
                .font(.system(size: 52, weight: .bold))
                .foregroundColor(BentoTheme.Colors.textSecondary)

            Text(title.uppercased())
                .font(BentoTheme.Typography.title)
                .foregroundColor(BentoTheme.Colors.textPrimary)
                .multilineTextAlignment(.center)

            if let message {
                Text(message)
                    .font(BentoTheme.Typography.body)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                    .multilineTextAlignment(.center)
            }

            if let actionTitle, let action {
                BentoButton(actionTitle, variant: .secondary, action: action)
                    .frame(maxWidth: 280)
            }
        }
        .padding(BentoTheme.Spacing.xl)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
}

#Preview {
    BentoEmptyState(
        icon: "note.text",
        title: "No Notes Yet",
        message: "Tap the + button to create your first note.",
        actionTitle: "Create Note",
        action: {}
    )
    .background(BentoTheme.Colors.background)
}
