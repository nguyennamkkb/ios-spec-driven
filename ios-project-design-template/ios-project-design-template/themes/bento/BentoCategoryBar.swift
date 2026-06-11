import SwiftUI

struct BentoCategoryItem: Identifiable {
    let id: String
    let icon: String
    let title: String
    let count: Int?
    let color: Color

    init(id: String = UUID().uuidString, icon: String, title: String, count: Int? = nil, color: Color = BentoTheme.Colors.accent) {
        self.id = id
        self.icon = icon
        self.title = title
        self.count = count
        self.color = color
    }
}

struct BentoCategoryBar: View {
    let items: [BentoCategoryItem]
    @Binding var selection: String?

    var body: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: BentoTheme.Spacing.md) {
                ForEach(items) { item in
                    Button(action: { selection = item.id }) {
                        VStack(spacing: BentoTheme.Spacing.xs) {
                            ZStack {
                                RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                                    .fill(selection == item.id ? item.color : BentoTheme.Colors.surface)
                                    .frame(width: 56, height: 56)
                                    .overlay(
                                        RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                                            .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                                    )

                                Image(systemName: item.icon)
                                    .font(.system(size: 22, weight: .bold))
                                    .foregroundColor(selection == item.id ? BentoTheme.Colors.surface : item.color)
                            }

                            Text(item.title.uppercased())
                                .font(.system(size: 10, weight: .black))
                                .foregroundColor(selection == item.id ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.textSecondary)
                                .lineLimit(1)

                            if let count = item.count {
                                Text("\(count)")
                                    .font(.system(size: 9, weight: .bold))
                                    .foregroundColor(BentoTheme.Colors.muted)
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
    VStack(spacing: BentoTheme.Spacing.lg) {
        BentoCategoryBar(
            items: [
                BentoCategoryItem(icon: "note.text", title: "All", count: 24, color: BentoTheme.Colors.accent),
                BentoCategoryItem(icon: "person", title: "Work", count: 12, color: BentoTheme.Colors.accent),
                BentoCategoryItem(icon: "heart", title: "Personal", count: 8, color: BentoTheme.Colors.colorSuccess),
                BentoCategoryItem(icon: "lightbulb", title: "Ideas", count: 5, color: BentoTheme.Colors.colorWarning),
                BentoCategoryItem(icon: "archivebox", title: "Archive", count: 3, color: BentoTheme.Colors.muted),
                BentoCategoryItem(icon: "star", title: "Favorites", count: 7, color: BentoTheme.Colors.destructive),
            ],
            selection: .constant("All")
        )
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
