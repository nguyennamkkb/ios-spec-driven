import SwiftUI

struct EmojiPicker: View {
    @Binding var selectedMood: Int?

    private let emojis: [(level: Int, emoji: String, label: String)] = [
        (1, "😭", "Rất tệ"),
        (2, "😢", "Buồn"),
        (3, "😐", "Bình thường"),
        (4, "😊", "Vui"),
        (5, "😍", "Rất vui")
    ]

    var body: some View {
        HStack(spacing: AppTokens.Spacing.md) {
            ForEach(emojis, id: \.level) { item in
                let isSelected = selectedMood == item.level
                VStack(spacing: 6) {
                    ZStack {
                        if isSelected {
                            Circle()
                                .fill(Color.appMoodSoft(item.level))
                                .frame(width: 64, height: 64)
                        }

                        Text(item.emoji)
                            .font(.system(size: 36))
                    }
                    .frame(width: 64, height: 64)
                    .scaleEffect(isSelected ? 1.1 : 1.0)
                    .animation(AppTokens.Animation.spring, value: selectedMood)
                    .onTapGesture {
                        selectedMood = item.level
                        UIImpactFeedbackGenerator(style: .medium).impactOccurred()
                    }

                    Text(item.label)
                        .font(AppTokens.Font.caption2(.medium))
                        .foregroundColor(isSelected ? Color.appMood(item.level) : Color.appTextTertiary)
                }
            }
        }
        .padding(.vertical, AppTokens.Spacing.sm)
    }
}

#Preview {
    EmojiPicker(selectedMood: .constant(3))
        .padding()
}
