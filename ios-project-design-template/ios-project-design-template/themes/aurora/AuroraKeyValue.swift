import SwiftUI

struct AuroraKeyValue: View {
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
        HStack(spacing: AuroraTheme.Spacing.sm) {
            Text(key.uppercased())
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textSecondary)
                .frame(width: 100, alignment: .leading)

            Spacer()

            Text(value)
                .font(AuroraTheme.Typography.body)
                .foregroundColor(valueColor ?? AuroraTheme.Colors.textPrimary)
                .multilineTextAlignment(.trailing)
        }
        .padding(.vertical, AuroraTheme.Spacing.xs)
    }
}

struct AuroraKeyValueList: View {
    let items: [(key: String, value: String, valueColor: Color?)]

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array(items.enumerated()), id: \.offset) { index, item in
                AuroraKeyValue(key: item.key, value: item.value, valueColor: item.valueColor)
                    .padding(.horizontal, AuroraTheme.Spacing.md)
                    .padding(.vertical, AuroraTheme.Spacing.xs)

                if index < items.count - 1 {
                    AuroraDivider()
                        .padding(.leading, AuroraTheme.Spacing.md)
                }
            }
        }
        .padding(.vertical, AuroraTheme.Spacing.sm)
        .auroraCard()
    }
}

#Preview {
    AuroraKeyValueList(items: [
        ("Created", "Today at 2:30 PM", nil),
        ("Category", "Work", AuroraTheme.Colors.accent),
        ("Tags", "urgent, design", nil),
        ("Size", "2.4 MB", AuroraTheme.Colors.textSecondary),
    ])
    .padding()
    .background(AuroraTheme.Colors.background)
}
