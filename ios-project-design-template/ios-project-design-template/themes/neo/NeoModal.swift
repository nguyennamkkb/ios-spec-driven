import SwiftUI

struct NeoModal<Content: View>: View {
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
                Color.black.opacity(0.25)
                    .ignoresSafeArea()
                    .onTapGesture {
                        withAnimation(.interactiveSpring()) {
                            isPresented = false
                        }
                    }
                    .transition(.opacity)

                VStack(spacing: 0) {
                    Capsule()
                        .fill(NeoTheme.Colors.textPrimary)
                        .frame(width: 44, height: 5)
                        .padding(.top, 12)
                        .padding(.bottom, 4)

                    content
                        .padding(NeoTheme.Spacing.sm)
                }
                .padding(.horizontal, NeoTheme.Spacing.sm)
                .padding(.bottom, NeoTheme.Spacing.lg)
                .background(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .fill(NeoTheme.Colors.surface)
                )
                .overlay(
                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                        .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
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
                NeoTheme.Colors.background
                    .ignoresSafeArea()

                VStack(spacing: NeoTheme.Spacing.md) {
                    NeoButton("Open Modal", action: { showModal = true })
                }
                .padding()

                NeoModal(isPresented: $showModal) {
                    VStack(spacing: NeoTheme.Spacing.md) {
                        Text("New Note")
                            .font(NeoTheme.Typography.heading)
                        NeoTextField("Title", text: .constant(""), placeholder: "Note title")
                        NeoTextField("Content", text: .constant(""), placeholder: "Start writing...", axis: .vertical)
                            .frame(minHeight: 100)
                        NeoButton("Save", icon: "checkmark", action: { showModal = false })
                    }
                }
            }
        }
    }

    return PreviewContainer()
}
