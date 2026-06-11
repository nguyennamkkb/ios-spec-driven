import SwiftUI

struct BentoCard<Content: View>: View {
    let content: Content

    init(@ViewBuilder content: () -> Content) {
        self.content = content()
    }

    var body: some View {
        content
            .bentoCard()
    }
}

#Preview {
    BentoCard {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
            Text("Meeting Notes")
                .font(BentoTheme.Typography.heading)
            Text("Discuss Q3 roadmap and project timeline with the team.")
                .font(BentoTheme.Typography.body)
                .foregroundColor(BentoTheme.Colors.textSecondary)
            Text("TODAY AT 2:30 PM")
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textSecondary)
        }
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
