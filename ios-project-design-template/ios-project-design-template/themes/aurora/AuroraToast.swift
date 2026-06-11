import SwiftUI

enum AuroraToastType {
    case success
    case error
    case warning
    case info

    var color: Color {
        switch self {
        case .success: return AuroraTheme.Colors.colorSuccess
        case .error: return AuroraTheme.Colors.destructive
        case .warning: return AuroraTheme.Colors.colorWarning
        case .info: return AuroraTheme.Colors.accent
        }
    }

    var icon: String {
        switch self {
        case .success: return "checkmark.circle.fill"
        case .error: return "xmark.circle.fill"
        case .warning: return "exclamationmark.triangle.fill"
        case .info: return "info.circle.fill"
        }
    }
}

struct AuroraToast: View {
    let message: String
    let type: AuroraToastType
    let icon: String?

    init(
        _ message: String,
        type: AuroraToastType = .info,
        icon: String? = nil
    ) {
        self.message = message
        self.type = type
        self.icon = icon
    }

    var body: some View {
        HStack(spacing: AuroraTheme.Spacing.sm) {
            Image(systemName: icon ?? type.icon)
                .font(.system(size: 18, weight: .bold))
                .foregroundColor(type.color)

            Text(message.uppercased())
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textPrimary)

            Spacer()
        }
        .padding(AuroraTheme.Spacing.md)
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
        .shadow(color: AuroraDesignTokens.Shadow.card, radius: 12, x: 0, y: 4)
        .overlay(
            Rectangle()
                .fill(type.color)
                .frame(width: 4),
            alignment: .leading
        )
    }
}

struct AuroraToastModifier: ViewModifier {
    @Binding var isPresented: Bool
    let message: String
    let type: AuroraToastType
    let icon: String?
    let duration: TimeInterval

    init(
        isPresented: Binding<Bool>,
        message: String,
        type: AuroraToastType = .info,
        icon: String? = nil,
        duration: TimeInterval = 2.5
    ) {
        self._isPresented = isPresented
        self.message = message
        self.type = type
        self.icon = icon
        self.duration = duration
    }

    func body(content: Content) -> some View {
        content
            .overlay(alignment: .top) {
                if isPresented {
                    AuroraToast(message, type: type, icon: icon)
                        .padding(.horizontal, AuroraTheme.Spacing.lg)
                        .padding(.top, AuroraTheme.Spacing.lg)
                        .transition(.move(edge: .top).combined(with: .opacity))
                        .onAppear {
                            DispatchQueue.main.asyncAfter(deadline: .now() + duration) {
                                withAnimation(.interactiveSpring()) {
                                    isPresented = false
                                }
                            }
                        }
                }
            }
            .animation(.interactiveSpring(), value: isPresented)
    }
}

extension View {
    func auroraToast(
        isPresented: Binding<Bool>,
        message: String,
        type: AuroraToastType = .info,
        icon: String? = nil,
        duration: TimeInterval = 2.5
    ) -> some View {
        modifier(AuroraToastModifier(
            isPresented: isPresented,
            message: message,
            type: type,
            icon: icon,
            duration: duration
        ))
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var showToast = false

        var body: some View {
            VStack(spacing: AuroraTheme.Spacing.md) {
                AuroraButton("Show Toast", action: { showToast = true })

                AuroraToast("Note saved successfully", type: AuroraToastType.success)
                AuroraToast("Connection lost", type: AuroraToastType.error)
                AuroraToast("Low storage space", type: AuroraToastType.warning, icon: "exclamationmark.circle")
            }
            .padding()
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(AuroraTheme.Colors.background)
            .auroraToast(isPresented: $showToast, message: "Note saved!", type: AuroraToastType.success)
        }
    }

    return PreviewContainer()
}
