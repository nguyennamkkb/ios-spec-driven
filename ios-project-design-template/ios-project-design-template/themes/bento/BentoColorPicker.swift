import SwiftUI

struct BentoColorPicker: View {
    let title: String?
    @Binding var selectedColor: String
    let colors: [(name: String, color: Color)]

    init(
        _ title: String? = nil,
        selectedColor: Binding<String>,
        colors: [(name: String, color: Color)] = BentoColorPicker.defaultColors
    ) {
        self.title = title
        self._selectedColor = selectedColor
        self.colors = colors
    }

    var body: some View {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            HStack(spacing: BentoTheme.Spacing.sm) {
                ForEach(colors, id: \.name) { item in
                    Button(action: { selectedColor = item.name }) {
                        RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                            .fill(item.color)
                            .frame(width: 40, height: 40)
                            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
                            .overlay(
                                RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                                    .stroke(selectedColor == item.name ? BentoTheme.Colors.border : Color.clear, lineWidth: 3)
                            )
                            .overlay(
                                RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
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
    BentoColorPicker("Folder Color", selectedColor: .constant("default"))
        .padding()
        .background(BentoTheme.Colors.background)
}
