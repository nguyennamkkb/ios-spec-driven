import SwiftUI

struct NeoCategoryItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let count: Int?
    let color: Color

    init(id: String = UUID().uuidString, icon: String, title: String, count: Int? = nil, color: Color = NeoTheme.Colors.accent) {
        self.id = id
        self.icon = icon
        self.title = title
        self.count = count
        self.color = color
    }
}

struct NeoCategoryBar: View {
    let items: [NeoCategoryItem]
    @Binding var selection: String?

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: NeoTheme.Spacing.md) {
                ForEach(items) { item in
                    Button(action: { selection = item.id }) {
                        VStack(spacing: NeoTheme.Spacing.xs) {
                            ZStack {
                                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                    .fill(selection == item.id ? item.color : NeoTheme.Colors.surface)
                                    .frame(width: 56, height: 56)
                                    .overlay(
                                        RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                            .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                                    )

                                Image(systemName: item.icon)
                                    .font(.system(size: 22, weight: .bold))
                                    .foregroundColor(selection == item.id ? NeoTheme.Colors.surface : item.color)
                            }

                            Text(item.title.uppercased())
                                .font(.system(size: 10, weight: .black))
                                .foregroundColor(selection == item.id ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.textSecondary)
                                .lineLimit(1)

                            if let count = item.count {
                                Text("\(count)")
                                    .font(.system(size: 9, weight: .bold))
                                    .foregroundColor(NeoTheme.Colors.muted)
                            }
                        }
                        .frame(width: 64)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
            .padding(.horizontal, 1)
        }
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.lg) {
        NeoCategoryBar(
            items: [
                NeoCategoryItem(icon: "note.text", title: "All", count: 24, color: NeoTheme.Colors.accent),
                NeoCategoryItem(icon: "person", title: "Work", count: 12, color: NeoTheme.Colors.accent),
                NeoCategoryItem(icon: "heart", title: "Personal", count: 8, color: NeoTheme.Colors.colorSuccess),
                NeoCategoryItem(icon: "lightbulb", title: "Ideas", count: 5, color: NeoTheme.Colors.colorWarning),
                NeoCategoryItem(icon: "archivebox", title: "Archive", count: 3, color: NeoTheme.Colors.muted),
                NeoCategoryItem(icon: "star", title: "Favorites", count: 7, color: NeoTheme.Colors.destructive),
            ],
            selection: .constant("All")
        )
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
