import SwiftUI

struct NeoKeyValue: View {
    let key: String
    let value: String
    let valueColor: Color?

    init(
        key: String,
        value: String,
        valueColor: Color? = nil
    ) {
        self.key = key
        self.value = value
        self.valueColor = valueColor
    }

    var body: some View {
        HStack(spacing: NeoTheme.Spacing.sm) {
            Text(key.uppercased())
                .font(NeoTheme.Typography.caption)
                .foregroundColor(NeoTheme.Colors.textSecondary)
                .frame(width: 100, alignment: .leading)

            Spacer()

            Text(value)
                .font(NeoTheme.Typography.body)
                .foregroundColor(valueColor ?? NeoTheme.Colors.textPrimary)
                .multilineTextAlignment(.trailing)
        }
        .padding(.vertical, NeoTheme.Spacing.xs)
    }
}

struct NeoKeyValueList: View {
    let items: [(key: String, value: String, valueColor: Color?)]

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array(items.enumerated()), id: \.offset) { index, item in
                NeoKeyValue(key: item.key, value: item.value, valueColor: item.valueColor)
                    .padding(.horizontal, NeoTheme.Spacing.md)
                    .padding(.vertical, NeoTheme.Spacing.xs)

                if index < items.count - 1 {
                    NeoDivider()
                        .padding(.leading, NeoTheme.Spacing.md)
                }
            }
        }
        .padding(.vertical, NeoTheme.Spacing.sm)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
    }
}

#Preview {
    NeoKeyValueList(items: [
        ("Created", "Today at 2:30 PM", nil),
        ("Category", "Work", NeoTheme.Colors.accent),
        ("Tags", "urgent, design", nil),
        ("Size", "2.4 MB", NeoTheme.Colors.textSecondary),
    ])
    .padding()
    .background(NeoTheme.Colors.background)
}
