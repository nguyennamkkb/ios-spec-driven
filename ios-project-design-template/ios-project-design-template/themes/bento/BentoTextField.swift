import SwiftUI

struct BentoTextField: View {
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
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.xs) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            TextField(placeholder, text: $text, axis: axis)
                .font(BentoTheme.Typography.body)
                .foregroundColor(BentoTheme.Colors.textPrimary)
                .tint(BentoTheme.Colors.accent)
                .padding(BentoTheme.Spacing.md)
                .background(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .fill(BentoTheme.Colors.surface)
                )
                .overlay(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
        }
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.lg) {
        BentoTextField(
            "Title",
            text: .constant("My Meeting Notes"),
            placeholder: "Enter title"
        )
        BentoTextField(
            "Content",
            text: .constant(""),
            placeholder: "Start writing...",
            axis: .vertical
        )
        BentoTextField(
            text: .constant(""),
            placeholder: "Search notes..."
        )
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
