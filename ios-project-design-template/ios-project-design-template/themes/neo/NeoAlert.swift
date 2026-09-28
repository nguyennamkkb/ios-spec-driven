import SwiftUI

enum NeoAlertAction {
    case cancel(String)
    case confirm(String, destructive: Bool)
}

struct NeoAlert: View {
    @Binding var isPresented: Bool
    let title: String
    let message: String?
    let actions: [NeoAlertAction]
    let onAction: (String) -> Void

    init(
        isPresented: Binding<Bool>,
        title: String,
        message: String? = nil,
        actions: [NeoAlertAction] = [.confirm("OK", destructive: false)],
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
                Color.black.opacity(0.25)
                    .ignoresSafeArea()
                    .onTapGesture {
                        isPresented = false
                    }
                    .transition(.opacity)

                VStack(spacing: 0) {
                    Text(title.uppercased())
                        .font(NeoTheme.Typography.heading)
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                        .multilineTextAlignment(.center)
                        .padding(.top, NeoTheme.Spacing.lg)
                        .padding(.horizontal, NeoTheme.Spacing.lg)

                    if let message {
                        Text(message)
                            .font(NeoTheme.Typography.body)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                            .multilineTextAlignment(.center)
                            .padding(.top, NeoTheme.Spacing.sm)
                            .padding(.horizontal, NeoTheme.Spacing.lg)
                    }

                    Divider()
                        .frame(height: 0)
                        .padding(.top, NeoTheme.Spacing.md)

                    HStack(spacing: 0) {
                        ForEach(Array(actions.enumerated()), id: \.offset) { index, action in
                            alertButton(for: action)
                            if index < actions.count - 1 {
                                Rectangle()
                                    .fill(NeoTheme.Colors.border.opacity(0.15))
                                    .frame(width: 1)
                                    .frame(maxHeight: .infinity)
                            }
                        }
                    }
                    .frame(height: 52)
                }
                .frame(maxWidth: 280)
                .background(NeoTheme.Colors.surface)
                .overlay(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                )
                .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
                .transition(.scale.combined(with: .opacity))
            }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .ignoresSafeArea()
        .animation(.interactiveSpring(), value: isPresented)
    }

    private func alertButton(for action: NeoAlertAction) -> some View {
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
                .font(NeoTheme.Typography.button)
                .foregroundColor(isDestructive ? NeoTheme.Colors.destructive : NeoTheme.Colors.textPrimary)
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
        actions: [NeoAlertAction] = [.confirm("OK", destructive: false)],
        onAction: @escaping (String) -> Void = { _ in }
    ) -> some View {
        overlay(
            NeoAlert(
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
                NeoTheme.Colors.background
                    .ignoresSafeArea()

                NeoButton("Delete Note", variant: .primary, icon: "trash") {
                    showAlert = true
                }
                .padding()

                NeoAlert(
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
