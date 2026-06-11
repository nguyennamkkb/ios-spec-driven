import SwiftUI

struct AuroraModal<Content: View>: View {
    @Binding var isPresented: Bool
    @ViewBuilder let content: Content

    init(
        isPresented: Binding<Bool>,
        @ViewBuilder content: () -> Content
    ) {
        self._isPresented = isPresented
        self.content = content()
    }

    var body: some View {
        ZStack(alignment: .bottom) {
            if isPresented {
                AuroraTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture {
                        withAnimation(.interactiveSpring()) {
                            isPresented = false
                        }
                    }
                    .transition(.opacity)

                VStack(spacing: 0) {
                    Capsule()
                        .fill(AuroraTheme.Colors.textTertiary)
                        .frame(width: 44, height: 5)
                        .padding(.top, 12)
                        .padding(.bottom, 4)

                    content
                        .padding(AuroraTheme.Spacing.sm)
                }
                .padding(.horizontal, AuroraTheme.Spacing.sm)
                .padding(.bottom, AuroraTheme.Spacing.lg)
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
                .transition(.move(edge: .bottom).combined(with: .opacity))
            }
        }
        .animation(.interactiveSpring(), value: isPresented)
        .ignoresSafeArea(edges: .bottom)
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var showModal = false

        var body: some View {
            ZStack {
                AuroraTheme.Colors.background
                    .ignoresSafeArea()

                VStack(spacing: AuroraTheme.Spacing.md) {
                    AuroraButton("Open Modal", action: { showModal = true })
                }
                .padding()

                AuroraModal(isPresented: $showModal) {
                    VStack(spacing: AuroraTheme.Spacing.md) {
                        Text("New Note")
                            .font(AuroraTheme.Typography.heading)
                        AuroraTextField("Title", text: .constant(""), placeholder: "Note title")
                        AuroraTextField("Content", text: .constant(""), placeholder: "Start writing...", axis: .vertical)
                            .frame(minHeight: 100)
                        AuroraButton("Save", icon: "checkmark", action: { showModal = false })
                    }
                }
            }
        }
    }

    return PreviewContainer()
}
