import SwiftUI

struct AuroraMenuItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let destructive: Bool

    init(id: String = UUID().uuidString, icon: String, title: String, destructive: Bool = false) {
        self.id = id
        self.icon = icon
        self.title = title
        self.destructive = destructive
    }
}

struct AuroraMenu: View {
    let title: String
    let items: [AuroraMenuItem]
    @Binding var isOpen: Bool
    let onSelect: (String) -> Void

    var body: some View {
        VStack(spacing: 0) {
            Button(action: { withAnimation(.interactiveSpring()) { isOpen.toggle() } }) {
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Spacer()
                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                        .rotationEffect(.degrees(isOpen ? 180 : 0))
                }
                .padding(AuroraTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())

            if isOpen {
                VStack(spacing: 0) {
                    ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                        Button(action: {
                            onSelect(item.id)
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: AuroraTheme.Spacing.sm) {
                                Image(systemName: item.icon)
                                    .font(.system(size: 16, weight: .bold))
                                    .foregroundColor(item.destructive ? AuroraTheme.Colors.destructive : AuroraTheme.Colors.textPrimary)
                                    .frame(width: 24)
                                Text(item.title.uppercased())
                                    .font(AuroraTheme.Typography.caption)
                                    .foregroundColor(item.destructive ? AuroraTheme.Colors.destructive : AuroraTheme.Colors.textPrimary)
                                Spacer()
                            }
                            .padding(.horizontal, AuroraTheme.Spacing.md)
                            .padding(.vertical, AuroraTheme.Spacing.sm)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())

                        if index < items.count - 1 {
                            AuroraDivider()
                                .padding(.leading, 48)
                        }
                    }
                }
                .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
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
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var isOpen = false

        var body: some View {
            VStack(spacing: AuroraTheme.Spacing.md) {
                AuroraMenu(
                    title: "More Actions",
                    items: [
                        AuroraMenuItem(icon: "pin", title: "Pin Note"),
                        AuroraMenuItem(icon: "folder", title: "Move to Folder"),
                        AuroraMenuItem(icon: "square.and.arrow.up", title: "Share"),
                        AuroraMenuItem(icon: "trash", title: "Delete", destructive: true),
                    ],
                    isOpen: $isOpen,
                    onSelect: { id in print(id) }
                )
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
