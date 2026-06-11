import SwiftUI

struct AuroraSegment: View {
    let options: [String]
    @Binding var selection: String

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(options.enumerated()), id: \.element) { index, option in
                Button(action: { selection = option }) {
                    Text(option.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(selection == option ? .white : AuroraTheme.Colors.textPrimary)
                        .frame(maxWidth: .infinity)
                        .frame(height: 40)
                        .background(selection == option ? AuroraTheme.Colors.textPrimary : .clear)
                }
                if index < options.count - 1 {
                    Rectangle()
                        .fill(AuroraTheme.Colors.border)
                        .frame(width: AuroraTheme.Border.width)
                }
            }
        }
        .background(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .fill(AuroraTheme.Colors.glassBackground)
                .background(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                        .fill(.ultraThinMaterial)
                )
        )
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraSegment(options: ["All", "Favorites", "Trash"], selection: .constant("All"))
        AuroraSegment(options: ["Today", "This Week", "Archived"], selection: .constant("This Week"))
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
