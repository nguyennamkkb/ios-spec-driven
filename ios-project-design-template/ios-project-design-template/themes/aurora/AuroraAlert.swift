import SwiftUI

enum AuroraAlertAction {
    case cancel(String)
    case confirm(String, destructive: Bool)
}

struct AuroraAlert: View {
    @Binding var isPresented: Bool
    let title: String
    let message: String?
    let actions: [AuroraAlertAction]
    let onAction: (String) -> Void

    init(
        isPresented: Binding<Bool>,
        title: String,
        message: String? = nil,
        actions: [AuroraAlertAction] = [.confirm("OK", destructive: false)],
        onAction: @escaping (String) -> Void = { _ in }
    ) {
        self._isPresented = isPresented
        self.title = title
        self.message = message
        self.actions = actions
        self.onAction = onAction
    }

    var body: some View {
        ZStack {
            if isPresented {
                AuroraTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture {
                        isPresented = false
                    }
                    .transition(.opacity)

                VStack(spacing: 0) {
                    Text(title.uppercased())
                        .font(AuroraTheme.Typography.heading)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                        .multilineTextAlignment(.center)
                        .padding(.top, AuroraTheme.Spacing.lg)
                        .padding(.horizontal, AuroraTheme.Spacing.lg)

                    if let message {
                        Text(message)
                            .font(AuroraTheme.Typography.body)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                            .multilineTextAlignment(.center)
                            .padding(.top, AuroraTheme.Spacing.sm)
                            .padding(.horizontal, AuroraTheme.Spacing.lg)
                    }

                    Divider()
                        .frame(height: 0)
                        .padding(.top, AuroraTheme.Spacing.md)

                    HStack(spacing: 0) {
                        ForEach(Array(actions.enumerated()), id: \.offset) { index, action in
                            alertButton(for: action)
                            if index < actions.count - 1 {
                                Rectangle()
                                    .fill(AuroraTheme.Colors.border.opacity(0.15))
                                    .frame(width: 1)
                                    .frame(maxHeight: .infinity)
                            }
                        }
                    }
                    .frame(height: 52)
                }
                .frame(maxWidth: 280)
                .background(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                        .fill(AuroraTheme.Colors.glassBackground)
                        .background(
                            RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                                .fill(.ultraThinMaterial)
                        )
                )
                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
                .overlay(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                )
                .shadow(color: AuroraDesignTokens.Shadow.card, radius: 16, x: 0, y: 4)
                .transition(.scale.combined(with: .opacity))
            }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .ignoresSafeArea()
        .animation(.interactiveSpring(), value: isPresented)
    }

    private func alertButton(for action: AuroraAlertAction) -> some View {
        let title: String
        let isDestructive: Bool
        switch action {
        case .cancel(let t):
            title = t
            isDestructive = false
        case .confirm(let t, let d):
            title = t
            isDestructive = d
        }

        return Button(action: {
            isPresented = false
            onAction(title)
        }) {
            Text(title.uppercased())
                .font(AuroraTheme.Typography.button)
                .foregroundColor(isDestructive ? AuroraTheme.Colors.destructive : AuroraTheme.Colors.textPrimary)
                .frame(maxWidth: .infinity, maxHeight: .infinity)
        }
        .buttonStyle(PlainButtonStyle())
    }
}

extension View {
    func neoAlert(
        isPresented: Binding<Bool>,
        title: String,
        message: String? = nil,
        actions: [AuroraAlertAction] = [.confirm("OK", destructive: false)],
        onAction: @escaping (String) -> Void = { _ in }
    ) -> some View {
        overlay(
            AuroraAlert(
                isPresented: isPresented,
                title: title,
                message: message,
                actions: actions,
                onAction: onAction
            )
        )
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var showAlert = false

        var body: some View {
            ZStack {
                AuroraTheme.Colors.background
                    .ignoresSafeArea()

                AuroraButton("Delete Note", icon: "trash") {
                    showAlert = true
                }
                .padding()

                AuroraAlert(
                    isPresented: $showAlert,
                    title: "Delete Note",
                    message: "This action cannot be undone. All content will be permanently removed.",
                    actions: [
                        .cancel("Cancel"),
                        .confirm("Delete", destructive: true),
                    ],
                    onAction: { action in
                        print(action)
                    }
                )
            }
        }
    }

    return PreviewContainer()
}
