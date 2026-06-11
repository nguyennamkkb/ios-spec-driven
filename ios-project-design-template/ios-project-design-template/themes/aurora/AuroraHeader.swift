import SwiftUI

struct AuroraHeaderAction: Identifiable {
    let id: String
    let icon: String
    let action: () -> Void

    init(icon: String, action: @escaping () -> Void = {}) {
        self.id = UUID().uuidString
        self.icon = icon
        self.action = action
    }
}

struct AuroraHeader: View {
    let title: String
    let subtitle: String?
    let leading: [AuroraHeaderAction]
    let trailing: [AuroraHeaderAction]
    let border: Bool

    init(
        title: String,
        subtitle: String? = nil,
        leading: [AuroraHeaderAction] = [],
        trailing: [AuroraHeaderAction] = [],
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
            HStack(spacing: AuroraTheme.Spacing.xs) {
                ForEach(leading) { item in
                    Button(action: item.action) {
                        Image(systemName: item.icon)
                            .font(.system(size: 18, weight: .bold))
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: 8)
                                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
                Spacer()
            }

            VStack(spacing: 1) {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.heading)
                    .foregroundColor(AuroraTheme.Colors.textPrimary)
                    .lineLimit(1)

                if let subtitle {
                    Text(subtitle)
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                }
            }

            HStack(spacing: AuroraTheme.Spacing.xs) {
                Spacer()
                ForEach(trailing) { item in
                    Button(action: item.action) {
                        Image(systemName: item.icon)
                            .font(.system(size: 18, weight: .bold))
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: 8)
                                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
        }
        .padding(.horizontal, AuroraTheme.Spacing.md)
        .frame(height: 56)
        .background(.ultraThinMaterial)
        .overlay(
            Rectangle()
                .fill(AuroraTheme.Colors.glassBorder)
                .frame(height: border ? AuroraTheme.Border.width : 0),
            alignment: .bottom
        )
    }
}

#Preview {
    VStack {
        AuroraHeader(
            title: "Notes",
            subtitle: "12 notes",
            leading: [AuroraHeaderAction(icon: "line.3.horizontal")],
            trailing: [AuroraHeaderAction(icon: "magnifyingglass"), AuroraHeaderAction(icon: "plus")]
        )

        AuroraHeader(
            title: "Settings",
            leading: [AuroraHeaderAction(icon: "chevron.left")],
            trailing: [AuroraHeaderAction(icon: "gearshape.fill")],
            border: false
        )
    }
    .background(AuroraTheme.Colors.background)
}
