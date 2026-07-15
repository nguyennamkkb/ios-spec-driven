import SwiftUI

struct NeoChecklistItem: Identifiable {
    let id: UUID
    var text: String
    var isChecked: Bool

    init(text: String, isChecked: Bool = false) {
        self.id = UUID()
        self.text = text
        self.isChecked = isChecked
    }
}

struct NeoChecklist: View {
    @Binding var items: [NeoChecklistItem]

    var body: some View {
        VStack(spacing: 0) {
            ForEach(Array($items.enumerated()), id: \.element.id) { index, $item in
                NeoChecklistRow(item: $item)
                if index < items.count - 1 {
                    NeoDivider()
                        .padding(.leading, 44)
                }
            }
        }
        .background(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .fill(NeoTheme.Colors.surface)
        )
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
    }
}

struct NeoChecklistRow: View {
    @Binding var item: NeoChecklistItem

    var body: some View {
        Button(action: { item.isChecked.toggle() }) {
            HStack(spacing: NeoTheme.Spacing.md) {
                Image(systemName: item.isChecked ? "checkmark.square.fill" : "square")
                    .font(.system(size: 22, weight: .bold))
                    .foregroundColor(item.isChecked ? NeoTheme.Colors.accent : NeoTheme.Colors.muted)

                Text(item.text)
                    .font(NeoTheme.Typography.body)
                    .foregroundColor(item.isChecked ? NeoTheme.Colors.textSecondary : NeoTheme.Colors.textPrimary)
                    .strikethrough(item.isChecked)

                Spacer()
            }
            .padding(.vertical, NeoTheme.Spacing.sm)
            .padding(.horizontal, NeoTheme.Spacing.md)
            .contentShape(Rectangle())
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    NeoChecklist(items: .constant([
        NeoChecklistItem(text: "Buy groceries", isChecked: true),
        NeoChecklistItem(text: "Finish project report"),
        NeoChecklistItem(text: "Call dentist for appointment"),
        NeoChecklistItem(text: "Read SwiftUI documentation"),
    ]))
    .padding()
    .background(NeoTheme.Colors.background)
}
