import SwiftUI

enum BentoToastType {
    case success
    case error
    case warning
    case info

    var color: Color {
        switch self {
        case .success: return BentoTheme.Colors.colorSuccess
        case .error: return BentoTheme.Colors.destructive
        case .warning: return BentoTheme.Colors.colorWarning
        case .info: return BentoTheme.Colors.accent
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

struct BentoToast: View {
    let message: String
    let type: BentoToastType
    let icon: String?

    init(
        _ message: String,
        type: BentoToastType = .info,
        icon: String? = nil
    ) {
        self.message = message
        self.type = type
        self.icon = icon
    }

    var body: some View {
        HStack(spacing: BentoTheme.Spacing.sm) {
            Image(systemName: icon ?? type.icon)
                .font(.system(size: 18, weight: .bold))
                .foregroundColor(type.color)

            Text(message.uppercased())
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textPrimary)

            Spacer()
        }
        .padding(BentoTheme.Spacing.md)
        .background(BentoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
        .overlay(
            Rectangle()
                .fill(type.color)
                .frame(width: 4),
            alignment: .leading
        )
    }
}

struct BentoToastModifier: ViewModifier {
    @Binding var isPresented: Bool
    let message: String
    let type: BentoToastType
    let icon: String?
    let duration: TimeInterval

    init(
        isPresented: Binding<Bool>,
        message: String,
        type: BentoToastType = .info,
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
                    BentoToast(message, type: type, icon: icon)
                        .padding(.horizontal, BentoTheme.Spacing.lg)
                        .padding(.top, BentoTheme.Spacing.lg)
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
    func bentoToast(
        isPresented: Binding<Bool>,
        message: String,
        type: BentoToastType = .info,
        icon: String? = nil,
        duration: TimeInterval = 2.5
    ) -> some View {
        modifier(BentoToastModifier(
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
            VStack(spacing: BentoTheme.Spacing.md) {
                BentoButton("Show Toast", action: { showToast = true })

                BentoToast("Note saved successfully", type: BentoToastType.success)
                BentoToast("Connection lost", type: BentoToastType.error)
                BentoToast("Low storage space", type: BentoToastType.warning, icon: "exclamationmark.circle")
            }
            .padding()
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(BentoTheme.Colors.background)
            .bentoToast(isPresented: $showToast, message: "Note saved!", type: BentoToastType.success)
        }
    }

    return PreviewContainer()
}
