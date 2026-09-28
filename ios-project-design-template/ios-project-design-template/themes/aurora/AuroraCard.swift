import SwiftUI

struct AuroraCard<Content: View>: View {
    let content: Content

    init(@ViewBuilder content: () -> Content) {
        self.content = content()
    }

    var body: some View {
        content
            .auroraCard()
    }
}

#Preview {
    AuroraCard {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            Text("Meeting Notes")
                .font(AuroraTheme.Typography.heading)
            Text("Discuss Q3 roadmap and project timeline with the team.")
                .font(AuroraTheme.Typography.body)
                .foregroundColor(AuroraTheme.Colors.textSecondary)
            Text("TODAY AT 2:30 PM")
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textSecondary)
        }
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
