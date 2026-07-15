import SwiftUI

struct BentoActionItem: Identifiable {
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

struct BentoActionSheet: View {
    @Binding var isPresented: Bool
    let title: String?
    let items: [BentoActionItem]
    let cancelTitle: String
    let onSelect: (String) -> Void

    init(
        isPresented: Binding<Bool>,
        title: String? = nil,
        items: [BentoActionItem],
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
                BentoTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture {
                        isPresented = false
                    }
                    .transition(.opacity)

                VStack(spacing: BentoTheme.Spacing.sm) {
                    if let title {
                        Text(title.uppercased())
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                            .padding(.top, BentoTheme.Spacing.sm)
                    }

                    VStack(spacing: 0) {
                        ForEach(Array(items.enumerated()), id: \.element.id) { index, item in
                            Button(action: {
                                onSelect(item.id)
                                isPresented = false
                            }) {
                                HStack(spacing: BentoTheme.Spacing.md) {
                                    Image(systemName: item.icon)
                                        .font(.system(size: 18, weight: .bold))
                                        .frame(width: 24)
                                        .foregroundColor(item.destructive ? BentoTheme.Colors.destructive : BentoTheme.Colors.accent)
                                    Text(item.title.uppercased())
                                        .font(BentoTheme.Typography.body)
                                        .foregroundColor(item.destructive ? BentoTheme.Colors.destructive : BentoTheme.Colors.textPrimary)
                                    Spacer()
                                }
                                .padding(.horizontal, BentoTheme.Spacing.md)
                                .padding(.vertical, 14)
                                .contentShape(Rectangle())
                            }
                            .buttonStyle(PlainButtonStyle())

                            if index < items.count - 1 {
                                BentoDivider()
                                    .padding(.leading, 52)
                            }
                        }
                    }
                    .background(BentoTheme.Colors.surface)
                    .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
                    .overlay(
                        RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                            .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                    )

                    Button(action: {
                        isPresented = false
                    }) {
                        Text(cancelTitle.uppercased())
                            .font(BentoTheme.Typography.button)
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                            .frame(maxWidth: .infinity)
                            .frame(height: 52)
                            .background(BentoTheme.Colors.surface)
                            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
                            .overlay(
                                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
                .padding(.horizontal, BentoTheme.Spacing.lg)
                .padding(.bottom, BentoTheme.Spacing.lg)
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
                BentoTheme.Colors.background.ignoresSafeArea()
                BentoButton("Show Actions", action: { show = true })

                BentoActionSheet(
                    isPresented: $show,
                    title: "Note Actions",
                    items: [
                        BentoActionItem(icon: "pin", title: "Pin"),
                        BentoActionItem(icon: "folder", title: "Move"),
                        BentoActionItem(icon: "square.and.arrow.up", title: "Share"),
                        BentoActionItem(icon: "trash", title: "Delete", destructive: true),
                    ],
                    onSelect: { _ in }
                )
            }
        }
    }

    return PreviewContainer()
}
