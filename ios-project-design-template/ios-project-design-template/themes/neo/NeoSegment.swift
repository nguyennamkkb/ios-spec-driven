import SwiftUI

struct NeoSegment: View {
    let options: [String]
    @Binding var selection: String

    var body: some View {
        HStack(spacing: 0) {
            ForEach(Array(options.enumerated()), id: \.element) { index, option in
                Button(action: { selection = option }) {
                    Text(option.uppercased())
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(selection == option ? NeoTheme.Colors.surface : NeoTheme.Colors.textPrimary)
                        .frame(maxWidth: .infinity)
                        .frame(height: 40)
                        .background(selection == option ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.surface)
                }
                if index < options.count - 1 {
                    Rectangle()
                        .fill(NeoTheme.Colors.border)
                        .frame(width: NeoTheme.Border.width)
                }
            }
        }
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoSegment(options: ["All", "Favorites", "Trash"], selection: .constant("All"))
        NeoSegment(options: ["Today", "This Week", "Archived"], selection: .constant("This Week"))
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
