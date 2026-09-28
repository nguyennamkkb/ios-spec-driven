import SwiftUI

struct BentoBottomBarItem: Identifiable, Equatable {
    let id: String
    let icon: String
    let title: String
}

struct BentoBottomBar: View {
    let items: [BentoBottomBarItem]
    @Binding var selection: String

    var body: some View {
        HStack(spacing: 0) {
            ForEach(items) { item in
                Button(action: { selection = item.id }) {
                    VStack(spacing: 3) {
                        Image(systemName: item.icon)
                            .font(.system(size: 20, weight: .bold))
                        Text(item.title.uppercased())
                            .font(BentoTheme.Typography.tab)
                    }
                    .frame(maxWidth: .infinity)
                    .frame(height: 56)
                    .foregroundColor(selection == item.id ? BentoTheme.Colors.accent : BentoTheme.Colors.textSecondary)
                    .contentShape(Rectangle())
                }
                .buttonStyle(PlainButtonStyle())

                if item.id != items.last?.id {
                    BentoDivider()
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
    VStack {
        Spacer()
        BentoBottomBar(
            items: [
                BentoBottomBarItem(id: "notes", icon: "note.text", title: "Notes"),
                BentoBottomBarItem(id: "folders", icon: "folder", title: "Folders"),
                BentoBottomBarItem(id: "settings", icon: "gearshape", title: "Settings"),
            ],
            selection: .constant("notes")
        )
    }
    .background(BentoTheme.Colors.background)
    .ignoresSafeArea(edges: .bottom)
}
