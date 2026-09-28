import SwiftUI

struct NeoColorPicker: View {
    let title: String?
    @Binding var selectedColor: String
    let colors: [(name: String, color: Color)]

    init(
        _ title: String? = nil,
        selectedColor: Binding<String>,
        colors: [(name: String, color: Color)] = NeoColorPicker.defaultColors
    ) {
        self.title = title
        self._selectedColor = selectedColor
        self.colors = colors
    }

    var body: some View {
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            HStack(spacing: NeoTheme.Spacing.sm) {
                ForEach(colors, id: \.name) { item in
                    Button(action: { selectedColor = item.name }) {
                        RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                            .fill(item.color)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                    .stroke(selectedColor == item.name ? NeoTheme.Colors.border : Color.clear, lineWidth: 3)
                            )
                            .overlay(
                                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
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
    NeoColorPicker("Folder Color", selectedColor: .constant("default"))
        .padding()
        .background(NeoTheme.Colors.background)
}
