import SwiftUI

struct SkeuCelebration: ViewModifier {
    let emoji: String
    let title: String
    let message: String?
    let buttonTitle: String
    @Binding var isShowing: Bool
    let onDismiss: () -> Void

    func body(content: Content) -> some View {
        content
            .overlay {
                if isShowing {
                    ZStack {
                        Color.black.opacity(0.4)
                            .ignoresSafeArea()
                            .onTapGesture { dismiss() }

                        VStack(spacing: AppTokens.Spacing.lg) {
                            Text(emoji)
                                .font(.system(size: 56))

                            Text(title)
                                .font(AppTokens.Font.title2())
                                .foregroundColor(Color.appTextPrimary)

                            if let message = message {
                                Text(message)
                                    .font(AppTokens.Font.subhead())
                                    .foregroundColor(Color.appTextSecondary)
                                    .multilineTextAlignment(.center)
                            }

                            SkeuButton(buttonTitle, style: .primary) {
                                dismiss()
                            }
                        }
                        .padding(AppTokens.Spacing.xl)
                        .background(Color.appSurfaceElevated)
                        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.xl, style: .continuous))
                        .shadow(color: Color.black.opacity(0.2), radius: 24, x: 0, y: 12)
                        .padding(AppTokens.Spacing.xl)
                        .transition(.scale.combined(with: .opacity))
                    }
                    .animation(AppTokens.Animation.spring, value: isShowing)
                }
            }
    }

    private func dismiss() {
        withAnimation { isShowing = false }
        onDismiss()
    }
}

extension View {
    func skeuCelebration(
        emoji: String = "🎉",
        title: String = "Hoàn thành!",
        message: String? = nil,
        buttonTitle: String = "Tuyệt vời!",
        isShowing: Binding<Bool>,
        onDismiss: @escaping () -> Void = {}
    ) -> some View {
        modifier(SkeuCelebration(
            emoji: emoji,
            title: title,
            message: message,
            buttonTitle: buttonTitle,
            isShowing: isShowing,
            onDismiss: onDismiss
        ))
    }
}
