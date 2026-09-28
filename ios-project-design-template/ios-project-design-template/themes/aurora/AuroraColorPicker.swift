import SwiftUI

struct AuroraColorPicker: View {
    let title: String?
    @Binding var selectedColor: String
    let colors: [(name: String, color: Color)]

    init(
        _ title: String? = nil,
        selectedColor: Binding<String>,
        colors: [(name: String, color: Color)] = AuroraColorPicker.defaultColors
    ) {
        self.title = title
        self._selectedColor = selectedColor
        self.colors = colors
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            HStack(spacing: AuroraTheme.Spacing.sm) {
                ForEach(colors, id: \.name) { item in
                    Button(action: { selectedColor = item.name }) {
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                            .fill(item.color)
                            .frame(width: 40, height: 40)
                            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                            .overlay(
                                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                    .stroke(selectedColor == item.name ? AuroraTheme.Colors.glassBorder : Color.clear, lineWidth: 3)
                            )
                            .overlay(
                                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                            )
                    }
                }
                Spacer()
            }
        }
    }

    static let defaultColors: [(name: String, color: Color)] = [
        ("default", Color(hex: "#7C3AED")),
        ("red", Color(hex: "#EF4444")),
        ("orange", Color(hex: "#F97316")),
        ("yellow", Color(hex: "#EAB308")),
        ("green", Color(hex: "#22C55E")),
        ("blue", Color(hex: "#3B82F6")),
        ("pink", Color(hex: "#EC4899")),
    ]
}

#Preview {
    AuroraColorPicker("Folder Color", selectedColor: .constant("default"))
        .padding()
        .background(AuroraTheme.Colors.background)
}
