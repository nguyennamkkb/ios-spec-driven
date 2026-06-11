import SwiftUI

struct NeoToggle: View {
    @Binding var isOn: Bool
    let title: String

    var body: some View {
        Button(action: {
            withAnimation(.interactiveSpring()) { isOn.toggle() }
        }) {
            HStack(spacing: NeoTheme.Spacing.sm) {
                Text(title)
                    .font(NeoTheme.Typography.body)
                    .foregroundColor(NeoTheme.Colors.textPrimary)

                Spacer()

                RoundedRectangle(cornerRadius: 14)
                    .fill(isOn ? NeoTheme.Colors.accent : NeoTheme.Colors.surface)
                    .frame(width: 48, height: 28)
                    .overlay(
                        RoundedRectangle(cornerRadius: 14)
                            .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                    )
                    .overlay(alignment: isOn ? .trailing : .leading) {
                        Circle()
                            .fill(isOn ? NeoTheme.Colors.surface : NeoTheme.Colors.textPrimary)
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
            NeoCard {
                VStack(spacing: NeoTheme.Spacing.md) {
                    NeoToggle(isOn: $notifications, title: "Push Notifications")
                    NeoToggle(isOn: $darkMode, title: "Dark Mode")
                }
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
