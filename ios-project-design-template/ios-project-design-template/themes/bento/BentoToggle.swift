import SwiftUI

struct BentoToggle: View {
    @Binding var isOn: Bool
    let title: String

    var body: some View {
        Button(action: {
            withAnimation(.interactiveSpring()) { isOn.toggle() }
        }) {
            HStack(spacing: BentoTheme.Spacing.sm) {
                Text(title)
                    .font(BentoTheme.Typography.body)
                    .foregroundColor(BentoTheme.Colors.textPrimary)

                Spacer()

                RoundedRectangle(cornerRadius: 14)
                    .fill(isOn ? BentoTheme.Colors.accent : BentoTheme.Colors.surface)
                    .frame(width: 48, height: 28)
                    .overlay(
                        RoundedRectangle(cornerRadius: 14)
                            .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                    )
                    .overlay(alignment: isOn ? .trailing : .leading) {
                        Circle()
                            .fill(isOn ? BentoTheme.Colors.surface : BentoTheme.Colors.textPrimary)
                            .frame(width: 22, height: 22)
                            .padding(3)
                    }
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var notifications = true
        @State private var darkMode = false

        var body: some View {
            BentoCard {
                VStack(spacing: BentoTheme.Spacing.md) {
                    BentoToggle(isOn: $notifications, title: "Push Notifications")
                    BentoToggle(isOn: $darkMode, title: "Dark Mode")
                }
            }
            .padding()
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
