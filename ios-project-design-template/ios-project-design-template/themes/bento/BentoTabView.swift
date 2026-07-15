import SwiftUI

struct BentoTabItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let badge: Int?

    init(id: String, icon: String, title: String, badge: Int? = nil) {
        self.id = id
        self.icon = icon
        self.title = title
        self.badge = badge
    }
}

struct BentoTabView<Content: View>: View {
    let tabs: [BentoTabItem]
    @Binding var selection: String
    let content: (String) -> Content

    init(
        tabs: [BentoTabItem],
        selection: Binding<String>,
        @ViewBuilder content: @escaping (String) -> Content
    ) {
        self.tabs = tabs
        self._selection = selection
        self.content = content
    }

    var body: some View {
        VStack(spacing: 0) {
            content(selection)
                .frame(maxWidth: .infinity, maxHeight: .infinity)

            tabBar
        }
        .ignoresSafeArea(edges: .bottom)
    }

    private var tabBar: some View {
        HStack(spacing: 0) {
            ForEach(tabs) { tab in
                Button(action: { selection = tab.id }) {
                    VStack(spacing: 3) {
                        ZStack(alignment: .topTrailing) {
                            Image(systemName: tab.icon)
                                .font(.system(size: 20, weight: .bold))

                            if let badge = tab.badge, badge > 0 {
                                BentoBadge(badge)
                                    .offset(x: 8, y: -4)
                            }
                        }

                        Text(tab.title.uppercased())
                            .font(BentoTheme.Typography.tab)
                    }
                    .frame(maxWidth: .infinity)
                    .frame(height: 56)
                    .foregroundColor(selection == tab.id ? BentoTheme.Colors.accent : BentoTheme.Colors.textSecondary)
                    .contentShape(Rectangle())
                }
                .buttonStyle(PlainButtonStyle())

                if tab.id != tabs.last?.id {
                    Rectangle()
                        .fill(BentoTheme.Colors.border.opacity(0.2))
                        .frame(width: 1)
                        .frame(height: 28)
                }
            }
        }
        .frame(height: 60)
        .padding(.bottom, BentoTheme.Spacing.sm)
        .background(BentoTheme.Colors.surface)
        .overlay(
            Rectangle()
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var tab = "notes"

        var body: some View {
            BentoTabView(
                tabs: [
                    BentoTabItem(id: "notes", icon: "note.text", title: "Notes", badge: 3),
                    BentoTabItem(id: "folders", icon: "folder", title: "Folders"),
                    BentoTabItem(id: "settings", icon: "gearshape", title: "Settings"),
                ],
                selection: $tab
            ) { selectedTab in
                BentoCard {
                    VStack(spacing: BentoTheme.Spacing.sm) {
                        Image(systemName: selectedTab == "notes" ? "note.text" : selectedTab == "folders" ? "folder" : "gearshape")
                            .font(.system(size: 40, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.accent)
                        Text("\(selectedTab.uppercased()) VIEW")
                            .font(BentoTheme.Typography.title)
                    }
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 60)
                }
                .padding(BentoTheme.Spacing.lg)
            }
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
