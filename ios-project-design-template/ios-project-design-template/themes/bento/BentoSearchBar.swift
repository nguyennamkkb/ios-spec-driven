import SwiftUI

struct BentoSearchBar: View {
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
        HStack(spacing: BentoTheme.Spacing.sm) {
            Image(systemName: "magnifyingglass")
                .font(.system(size: 18, weight: .bold))
                .foregroundColor(BentoTheme.Colors.textSecondary)

            TextField(placeholder, text: $text)
                .font(BentoTheme.Typography.body)
                .foregroundColor(BentoTheme.Colors.textPrimary)
                .tint(BentoTheme.Colors.accent)

            if !text.isEmpty {
                Button(action: { text = "" }) {
                    Image(systemName: "xmark")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                }
            }
        }
        .padding(BentoTheme.Spacing.md)
        .background(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .fill(BentoTheme.Colors.surface)
        )
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoSearchBar(text: .constant(""))
        BentoSearchBar(text: .constant("design patterns"))
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
