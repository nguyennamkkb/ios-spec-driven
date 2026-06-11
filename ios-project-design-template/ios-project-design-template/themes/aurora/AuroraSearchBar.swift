import SwiftUI

struct AuroraSearchBar: View {
    @Binding var text: String
    let placeholder: String

    init(
        text: Binding<String>,
        placeholder: String = "Search notes..."
    ) {
        self._text = text
        self.placeholder = placeholder
    }

    var body: some View {
        HStack(spacing: AuroraTheme.Spacing.sm) {
            Image(systemName: "magnifyingglass")
                .font(.system(size: 18, weight: .bold))
                .foregroundColor(AuroraTheme.Colors.textSecondary)

            TextField(placeholder, text: $text)
                .font(AuroraTheme.Typography.body)
                .foregroundColor(AuroraTheme.Colors.textPrimary)
                .tint(AuroraTheme.Colors.accent)

            if !text.isEmpty {
                Button(action: { text = "" }) {
                    Image(systemName: "xmark")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                }
            }
        }
        .padding(AuroraTheme.Spacing.md)
        .auroraCard()
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraSearchBar(text: .constant(""))
        AuroraSearchBar(text: .constant("design patterns"))
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
