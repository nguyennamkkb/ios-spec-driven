import SwiftUI

struct NeoTextField: View {
    let title: String?
    @Binding var text: String
    let placeholder: String
    let axis: Axis

    init(
        _ title: String? = nil,
        text: Binding<String>,
        placeholder: String = "",
        axis: Axis = .horizontal
    ) {
        self.title = title
        self._text = text
        self.placeholder = placeholder
        self.axis = axis
    }

    var body: some View {
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.xs) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            TextField(placeholder, text: $text, axis: axis)
                .font(NeoTheme.Typography.body)
                .foregroundColor(NeoTheme.Colors.textPrimary)
                .tint(NeoTheme.Colors.accent)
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
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.lg) {
        NeoTextField(
            "Title",
            text: .constant("My Meeting Notes"),
            placeholder: "Enter title"
        )
        NeoTextField(
            "Content",
            text: .constant(""),
            placeholder: "Start writing...",
            axis: .vertical
        )
        NeoTextField(
            text: .constant(""),
            placeholder: "Search notes..."
        )
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
