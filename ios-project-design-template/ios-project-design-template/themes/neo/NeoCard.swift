import SwiftUI

struct NeoCard<Content: View>: View {
    let content: Content

    init(@ViewBuilder content: () -> Content) {
        self.content = content()
    }

    var body: some View {
        content
            .neoCard()
    }
}

#Preview {
    NeoCard {
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
            Text("Meeting Notes")
                .font(NeoTheme.Typography.heading)
            Text("Discuss Q3 roadmap and project timeline with the team.")
                .font(NeoTheme.Typography.body)
                .foregroundColor(NeoTheme.Colors.textSecondary)
            Text("TODAY AT 2:30 PM")
                .font(NeoTheme.Typography.caption)
                .foregroundColor(NeoTheme.Colors.textSecondary)
        }
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
