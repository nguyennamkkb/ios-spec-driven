import SwiftUI

struct NeoTabItem: Identifiable {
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

struct NeoTabView<Content: View>: View {
    let tabs: [NeoTabItem]
    @Binding var selection: String
    let content: (String) -> Content

    init(
        tabs: [NeoTabItem],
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
                                NeoBadge(badge)
                                    .offset(x: 8, y: -4)
                            }
                        }

                        Text(tab.title.uppercased())
                            .font(NeoTheme.Typography.tab)
                    }
                    .frame(maxWidth: .infinity)
                    .frame(height: 56)
                    .foregroundColor(selection == tab.id ? NeoTheme.Colors.accent : NeoTheme.Colors.textSecondary)
                    .contentShape(Rectangle())
                }
                .buttonStyle(PlainButtonStyle())

                if tab.id != tabs.last?.id {
                    Rectangle()
                        .fill(NeoTheme.Colors.border.opacity(0.2))
                        .frame(width: 1)
                        .frame(height: 28)
                }
            }
        }
        .frame(height: 60)
        .padding(.bottom, NeoTheme.Spacing.sm)
        .background(NeoTheme.Colors.surface)
        .overlay(
            Rectangle()
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var tab = "notes"

        var body: some View {
            NeoTabView(
                tabs: [
                    NeoTabItem(id: "notes", icon: "note.text", title: "Notes", badge: 3),
                    NeoTabItem(id: "folders", icon: "folder", title: "Folders"),
                    NeoTabItem(id: "settings", icon: "gearshape", title: "Settings"),
                ],
                selection: $tab
            ) { selectedTab in
                NeoCard {
                    VStack(spacing: NeoTheme.Spacing.sm) {
                        Image(systemName: selectedTab == "notes" ? "note.text" : selectedTab == "folders" ? "folder" : "gearshape")
                            .font(.system(size: 40, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.accent)
                        Text("\(selectedTab.uppercased()) VIEW")
                            .font(NeoTheme.Typography.title)
                    }
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 60)
                }
                .padding(NeoTheme.Spacing.lg)
            }
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
