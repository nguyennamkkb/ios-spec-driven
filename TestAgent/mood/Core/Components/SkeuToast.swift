import SwiftUI

struct SkeuToastModifier: ViewModifier {
    let message: String
    @Binding var isShowing: Bool

    func body(content: Content) -> some View {
        content
            .overlay(
                Group {
                    if isShowing {
                        VStack {
                            Spacer()
                            HStack(spacing: AppTokens.Spacing.sm) {
                                Image(systemName: "checkmark.circle.fill")
                                    .foregroundColor(.white)
                                Text(message)
                                    .font(AppTokens.Font.subhead(.medium))
                                    .foregroundColor(.white)
                            }
                            .padding(.horizontal, AppTokens.Spacing.lg)
                            .padding(.vertical, 12)
                            .background(Color.appTextPrimary)
                            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                            .padding(.bottom, 40)
                        }
                        .transition(.move(edge: .bottom).combined(with: .opacity))
                        .onAppear {
                            DispatchQueue.main.asyncAfter(deadline: .now() + 2) {
                                withAnimation { isShowing = false }
                            }
                        }
                    }
                }
            )
            .animation(AppTokens.Animation.spring, value: isShowing)
    }
}

extension View {
    func toast(message: String, isShowing: Binding<Bool>) -> some View {
        modifier(SkeuToastModifier(message: message, isShowing: isShowing))
    }
}
