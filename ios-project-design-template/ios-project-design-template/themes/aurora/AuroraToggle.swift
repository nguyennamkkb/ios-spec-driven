import SwiftUI

struct AuroraToggle: View {
    @Binding var isOn: Bool
    let title: String

    var body: some View {
        Button(action: {
            withAnimation(.interactiveSpring()) { isOn.toggle() }
        }) {
            HStack(spacing: AuroraTheme.Spacing.sm) {
                Text(title)
                    .font(AuroraTheme.Typography.body)
                    .foregroundColor(AuroraTheme.Colors.textPrimary)

                Spacer()

                RoundedRectangle(cornerRadius: 14)
                    .fill(isOn ?
                        LinearGradient(colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd], startPoint: .topLeading, endPoint: .bottomTrailing) :
                        LinearGradient(colors: [AuroraTheme.Colors.glassBackground, AuroraTheme.Colors.glassBackground], startPoint: .topLeading, endPoint: .bottomTrailing))
                    .frame(width: 48, height: 28)
                    .background(Capsule().fill(.ultraThinMaterial))
                    .overlay(
                        RoundedRectangle(cornerRadius: 14)
                            .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                    )
                    .overlay(alignment: isOn ? .trailing : .leading) {
                        Circle()
                            .fill(isOn ? AuroraTheme.Colors.surface : AuroraTheme.Colors.textPrimary)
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
            AuroraCard {
                VStack(spacing: AuroraTheme.Spacing.md) {
                    AuroraToggle(isOn: $notifications, title: "Push Notifications")
                    AuroraToggle(isOn: $darkMode, title: "Dark Mode")
                }
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
