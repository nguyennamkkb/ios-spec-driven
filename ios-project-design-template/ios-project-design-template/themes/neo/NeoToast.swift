import SwiftUI

enum NeoToastType {
    case success
    case error
    case warning
    case info

    var color: Color {
        switch self {
        case .success: return NeoTheme.Colors.colorSuccess
        case .error: return NeoTheme.Colors.destructive
        case .warning: return NeoTheme.Colors.colorWarning
        case .info: return NeoTheme.Colors.accent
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

struct NeoToast: View {
    let message: String
    let type: NeoToastType
    let icon: String?

    init(
        _ message: String,
        type: NeoToastType = .info,
        icon: String? = nil
    ) {
        self.message = message
        self.type = type
        self.icon = icon
    }

    var body: some View {
        HStack(spacing: NeoTheme.Spacing.sm) {
            Image(systemName: icon ?? type.icon)
                .font(.system(size: 18, weight: .bold))
                .foregroundColor(type.color)

            Text(message.uppercased())
                .font(NeoTheme.Typography.caption)
                .foregroundColor(NeoTheme.Colors.textPrimary)

            Spacer()
        }
        .padding(NeoTheme.Spacing.md)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .overlay(
            Rectangle()
                .fill(type.color)
                .frame(width: 4),
            alignment: .leading
        )
    }
}

struct NeoToastModifier: ViewModifier {
    @Binding var isPresented: Bool
    let message: String
    let type: NeoToastType
    let icon: String?
    let duration: TimeInterval

    init(
        isPresented: Binding<Bool>,
        message: String,
        type: NeoToastType = .info,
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
                    NeoToast(message, type: type, icon: icon)
                        .padding(.horizontal, NeoTheme.Spacing.lg)
                        .padding(.top, NeoTheme.Spacing.lg)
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
    func neoToast(
        isPresented: Binding<Bool>,
        message: String,
        type: NeoToastType = .info,
        icon: String? = nil,
        duration: TimeInterval = 2.5
    ) -> some View {
        modifier(NeoToastModifier(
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
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoButton("Show Toast", action: { showToast = true })

                NeoToast("Note saved successfully", type: NeoToastType.success)
                NeoToast("Connection lost", type: .error)
                NeoToast("Low storage space", type: NeoToastType.warning, icon: "exclamationmark.circle")
            }
            .padding()
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(NeoTheme.Colors.background)
            .neoToast(isPresented: $showToast, message: "Note saved!", type: NeoToastType.success)
        }
    }

    return PreviewContainer()
}
