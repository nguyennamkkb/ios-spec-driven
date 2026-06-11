import SwiftUI

struct AuroraTextField: View {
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
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.xs) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            TextField(placeholder, text: $text, axis: axis)
                .font(AuroraTheme.Typography.body)
                .foregroundColor(AuroraTheme.Colors.textPrimary)
                .tint(AuroraTheme.Colors.accent)
                .padding(AuroraTheme.Spacing.md)
                .background(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                        .fill(AuroraTheme.Colors.glassBackground)
                        .background(
                            RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                                .fill(.ultraThinMaterial)
                        )
                )
                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
                .overlay(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                )
        }
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.lg) {
        AuroraTextField(
            "Title",
            text: .constant("My Meeting Notes"),
            placeholder: "Enter title"
        )
        AuroraTextField(
            "Content",
            text: .constant(""),
            placeholder: "Start writing...",
            axis: .vertical
        )
        AuroraTextField(
            text: .constant(""),
            placeholder: "Search notes..."
        )
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
