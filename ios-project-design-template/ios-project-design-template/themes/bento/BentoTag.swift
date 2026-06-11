import SwiftUI

struct BentoTag: View {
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
                .font(BentoTheme.Typography.caption)
                .foregroundColor(isSelected ? BentoTheme.Colors.surface : BentoTheme.Colors.textPrimary)
                .lineLimit(1)
                .padding(.horizontal, BentoTheme.Spacing.md)
                .padding(.vertical, BentoTheme.Spacing.sm)
                .background(
                    RoundedRectangle(cornerRadius: 6)
                        .fill(isSelected ? BentoTheme.Colors.accent : BentoTheme.Colors.surface)
                )
                .overlay(
                    RoundedRectangle(cornerRadius: 6)
                        .stroke(BentoTheme.Colors.border, lineWidth: 2)
                )
        }
    }
}

#Preview {
    HStack(spacing: BentoTheme.Spacing.sm) {
        BentoTag("Work", isSelected: true)
        BentoTag("Personal")
        BentoTag("Ideas")
        BentoTag("Urgent")
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
