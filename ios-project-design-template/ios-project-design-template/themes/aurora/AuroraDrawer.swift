import SwiftUI

struct AuroraDrawerItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let count: Int?
    let badge: Int?

    init(id: String, icon: String, title: String, count: Int? = nil, badge: Int? = nil) {
        self.id = id
        self.icon = icon
        self.title = title
        self.count = count
        self.badge = badge
    }
}

struct AuroraDrawer: View {
    let items: [AuroraDrawerItem]
    @Binding var selection: String?
    @Binding var isOpen: Bool
    let headerTitle: String?
    let headerSubtitle: String?

    init(
        items: [AuroraDrawerItem],
        selection: Binding<String?>,
        isOpen: Binding<Bool>,
        headerTitle: String? = nil,
        headerSubtitle: String? = nil
    ) {
        self.items = items
        self._selection = selection
        self._isOpen = isOpen
        self.headerTitle = headerTitle
        self.headerSubtitle = headerSubtitle
    }

    var body: some View {
        ZStack(alignment: .leading) {
            if isOpen {
                AuroraTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture { withAnimation(.interactiveSpring()) { isOpen = false } }
                    .transition(.opacity)

                HStack(spacing: 0) {
                    drawerContent
                        .frame(width: 280)
                        .background(.ultraThinMaterial)
                        .overlay(
                            Rectangle()
                                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                        )

                    Spacer(minLength: 0)
                }
                .transition(.move(edge: .leading))
            }
        }
        .animation(.interactiveSpring(), value: isOpen)
        .ignoresSafeArea()
    }

    private var drawerContent: some View {
        VStack(alignment: .leading, spacing: 0) {
            if let headerTitle {
                VStack(alignment: .leading, spacing: 2) {
                    Text(headerTitle.uppercased())
                        .font(AuroraTheme.Typography.heading)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    if let headerSubtitle {
                        Text(headerSubtitle)
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                    }
                }
                .padding(AuroraTheme.Spacing.lg)
                .padding(.top, 40)
            }

            ScrollView {
                VStack(spacing: 0) {
                    ForEach(items) { item in
                        Button(action: {
                            selection = item.id
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: AuroraTheme.Spacing.md) {
                                Image(systemName: item.icon)
                                    .font(.system(size: 18, weight: .bold))
                                    .foregroundColor(selection == item.id ? AuroraTheme.Colors.accent : AuroraTheme.Colors.textPrimary)
                                    .frame(width: 24)

                                Text(item.title.uppercased())
                                    .font(.system(size: 13, weight: selection == item.id ? .black : .medium))
                                    .foregroundColor(selection == item.id ? AuroraTheme.Colors.accent : AuroraTheme.Colors.textPrimary)

                                Spacer()

                                if let count = item.count {
                                    Text("\(count)")
                                        .font(AuroraTheme.Typography.caption)
                                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                                }

                                if let badge = item.badge {
                                    AuroraBadge(badge)
                                }
                            }
                            .padding(.horizontal, AuroraTheme.Spacing.lg)
                            .padding(.vertical, 12)
                            .background(selection == item.id ? AuroraTheme.Colors.accentSoft.opacity(0.6) : Color.clear)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())
                    }
                }
                .padding(.vertical, AuroraTheme.Spacing.sm)
            }

            Spacer()
        }
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var isOpen = true
        @State private var selection: String? = "all"

        var body: some View {
            ZStack {
                AuroraTheme.Colors.background.ignoresSafeArea()

                AuroraButton("Menu", icon: "line.3.horizontal") { isOpen = true }

                AuroraDrawer(
                    items: [
                        AuroraDrawerItem(id: "all", icon: "note.text", title: "All Notes", count: 24),
                        AuroraDrawerItem(id: "work", icon: "briefcase", title: "Work", count: 12),
                        AuroraDrawerItem(id: "personal", icon: "person", title: "Personal", count: 8),
                        AuroraDrawerItem(id: "ideas", icon: "lightbulb", title: "Ideas", count: 5),
                        AuroraDrawerItem(id: "archive", icon: "archivebox", title: "Archive", badge: 3),
                        AuroraDrawerItem(id: "trash", icon: "trash", title: "Trash"),
                    ],
                    selection: $selection,
                    isOpen: $isOpen,
                    headerTitle: "My Notes",
                    headerSubtitle: "6 folders"
                )
            }
        }
    }

    return PreviewContainer()
}
