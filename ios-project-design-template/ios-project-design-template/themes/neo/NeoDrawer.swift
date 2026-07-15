import SwiftUI

struct NeoDrawerItem: Identifiable {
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

struct NeoDrawer: View {
    let items: [NeoDrawerItem]
    @Binding var selection: String?
    @Binding var isOpen: Bool
    let headerTitle: String?
    let headerSubtitle: String?

    init(
        items: [NeoDrawerItem],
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
                Color.black.opacity(0.25)
                    .ignoresSafeArea()
                    .onTapGesture { withAnimation(.interactiveSpring()) { isOpen = false } }
                    .transition(.opacity)

                HStack(spacing: 0) {
                    drawerContent
                        .frame(width: 280)
                        .background(NeoTheme.Colors.surface)
                        .overlay(
                            Rectangle()
                                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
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
                        .font(NeoTheme.Typography.heading)
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                    if let headerSubtitle {
                        Text(headerSubtitle)
                            .font(NeoTheme.Typography.caption)
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                }
                .padding(NeoTheme.Spacing.lg)
                .padding(.top, 40)
            }

            ScrollView {
                VStack(spacing: 0) {
                    ForEach(items) { item in
                        Button(action: {
                            selection = item.id
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: NeoTheme.Spacing.md) {
                                Image(systemName: item.icon)
                                    .font(.system(size: 18, weight: .bold))
                                    .foregroundColor(selection == item.id ? NeoTheme.Colors.accent : NeoTheme.Colors.textPrimary)
                                    .frame(width: 24)

                                Text(item.title.uppercased())
                                    .font(.system(size: 13, weight: selection == item.id ? .black : .medium))
                                    .foregroundColor(selection == item.id ? NeoTheme.Colors.accent : NeoTheme.Colors.textPrimary)

                                Spacer()

                                if let count = item.count {
                                    Text("\(count)")
                                        .font(NeoTheme.Typography.caption)
                                        .foregroundColor(NeoTheme.Colors.textSecondary)
                                }

                                if let badge = item.badge {
                                    NeoBadge(badge)
                                }
                            }
                            .padding(.horizontal, NeoTheme.Spacing.lg)
                            .padding(.vertical, 12)
                            .background(selection == item.id ? NeoTheme.Colors.accentSoft : Color.clear)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())
                    }
                }
                .padding(.vertical, NeoTheme.Spacing.sm)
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
                NeoTheme.Colors.background.ignoresSafeArea()

                NeoButton("Menu", icon: "line.3.horizontal") { isOpen = true }

                NeoDrawer(
                    items: [
                        NeoDrawerItem(id: "all", icon: "note.text", title: "All Notes", count: 24),
                        NeoDrawerItem(id: "work", icon: "briefcase", title: "Work", count: 12),
                        NeoDrawerItem(id: "personal", icon: "person", title: "Personal", count: 8),
                        NeoDrawerItem(id: "ideas", icon: "lightbulb", title: "Ideas", count: 5),
                        NeoDrawerItem(id: "archive", icon: "archivebox", title: "Archive", badge: 3),
                        NeoDrawerItem(id: "trash", icon: "trash", title: "Trash"),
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
