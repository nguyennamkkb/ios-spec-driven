import SwiftUI

struct AuroraTag: View {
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
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(isSelected ? AuroraTheme.Colors.surface : AuroraTheme.Colors.textPrimary)
                .lineLimit(1)
                .padding(.horizontal, AuroraTheme.Spacing.md)
                .padding(.vertical, AuroraTheme.Spacing.sm)
                .background(
                    RoundedRectangle(cornerRadius: 6)
                        .fill(isSelected ?
                            LinearGradient(colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd], startPoint: .topLeading, endPoint: .bottomTrailing) :
                            LinearGradient(colors: [AuroraTheme.Colors.glassBackground, AuroraTheme.Colors.glassBackground], startPoint: .topLeading, endPoint: .bottomTrailing))
                )
                .overlay(
                    RoundedRectangle(cornerRadius: 6)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
                )
        }
    }
}

#Preview {
    HStack(spacing: AuroraTheme.Spacing.sm) {
        AuroraTag("Work", isSelected: true)
        AuroraTag("Personal")
        AuroraTag("Ideas")
        AuroraTag("Urgent")
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
