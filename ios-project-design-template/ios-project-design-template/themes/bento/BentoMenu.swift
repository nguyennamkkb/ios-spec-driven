import SwiftUI

struct BentoMenuItem: Identifiable {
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

struct BentoMenu: View {
    let title: String
    let items: [BentoMenuItem]
    @Binding var isOpen: Bool
    let onSelect: (String) -> Void

    var body: some View {
        VStack(spacing: 0) {
            Button(action: { withAnimation(.interactiveSpring()) { isOpen.toggle() } }) {
                HStack(spacing: BentoTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                    Spacer()
                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                        .rotationEffect(.degrees(isOpen ? 180 : 0))
                }
                .padding(BentoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .background(BentoTheme.Colors.surface)

            if isOpen {
                VStack(spacing: 0) {
                    ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                        Button(action: {
                            onSelect(item.id)
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: BentoTheme.Spacing.sm) {
                                Image(systemName: item.icon)
                                    .font(.system(size: 16, weight: .bold))
                                    .foregroundColor(item.destructive ? BentoTheme.Colors.destructive : BentoTheme.Colors.textPrimary)
                                    .frame(width: 24)
                                Text(item.title.uppercased())
                                    .font(BentoTheme.Typography.caption)
                                    .foregroundColor(item.destructive ? BentoTheme.Colors.destructive : BentoTheme.Colors.textPrimary)
                                Spacer()
                            }
                            .padding(.horizontal, BentoTheme.Spacing.md)
                            .padding(.vertical, BentoTheme.Spacing.sm)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())

                        if index < items.count - 1 {
                            BentoDivider()
                                .padding(.leading, 48)
                        }
                    }
                }
                .background(BentoTheme.Colors.surface)
                .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var isOpen = false

        var body: some View {
            VStack(spacing: BentoTheme.Spacing.md) {
                BentoMenu(
                    title: "More Actions",
                    items: [
                        BentoMenuItem(icon: "pin", title: "Pin Note"),
                        BentoMenuItem(icon: "folder", title: "Move to Folder"),
                        BentoMenuItem(icon: "square.and.arrow.up", title: "Share"),
                        BentoMenuItem(icon: "trash", title: "Delete", destructive: true),
                    ],
                    isOpen: $isOpen,
                    onSelect: { id in print(id) }
                )
            }
            .padding()
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
