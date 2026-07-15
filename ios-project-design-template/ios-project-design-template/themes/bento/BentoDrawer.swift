import SwiftUI

struct BentoDrawerItem: Identifiable {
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

struct BentoDrawer: View {
    let items: [BentoDrawerItem]
    @Binding var selection: String?
    @Binding var isOpen: Bool
    let headerTitle: String?
    let headerSubtitle: String?

    init(
        items: [BentoDrawerItem],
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
                BentoTheme.Colors.textPrimary.opacity(0.15)
                    .ignoresSafeArea()
                    .onTapGesture { withAnimation(.interactiveSpring()) { isOpen = false } }
                    .transition(.opacity)

                HStack(spacing: 0) {
                    drawerContent
                        .frame(width: 280)
                        .background(BentoTheme.Colors.surface)
                        .overlay(
                            Rectangle()
                                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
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
                        .font(BentoTheme.Typography.heading)
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                    if let headerSubtitle {
                        Text(headerSubtitle)
                            .font(BentoTheme.Typography.caption)
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                }
                .padding(BentoTheme.Spacing.lg)
                .padding(.top, 40)
            }

            ScrollView {
                VStack(spacing: 0) {
                    ForEach(items) { item in
                        Button(action: {
                            selection = item.id
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: BentoTheme.Spacing.md) {
                                Image(systemName: item.icon)
                                    .font(.system(size: 18, weight: .bold))
                                    .foregroundColor(selection == item.id ? BentoTheme.Colors.accent : BentoTheme.Colors.textPrimary)
                                    .frame(width: 24)

                                Text(item.title.uppercased())
                                    .font(.system(size: 13, weight: selection == item.id ? .black : .medium))
                                    .foregroundColor(selection == item.id ? BentoTheme.Colors.accent : BentoTheme.Colors.textPrimary)

                                Spacer()

                                if let count = item.count {
                                    Text("\(count)")
                                        .font(BentoTheme.Typography.caption)
                                        .foregroundColor(BentoTheme.Colors.textSecondary)
                                }

                                if let badge = item.badge {
                                    BentoBadge(badge)
                                }
                            }
                            .padding(.horizontal, BentoTheme.Spacing.lg)
                            .padding(.vertical, 12)
                            .background(selection == item.id ? BentoTheme.Colors.accentSoft : Color.clear)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())
                    }
                }
                .padding(.vertical, BentoTheme.Spacing.sm)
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
                BentoTheme.Colors.background.ignoresSafeArea()

                BentoButton("Menu", icon: "line.3.horizontal") { isOpen = true }

                BentoDrawer(
                    items: [
                        BentoDrawerItem(id: "all", icon: "note.text", title: "All Notes", count: 24),
                        BentoDrawerItem(id: "work", icon: "briefcase", title: "Work", count: 12),
                        BentoDrawerItem(id: "personal", icon: "person", title: "Personal", count: 8),
                        BentoDrawerItem(id: "ideas", icon: "lightbulb", title: "Ideas", count: 5),
                        BentoDrawerItem(id: "archive", icon: "archivebox", title: "Archive", badge: 3),
                        BentoDrawerItem(id: "trash", icon: "trash", title: "Trash"),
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
