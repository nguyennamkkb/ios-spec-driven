import SwiftUI

struct AuroraCategoryItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let count: Int?
    let color: Color

    init(id: String = UUID().uuidString, icon: String, title: String, count: Int? = nil, color: Color = AuroraTheme.Colors.accent) {
        self.id = id
        self.icon = icon
        self.title = title
        self.count = count
        self.color = color
    }
}

struct AuroraCategoryBar: View {
    let items: [AuroraCategoryItem]
    @Binding var selection: String?

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: AuroraTheme.Spacing.md) {
                ForEach(items) { item in
                    Button(action: { selection = item.id }) {
                        VStack(spacing: AuroraTheme.Spacing.xs) {
                            ZStack {
                                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                    .fill(selection == item.id ? item.color : AuroraTheme.Colors.surface)
                                    .frame(width: 56, height: 56)
                                    .overlay(
                                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                                            .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                                    )

                                Image(systemName: item.icon)
                                    .font(.system(size: 22, weight: .bold))
                                    .foregroundColor(selection == item.id ? AuroraTheme.Colors.surface : item.color)
                            }

                            Text(item.title.uppercased())
                                .font(.system(size: 10, weight: .black))
                                .foregroundColor(selection == item.id ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.textSecondary)
                                .lineLimit(1)

                            if let count = item.count {
                                Text("\(count)")
                                    .font(.system(size: 9, weight: .bold))
                                    .foregroundColor(AuroraTheme.Colors.muted)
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
    VStack(spacing: AuroraTheme.Spacing.lg) {
        AuroraCategoryBar(
            items: [
                AuroraCategoryItem(icon: "note.text", title: "All", count: 24, color: AuroraTheme.Colors.accent),
                AuroraCategoryItem(icon: "person", title: "Work", count: 12, color: AuroraTheme.Colors.accent),
                AuroraCategoryItem(icon: "heart", title: "Personal", count: 8, color: AuroraTheme.Colors.colorSuccess),
                AuroraCategoryItem(icon: "lightbulb", title: "Ideas", count: 5, color: AuroraTheme.Colors.colorWarning),
                AuroraCategoryItem(icon: "archivebox", title: "Archive", count: 3, color: AuroraTheme.Colors.muted),
                AuroraCategoryItem(icon: "star", title: "Favorites", count: 7, color: AuroraTheme.Colors.destructive),
            ],
            selection: .constant("All")
        )
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
