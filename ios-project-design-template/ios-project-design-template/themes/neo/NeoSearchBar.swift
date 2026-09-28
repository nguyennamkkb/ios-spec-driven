import SwiftUI

struct NeoSearchBar: View {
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
        HStack(spacing: NeoTheme.Spacing.sm) {
            Image(systemName: "magnifyingglass")
                .font(.system(size: 18, weight: .bold))
                .foregroundColor(NeoTheme.Colors.textSecondary)

            TextField(placeholder, text: $text)
                .font(NeoTheme.Typography.body)
                .foregroundColor(NeoTheme.Colors.textPrimary)
                .tint(NeoTheme.Colors.accent)

            if !text.isEmpty {
                Button(action: { text = "" }) {
                    Image(systemName: "xmark")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                }
            }
        }
        .padding(NeoTheme.Spacing.md)
        .background(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .fill(NeoTheme.Colors.surface)
        )
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoSearchBar(text: .constant(""))
        NeoSearchBar(text: .constant("design patterns"))
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
