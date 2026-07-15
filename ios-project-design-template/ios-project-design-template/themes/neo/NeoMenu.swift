import SwiftUI

struct NeoMenuItem: Identifiable {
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

struct NeoMenu: View {
    let title: String
    let items: [NeoMenuItem]
    @Binding var isOpen: Bool
    let onSelect: (String) -> Void

    var body: some View {
        VStack(spacing: 0) {
            Button(action: { withAnimation(.interactiveSpring()) { isOpen.toggle() } }) {
                HStack(spacing: NeoTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                    Spacer()
                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                        .rotationEffect(.degrees(isOpen ? 180 : 0))
                }
                .padding(NeoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .background(NeoTheme.Colors.surface)

            if isOpen {
                VStack(spacing: 0) {
                    ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                        Button(action: {
                            onSelect(item.id)
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: NeoTheme.Spacing.sm) {
                                Image(systemName: item.icon)
                                    .font(.system(size: 16, weight: .bold))
                                    .foregroundColor(item.destructive ? NeoTheme.Colors.destructive : NeoTheme.Colors.textPrimary)
                                    .frame(width: 24)
                                Text(item.title.uppercased())
                                    .font(NeoTheme.Typography.caption)
                                    .foregroundColor(item.destructive ? NeoTheme.Colors.destructive : NeoTheme.Colors.textPrimary)
                                Spacer()
                            }
                            .padding(.horizontal, NeoTheme.Spacing.md)
                            .padding(.vertical, NeoTheme.Spacing.sm)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())

                        if index < items.count - 1 {
                            NeoDivider()
                                .padding(.leading, 48)
                        }
                    }
                }
                .background(NeoTheme.Colors.surface)
                .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var isOpen = false

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoMenu(
                    title: "More Actions",
                    items: [
                        NeoMenuItem(icon: "pin", title: "Pin Note"),
                        NeoMenuItem(icon: "folder", title: "Move to Folder"),
                        NeoMenuItem(icon: "square.and.arrow.up", title: "Share"),
                        NeoMenuItem(icon: "trash", title: "Delete", destructive: true),
                    ],
                    isOpen: $isOpen,
                    onSelect: { id in print(id) }
                )
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
