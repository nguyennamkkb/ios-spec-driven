import SwiftUI

struct AuroraBottomBarItem: Identifiable, Equatable {
    let id: String
    let icon: String
    let title: String
}

struct AuroraBottomBar: View {
    let items: [AuroraBottomBarItem]
    @Binding var selection: String

    var body: some View {
        HStack(spacing: 0) {
            ForEach(items) { item in
                tabItemView(item)
                    .frame(maxWidth: .infinity)
                    .contentShape(Rectangle())

                if item.id != items.last?.id {
                    AuroraDivider()
                        .frame(height: 28)
                }
            }
        }
        .frame(height: 60)
        .padding(.bottom, AuroraTheme.Spacing.sm)
        .background(.ultraThinMaterial)
        .overlay(
            Rectangle()
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
    }

    private func tabItemView(_ item: AuroraBottomBarItem) -> some View {
        Button(action: { selection = item.id }) {
            VStack(spacing: 3) {
                Image(systemName: item.icon)
                    .font(.system(size: 20, weight: .bold))
                Text(item.title.uppercased())
                    .font(AuroraTheme.Typography.tab)
            }
            .frame(height: 56)
            .foregroundColor(selection == item.id ? AuroraTheme.Colors.accent : AuroraTheme.Colors.textSecondary)
        }
        .buttonStyle(PlainButtonStyle())
    }
}

#Preview {
    VStack {
        Spacer()
        AuroraBottomBar(
            items: [
                AuroraBottomBarItem(id: "notes", icon: "note.text", title: "Notes"),
                AuroraBottomBarItem(id: "folders", icon: "folder", title: "Folders"),
                AuroraBottomBarItem(id: "settings", icon: "gearshape", title: "Settings"),
            ],
            selection: .constant("notes")
        )
    }
    .background(AuroraTheme.Colors.background)
    .ignoresSafeArea(edges: .bottom)
}
