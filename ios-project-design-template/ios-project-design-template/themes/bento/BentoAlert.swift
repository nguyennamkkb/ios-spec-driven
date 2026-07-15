import SwiftUI

enum BentoAlertAction {
    case cancel(String)
    case confirm(String, destructive: Bool)
}

struct BentoAlert: View {
    @Binding var isPresented: Bool
    let title: String
    let message: String?
    let actions: [BentoAlertAction]
    let onAction: (String) -> Void

    init(
        isPresented: Binding<Bool>,
        title: String,
        message: String? = nil,
        actions: [BentoAlertAction] = [.confirm("OK", destructive: false)],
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
                BentoTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture {
                        isPresented = false
                    }
                    .transition(.opacity)

                VStack(spacing: 0) {
                    Text(title.uppercased())
                        .font(BentoTheme.Typography.heading)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                        .multilineTextAlignment(.center)
                        .padding(.top, BentoTheme.Spacing.lg)
                        .padding(.horizontal, BentoTheme.Spacing.lg)

                    if let message {
                        Text(message)
                            .font(BentoTheme.Typography.body)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                            .multilineTextAlignment(.center)
                            .padding(.top, BentoTheme.Spacing.sm)
                            .padding(.horizontal, BentoTheme.Spacing.lg)
                    }

                    Divider()
                        .frame(height: 0)
                        .padding(.top, BentoTheme.Spacing.md)

                    HStack(spacing: 0) {
                        ForEach(Array(actions.enumerated()), id: \.offset) { index, action in
                            alertButton(for: action)
                            if index < actions.count - 1 {
                                Rectangle()
                                    .fill(BentoTheme.Colors.border.opacity(0.15))
                                    .frame(width: 1)
                                    .frame(maxHeight: .infinity)
                            }
                        }
                    }
                    .frame(height: 52)
                }
                .frame(maxWidth: 280)
                .background(BentoTheme.Colors.surface)
                .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
                .overlay(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
                .transition(.scale.combined(with: .opacity))
            }
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .ignoresSafeArea()
        .animation(.interactiveSpring(), value: isPresented)
    }

    private func alertButton(for action: BentoAlertAction) -> some View {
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
                .font(BentoTheme.Typography.button)
                .foregroundColor(isDestructive ? BentoTheme.Colors.destructive : BentoTheme.Colors.textPrimary)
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
        actions: [BentoAlertAction] = [.confirm("OK", destructive: false)],
        onAction: @escaping (String) -> Void = { _ in }
    ) -> some View {
        overlay(
            BentoAlert(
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
                BentoTheme.Colors.background
                    .ignoresSafeArea()

                BentoButton("Delete Note", variant: .primary, icon: "trash") {
                    showAlert = true
                }
                .padding()

                BentoAlert(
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
