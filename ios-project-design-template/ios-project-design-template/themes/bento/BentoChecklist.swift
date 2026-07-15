import SwiftUI

struct BentoChecklistItem: Identifiable {
    let id: UUID
    var text: String
    var isChecked: Bool

    init(text: String, isChecked: Bool = false) {
        self.id = UUID()
        self.text = text
        self.isChecked = isChecked
    }
}

struct BentoChecklist: View {
    @Binding var items: [BentoChecklistItem]

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array($items.enumerated()), id: \.element.id) { index, $item in
                BentoChecklistRow(item: $item)
                if index < items.count - 1 {
                    BentoDivider()
                        .padding(.leading, 44)
                }
            }
        }
        .background(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .fill(BentoTheme.Colors.surface)
        )
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

struct BentoChecklistRow: View {
    @Binding var item: BentoChecklistItem

    var body: some View {
        Button(action: { item.isChecked.toggle() }) {
            HStack(spacing: BentoTheme.Spacing.md) {
                Image(systemName: item.isChecked ? "checkmark.square.fill" : "square")
                    .font(.system(size: 22, weight: .bold))
                    .foregroundColor(item.isChecked ? BentoTheme.Colors.accent : BentoTheme.Colors.muted)

                Text(item.text)
                    .font(BentoTheme.Typography.body)
                    .foregroundColor(item.isChecked ? BentoTheme.Colors.textSecondary : BentoTheme.Colors.textPrimary)
                    .strikethrough(item.isChecked)

                Spacer()
            }
            .padding(.vertical, BentoTheme.Spacing.sm)
            .padding(.horizontal, BentoTheme.Spacing.md)
            .contentShape(Rectangle())
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    BentoChecklist(items: .constant([
        BentoChecklistItem(text: "Buy groceries", isChecked: true),
        BentoChecklistItem(text: "Finish project report"),
        BentoChecklistItem(text: "Call dentist for appointment"),
        BentoChecklistItem(text: "Read SwiftUI documentation"),
    ]))
    .padding()
    .background(BentoTheme.Colors.background)
}
