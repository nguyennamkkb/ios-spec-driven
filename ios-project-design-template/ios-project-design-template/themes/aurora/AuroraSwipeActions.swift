import SwiftUI

struct AuroraSwipeAction: Identifiable {
    let id: String
    let icon: String
    let color: Color
    let action: () -> Void

    init(icon: String, color: Color = AuroraTheme.Colors.textPrimary, action: @escaping () -> Void = {}) {
        self.id = UUID().uuidString
        self.icon = icon
        self.color = color
        self.action = action
    }
}

struct AuroraSwipeCard<Content: View>: View {
    let content: Content
    let actions: [AuroraSwipeAction]
    @Binding var isOpen: Bool
    @State private var dragOffset: CGFloat = 0

    private var actionsWidth: CGFloat {
        CGFloat(actions.count) * 72
    }

    private var effectiveOffset: CGFloat {
        isOpen ? -actionsWidth : dragOffset
    }

    init(
        actions: [AuroraSwipeAction] = [],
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
                        VStack(spacing: AuroraTheme.Spacing.xs) {
                            Image(systemName: action.icon)
                                .font(.system(size: 20, weight: .bold))
                    Text("SWIPE")
                        .font(AuroraTheme.Typography.caption)
                    }
                        .foregroundColor(AuroraTheme.Colors.surface)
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
            VStack(spacing: AuroraTheme.Spacing.md) {
                AuroraSwipeCard(actions: [
                    AuroraSwipeAction(icon: "trash", color: AuroraTheme.Colors.destructive),
                    AuroraSwipeAction(icon: "pin", color: AuroraTheme.Colors.accent),
                ], isOpen: $swipeOpen) {
                    AuroraCard {
                        HStack {
                            Text("Swipe left to reveal")
                                .font(AuroraTheme.Typography.body)
                            Spacer()
                            Image(systemName: "hand.point.up.left")
                                .foregroundColor(AuroraTheme.Colors.textSecondary)
                        }
                    }
                }

                AuroraSwipeCard(actions: [
                    AuroraSwipeAction(icon: "archivebox", color: AuroraTheme.Colors.accent),
                ]) {
                    AuroraCard {
                        Text("Swipe to archive")
                            .font(AuroraTheme.Typography.body)
                    }
                }
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
