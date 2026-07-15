import SwiftUI

struct BentoHeaderAction: Identifiable {
    let id: String
    let icon: String
    let action: () -> Void

    init(icon: String, action: @escaping () -> Void = {}) {
        self.id = UUID().uuidString
        self.icon = icon
        self.action = action
    }
}

struct BentoHeader: View {
    let title: String
    let subtitle: String?
    let leading: [BentoHeaderAction]
    let trailing: [BentoHeaderAction]
    let border: Bool

    init(
        title: String,
        subtitle: String? = nil,
        leading: [BentoHeaderAction] = [],
        trailing: [BentoHeaderAction] = [],
        border: Bool = true
    ) {
        self.title = title
        self.subtitle = subtitle
        self.leading = leading
        self.trailing = trailing
        self.border = border
    }

    var body: some View {
        ZStack {
            HStack(spacing: BentoTheme.Spacing.xs) {
                ForEach(leading) { item in
                    Button(action: item.action) {
                        Image(systemName: item.icon)
                            .font(.system(size: 18, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: 8)
                                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
                Spacer()
            }

            VStack(spacing: 1) {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.heading)
                    .foregroundColor(BentoTheme.Colors.textPrimary)
                    .lineLimit(1)

                if let subtitle {
                    Text(subtitle)
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                }
            }

            HStack(spacing: BentoTheme.Spacing.xs) {
                Spacer()
                ForEach(trailing) { item in
                    Button(action: item.action) {
                        Image(systemName: item.icon)
                            .font(.system(size: 18, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.textPrimary)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: 8)
                                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
        }
        .padding(.horizontal, BentoTheme.Spacing.md)
        .frame(height: 56)
        .background(BentoTheme.Colors.surface)
        .overlay(
            Rectangle()
                .fill(BentoTheme.Colors.border)
                .frame(height: border ? BentoTheme.Border.width : 0),
            alignment: .bottom
        )
    }
}

#Preview {
    VStack {
        BentoHeader(
            title: "Notes",
            subtitle: "12 notes",
            leading: [BentoHeaderAction(icon: "line.3.horizontal")],
            trailing: [BentoHeaderAction(icon: "magnifyingglass"), BentoHeaderAction(icon: "plus")]
        )

        BentoHeader(
            title: "Settings",
            leading: [BentoHeaderAction(icon: "chevron.left")],
            trailing: [BentoHeaderAction(icon: "gearshape.fill")],
            border: false
        )
    }
    .background(BentoTheme.Colors.background)
}
