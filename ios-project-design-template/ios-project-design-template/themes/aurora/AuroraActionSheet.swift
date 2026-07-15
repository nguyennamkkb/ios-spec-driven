import SwiftUI

struct AuroraActionItem: Identifiable {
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

struct AuroraActionSheet: View {
    @Binding var isPresented: Bool
    let title: String?
    let items: [AuroraActionItem]
    let cancelTitle: String
    let onSelect: (String) -> Void

    init(
        isPresented: Binding<Bool>,
        title: String? = nil,
        items: [AuroraActionItem],
        cancelTitle: String = "Cancel",
        onSelect: @escaping (String) -> Void = { _ in }
    ) {
        self._isPresented = isPresented
        self.title = title
        self.items = items
        self.cancelTitle = cancelTitle
        self.onSelect = onSelect
    }

    var body: some View {
        ZStack(alignment: .bottom) {
            if isPresented {
                AuroraTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture {
                        isPresented = false
                    }
                    .transition(.opacity)

                VStack(spacing: AuroraTheme.Spacing.sm) {
                    if let title {
                        Text(title.uppercased())
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                            .padding(.top, AuroraTheme.Spacing.sm)
                    }

                    VStack(spacing: 0) {
                        ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                            Button(action: {
                                onSelect(item.id)
                                isPresented = false
                            }) {
                                HStack(spacing: AuroraTheme.Spacing.md) {
                                    Image(systemName: item.icon)
                                        .font(.system(size: 18, weight: .bold))
                                        .frame(width: 24)
                                        .foregroundColor(item.destructive ? AuroraTheme.Colors.destructive : AuroraTheme.Colors.accent)
                                    Text(item.title.uppercased())
                                        .font(AuroraTheme.Typography.body)
                                        .foregroundColor(item.destructive ? AuroraTheme.Colors.destructive : AuroraTheme.Colors.textPrimary)
                                    Spacer()
                                }
                                .padding(.horizontal, AuroraTheme.Spacing.md)
                                .padding(.vertical, 14)
                                .contentShape(Rectangle())
                            }
                            .buttonStyle(PlainButtonStyle())

                            if index < items.count - 1 {
                                AuroraDivider()
                                    .padding(.leading, 52)
                            }
                        }
                    }
                    .background(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                            .fill(AuroraTheme.Colors.glassBackground)
                    )
                    .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
                    .overlay(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                            .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                    )

                    Button(action: {
                        isPresented = false
                    }) {
                        Text(cancelTitle.uppercased())
                            .font(AuroraTheme.Typography.button)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                            .frame(maxWidth: .infinity)
                            .frame(height: 52)
                            .background(
                                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                                    .fill(AuroraTheme.Colors.glassBackground)
                            )
                            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
                            .overlay(
                                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
                .padding(.horizontal, AuroraTheme.Spacing.lg)
                .padding(.bottom, AuroraTheme.Spacing.lg)
                .transition(.move(edge: .bottom).combined(with: .opacity))
            }
        }
        .animation(.interactiveSpring(), value: isPresented)
        .ignoresSafeArea(edges: .bottom)
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var show = false

        var body: some View {
            ZStack {
                AuroraTheme.Colors.background.ignoresSafeArea()
                AuroraButton("Show Actions", action: { show = true })

                AuroraActionSheet(
                    isPresented: $show,
                    title: "Note Actions",
                    items: [
                        AuroraActionItem(icon: "pin", title: "Pin"),
                        AuroraActionItem(icon: "folder", title: "Move"),
                        AuroraActionItem(icon: "square.and.arrow.up", title: "Share"),
                        AuroraActionItem(icon: "trash", title: "Delete", destructive: true),
                    ],
                    onSelect: { _ in }
                )
            }
        }
    }

    return PreviewContainer()
}
