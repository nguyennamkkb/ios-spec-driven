import SwiftUI

struct NeoSwipeAction: Identifiable {
    let id: String
    let icon: String
    let color: Color
    let action: () -> Void

    init(icon: String, color: Color = NeoTheme.Colors.textPrimary, action: @escaping () -> Void = {}) {
        self.id = UUID().uuidString
        self.icon = icon
        self.color = color
        self.action = action
    }
}

struct NeoSwipeCard<Content: View>: View {
    let content: Content
    let actions: [NeoSwipeAction]
    @Binding var isOpen: Bool
    @State private var dragOffset: CGFloat = 0

    private var actionsWidth: CGFloat {
        CGFloat(actions.count) * 72
    }

    private var effectiveOffset: CGFloat {
        isOpen ? -actionsWidth : dragOffset
    }

    init(
        actions: [NeoSwipeAction] = [],
        isOpen: Binding<Bool> = .constant(false),
        @ViewBuilder content: () -> Content
    ) {
        self.actions = actions
        self._isOpen = isOpen
        self.content = content()
    }

    var body: some View {
        ZStack(alignment: .trailing) {
            HStack(spacing: 0) {
                ForEach(Array(actions.enumerated()), id: \.element.id) { _, action in
                    Button(action: {
                        resetSwipe()
                        action.action()
                    }) {
                        VStack(spacing: NeoTheme.Spacing.xs) {
                            Image(systemName: action.icon)
                                .font(.system(size: 20, weight: .bold))
                            Text("SWIPE")
                                .font(.system(size: 8, weight: .black))
                        }
                        .foregroundColor(NeoTheme.Colors.surface)
                        .frame(width: 72, height: 72)
                        .background(action.color)
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }

            content
                .offset(x: effectiveOffset)
                .gesture(
                    DragGesture()
                        .onChanged { value in
                            let newOffset = min(max(value.translation.width, -actionsWidth), 0)
                            dragOffset = newOffset
                        }
                        .onEnded { _ in
                            let threshold = actionsWidth / 2
                            withAnimation(.interactiveSpring()) {
                                if -dragOffset > threshold {
                                    isOpen = true
                                } else {
                                    isOpen = false
                                }
                                dragOffset = 0
                            }
                        }
                )
        }
        .clipped()
    }

    private func resetSwipe() {
        withAnimation(.interactiveSpring()) {
            isOpen = false
            dragOffset = 0
        }
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var swipeOpen = false

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoSwipeCard(actions: [
                    NeoSwipeAction(icon: "trash", color: NeoTheme.Colors.destructive),
                    NeoSwipeAction(icon: "pin", color: NeoTheme.Colors.accent),
                ], isOpen: $swipeOpen) {
                    NeoCard {
                        HStack {
                            Text("Swipe left to reveal")
                                .font(NeoTheme.Typography.body)
                            Spacer()
                            Image(systemName: "hand.point.up.left")
                                .foregroundColor(NeoTheme.Colors.textSecondary)
                        }
                    }
                }

                NeoSwipeCard(actions: [
                    NeoSwipeAction(icon: "archivebox", color: NeoTheme.Colors.accent),
                ]) {
                    NeoCard {
                        Text("Swipe to archive")
                            .font(NeoTheme.Typography.body)
                    }
                }
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
