import SwiftUI

struct BentoSegment: View {
    let options: [String]
    @Binding var selection: String

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(options.enumerated()), id: \.element) { index, option in
                Button(action: { selection = option }) {
                    Text(option.uppercased())
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(selection == option ? BentoTheme.Colors.surface : BentoTheme.Colors.textPrimary)
                        .frame(maxWidth: .infinity)
                        .frame(height: 40)
                        .background(selection == option ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.surface)
                }
                if index < options.count - 1 {
                    Rectangle()
                        .fill(BentoTheme.Colors.border)
                        .frame(width: BentoTheme.Border.width)
                }
            }
        }
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoSegment(options: ["All", "Favorites", "Trash"], selection: .constant("All"))
        BentoSegment(options: ["Today", "This Week", "Archived"], selection: .constant("This Week"))
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
