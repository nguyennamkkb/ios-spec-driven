import SwiftUI

struct BentoKeyValue: View {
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
        HStack(spacing: BentoTheme.Spacing.sm) {
            Text(key.uppercased())
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textSecondary)
                .frame(width: 100, alignment: .leading)

            Spacer()

            Text(value)
                .font(BentoTheme.Typography.body)
                .foregroundColor(valueColor ?? BentoTheme.Colors.textPrimary)
                .multilineTextAlignment(.trailing)
        }
        .padding(.vertical, BentoTheme.Spacing.xs)
    }
}

struct BentoKeyValueList: View {
    let items: [(key: String, value: String, valueColor: Color?)]

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array(items.enumerated()), id: \.offset) { index, item in
                BentoKeyValue(key: item.key, value: item.value, valueColor: item.valueColor)
                    .padding(.horizontal, BentoTheme.Spacing.md)
                    .padding(.vertical, BentoTheme.Spacing.xs)

                if index < items.count - 1 {
                    BentoDivider()
                        .padding(.leading, BentoTheme.Spacing.md)
                }
            }
        }
        .padding(.vertical, BentoTheme.Spacing.sm)
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    BentoKeyValueList(items: [
        ("Created", "Today at 2:30 PM", nil),
        ("Category", "Work", BentoTheme.Colors.accent),
        ("Tags", "urgent, design", nil),
        ("Size", "2.4 MB", BentoTheme.Colors.textSecondary),
    ])
    .padding()
    .background(BentoTheme.Colors.background)
}
