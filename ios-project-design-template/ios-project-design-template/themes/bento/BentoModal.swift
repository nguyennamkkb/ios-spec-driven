import SwiftUI

struct BentoModal<Content: View>: View {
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
                BentoTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture {
                        withAnimation(.interactiveSpring()) {
                            isPresented = false
                        }
                    }
                    .transition(.opacity)

                VStack(spacing: 0) {
                    Capsule()
                        .fill(BentoTheme.Colors.textTertiary)
                        .frame(width: 44, height: 5)
                        .padding(.top, 12)
                        .padding(.bottom, 4)

                    content
                        .padding(BentoTheme.Spacing.sm)
                }
                .padding(.horizontal, BentoTheme.Spacing.sm)
                .padding(.bottom, BentoTheme.Spacing.lg)
                .background(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .fill(BentoTheme.Colors.surface)
                )
                .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
                .overlay(
                    RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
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
                BentoTheme.Colors.background
                    .ignoresSafeArea()

                VStack(spacing: BentoTheme.Spacing.md) {
                    BentoButton("Open Modal", action: { showModal = true })
                }
                .padding()

                BentoModal(isPresented: $showModal) {
                    VStack(spacing: BentoTheme.Spacing.md) {
                        Text("New Note")
                            .font(BentoTheme.Typography.heading)
                        BentoTextField("Title", text: .constant(""), placeholder: "Note title")
                        BentoTextField("Content", text: .constant(""), placeholder: "Start writing...", axis: .vertical)
                            .frame(minHeight: 100)
                        BentoButton("Save", icon: "checkmark", action: { showModal = false })
                    }
                }
            }
        }
    }

    return PreviewContainer()
}
