import SwiftUI

struct AuroraTabItem: Identifiable {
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

struct AuroraTabView<Content: View>: View {
    let tabs: [AuroraTabItem]
    @Binding var selection: String
    let content: (String) -> Content

    init(
        tabs: [AuroraTabItem],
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
                                AuroraBadge(badge)
                                    .offset(x: 8, y: -4)
                            }
                        }

                        Text(tab.title.uppercased())
                            .font(AuroraTheme.Typography.caption)
                    }
                    .frame(maxWidth: .infinity)
                    .frame(height: 56)
                    .foregroundColor(selection == tab.id ? AuroraTheme.Colors.accent : AuroraTheme.Colors.textSecondary)
                    .contentShape(Rectangle())
                }
                .buttonStyle(PlainButtonStyle())

                if tab.id != tabs.last?.id {
                    Rectangle()
                        .fill(AuroraTheme.Colors.border.opacity(0.2))
                        .frame(width: 1)
                        .frame(height: 28)
                }
            }
        }
        .frame(height: 60)
        .padding(.bottom, AuroraTheme.Spacing.sm)
        .background(
            RoundedRectangle(cornerRadius: 20)
                .fill(AuroraTheme.Colors.glassBackground)
                .background(
                    RoundedRectangle(cornerRadius: 20)
                        .fill(.ultraThinMaterial)
                )
        )
        .overlay(
            RoundedRectangle(cornerRadius: 20)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var tab = "notes"

        var body: some View {
            AuroraTabView(
                tabs: [
                    AuroraTabItem(id: "notes", icon: "note.text", title: "Notes", badge: 3),
                    AuroraTabItem(id: "folders", icon: "folder", title: "Folders"),
                    AuroraTabItem(id: "settings", icon: "gearshape", title: "Settings"),
                ],
                selection: $tab
            ) { selectedTab in
                AuroraCard {
                    VStack(spacing: AuroraTheme.Spacing.sm) {
                        Image(systemName: selectedTab == "notes" ? "note.text" : selectedTab == "folders" ? "folder" : "gearshape")
                            .font(.system(size: 40, weight: .bold))
                            .foregroundColor(AuroraTheme.Colors.accent)
                        Text("\(selectedTab.uppercased()) VIEW")
                            .font(AuroraTheme.Typography.title)
                    }
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 60)
                }
                .padding(AuroraTheme.Spacing.lg)
            }
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
