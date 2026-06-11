import SwiftUI

struct NeoActionItem: Identifiable {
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

struct NeoActionSheet: View {
    @Binding var isPresented: Bool
    let title: String?
    let items: [NeoActionItem]
    let cancelTitle: String
    let onSelect: (String) -> Void

    init(
        isPresented: Binding<Bool>,
        title: String? = nil,
        items: [NeoActionItem],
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
                Color.black.opacity(0.25)
                    .ignoresSafeArea()
                    .onTapGesture {
                        isPresented = false
                    }
                    .transition(.opacity)

                VStack(spacing: NeoTheme.Spacing.sm) {
                    if let title {
                        Text(title.uppercased())
                            .font(NeoTheme.Typography.caption)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                            .padding(.top, NeoTheme.Spacing.sm)
                    }

                    VStack(spacing: 0) {
                        ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                            Button(action: {
                                onSelect(item.id)
                                isPresented = false
                            }) {
                                HStack(spacing: NeoTheme.Spacing.md) {
                                    Image(systemName: item.icon)
                                        .font(.system(size: 18, weight: .bold))
                                        .frame(width: 24)
                                        .foregroundColor(item.destructive ? NeoTheme.Colors.destructive : NeoTheme.Colors.accent)
                                    Text(item.title.uppercased())
                                        .font(NeoTheme.Typography.body)
                                        .foregroundColor(item.destructive ? NeoTheme.Colors.destructive : NeoTheme.Colors.textPrimary)
                                    Spacer()
                                }
                                .padding(.horizontal, NeoTheme.Spacing.md)
                                .padding(.vertical, 14)
                                .contentShape(Rectangle())
                            }
                            .buttonStyle(PlainButtonStyle())

                            if index < items.count - 1 {
                                NeoDivider()
                                    .padding(.leading, 52)
                            }
                        }
                    }
                    .background(NeoTheme.Colors.surface)
                    .overlay(
                        RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                            .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                    )

                    Button(action: {
                        isPresented = false
                    }) {
                        Text(cancelTitle.uppercased())
                            .font(NeoTheme.Typography.button)
                            .foregroundColor(NeoTheme.Colors.textPrimary)
                            .frame(maxWidth: .infinity)
                            .frame(height: 52)
                            .background(NeoTheme.Colors.surface)
                            .overlay(
                                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
                .padding(.horizontal, NeoTheme.Spacing.lg)
                .padding(.bottom, NeoTheme.Spacing.lg)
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
                NeoTheme.Colors.background.ignoresSafeArea()
                NeoButton("Show Actions", action: { show = true })

                NeoActionSheet(
                    isPresented: $show,
                    title: "Note Actions",
                    items: [
                        NeoActionItem(icon: "pin", title: "Pin"),
                        NeoActionItem(icon: "folder", title: "Move"),
                        NeoActionItem(icon: "square.and.arrow.up", title: "Share"),
                        NeoActionItem(icon: "trash", title: "Delete", destructive: true),
                    ],
                    onSelect: { _ in }
                )
            }
        }
    }

    return PreviewContainer()
}
