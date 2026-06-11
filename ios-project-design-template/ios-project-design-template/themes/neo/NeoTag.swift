import SwiftUI

struct NeoTag: View {
    let text: String
    let isSelected: Bool
    let action: () -> Void

    init(
        _ text: String,
        isSelected: Bool = false,
        action: @escaping () -> Void = {}
    ) {
        self.text = text
        self.isSelected = isSelected
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            Text(text.uppercased())
                .font(NeoTheme.Typography.caption)
                .foregroundColor(isSelected ? NeoTheme.Colors.surface : NeoTheme.Colors.textPrimary)
                .lineLimit(1)
                .padding(.horizontal, NeoTheme.Spacing.md)
                .padding(.vertical, NeoTheme.Spacing.sm)
                .background(
                    RoundedRectangle(cornerRadius: 6)
                        .fill(isSelected ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.surface)
                )
                .overlay(
                    RoundedRectangle(cornerRadius: 6)
                        .stroke(NeoTheme.Colors.border, lineWidth: 2)
                )
        }
    }
}

#Preview {
    HStack(spacing: NeoTheme.Spacing.sm) {
        NeoTag("Work", isSelected: true)
        NeoTag("Personal")
        NeoTag("Ideas")
        NeoTag("Urgent")
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
