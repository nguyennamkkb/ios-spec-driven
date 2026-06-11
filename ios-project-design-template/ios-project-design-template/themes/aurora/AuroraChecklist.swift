import SwiftUI

struct AuroraChecklistItem: Identifiable {
    let id: UUID
    var text: String
    var isChecked: Bool

    init(text: String, isChecked: Bool = false) {
        self.id = UUID()
        self.text = text
        self.isChecked = isChecked
    }
}

struct AuroraChecklist: View {
    @Binding var items: [AuroraChecklistItem]

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array($items.enumerated()), id: \.element.id) { index, $item in
                AuroraChecklistRow(item: $item)
                if index < items.count - 1 {
                    AuroraDivider()
                        .padding(.leading, 44)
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

struct AuroraChecklistRow: View {
    @Binding var item: AuroraChecklistItem

    var body: some View {
        Button(action: { item.isChecked.toggle() }) {
            HStack(spacing: AuroraTheme.Spacing.md) {
                Image(systemName: item.isChecked ? "checkmark.square.fill" : "square")
                    .font(.system(size: 22, weight: .bold))
                    .foregroundColor(item.isChecked ? AuroraTheme.Colors.accent : AuroraTheme.Colors.muted)

                Text(item.text)
                    .font(AuroraTheme.Typography.body)
                    .foregroundColor(item.isChecked ? AuroraTheme.Colors.textSecondary : AuroraTheme.Colors.textPrimary)
                    .strikethrough(item.isChecked)

                Spacer()
            }
            .padding(.vertical, AuroraTheme.Spacing.sm)
            .padding(.horizontal, AuroraTheme.Spacing.md)
            .contentShape(Rectangle())
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    AuroraChecklist(items: .constant([
        AuroraChecklistItem(text: "Buy groceries", isChecked: true),
        AuroraChecklistItem(text: "Finish project report"),
        AuroraChecklistItem(text: "Call dentist for appointment"),
        AuroraChecklistItem(text: "Read SwiftUI documentation"),
    ]))
    .padding()
    .background(AuroraTheme.Colors.background)
}
