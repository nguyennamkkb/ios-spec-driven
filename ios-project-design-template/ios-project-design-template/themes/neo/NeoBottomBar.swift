import SwiftUI

struct NeoBottomBarItem: Identifiable, Equatable {
    let id: String
    let icon: String
    let title: String
}

struct NeoBottomBar: View {
    let items: [NeoBottomBarItem]
    @Binding var selection: String

    var body: some View {
        HStack(spacing: 0) {
            ForEach(items) { item in
                Button(action: { selection = item.id }) {
                    VStack(spacing: 3) {
                        Image(systemName: item.icon)
                            .font(.system(size: 20, weight: .bold))
                        Text(item.title.uppercased())
                            .font(NeoTheme.Typography.tab)
                    }
                    .frame(maxWidth: .infinity)
                    .frame(height: 56)
                    .foregroundColor(selection == item.id ? NeoTheme.Colors.accent : NeoTheme.Colors.textSecondary)
                    .contentShape(Rectangle())
                }
                .buttonStyle(PlainButtonStyle())

                if item.id != items.last?.id {
                    NeoDivider()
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
    VStack {
        Spacer()
        NeoBottomBar(
            items: [
                NeoBottomBarItem(id: "notes", icon: "note.text", title: "Notes"),
                NeoBottomBarItem(id: "folders", icon: "folder", title: "Folders"),
                NeoBottomBarItem(id: "settings", icon: "gearshape", title: "Settings"),
            ],
            selection: .constant("notes")
        )
    }
    .background(NeoTheme.Colors.background)
    .ignoresSafeArea(edges: .bottom)
}
