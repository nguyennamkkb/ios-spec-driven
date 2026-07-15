import SwiftUI

struct NeoHeaderAction: Identifiable {
    let id: String
    let icon: String
    let action: () -> Void

    init(icon: String, action: @escaping () -> Void = {}) {
        self.id = UUID().uuidString
        self.icon = icon
        self.action = action
    }
}

struct NeoHeader: View {
    let title: String
    let subtitle: String?
    let leading: [NeoHeaderAction]
    let trailing: [NeoHeaderAction]
    let border: Bool

    init(
        title: String,
        subtitle: String? = nil,
        leading: [NeoHeaderAction] = [],
        trailing: [NeoHeaderAction] = [],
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
            HStack(spacing: NeoTheme.Spacing.xs) {
                ForEach(leading) { item in
                    Button(action: item.action) {
                        Image(systemName: item.icon)
                            .font(.system(size: 18, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.textPrimary)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: 8)
                                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
                Spacer()
            }

            VStack(spacing: 1) {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.heading)
                    .foregroundColor(NeoTheme.Colors.textPrimary)
                    .lineLimit(1)

                if let subtitle {
                    Text(subtitle)
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                }
            }

            HStack(spacing: NeoTheme.Spacing.xs) {
                Spacer()
                ForEach(trailing) { item in
                    Button(action: item.action) {
                        Image(systemName: item.icon)
                            .font(.system(size: 18, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.textPrimary)
                            .frame(width: 40, height: 40)
                            .overlay(
                                RoundedRectangle(cornerRadius: 8)
                                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                            )
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
        }
        .padding(.horizontal, NeoTheme.Spacing.md)
        .frame(height: 56)
        .background(NeoTheme.Colors.surface)
        .overlay(
            Rectangle()
                .fill(NeoTheme.Colors.border)
                .frame(height: border ? NeoTheme.Border.width : 0),
            alignment: .bottom
        )
    }
}

#Preview {
    VStack {
        NeoHeader(
            title: "Notes",
            subtitle: "12 notes",
            leading: [NeoHeaderAction(icon: "line.3.horizontal")],
            trailing: [NeoHeaderAction(icon: "magnifyingglass"), NeoHeaderAction(icon: "plus")]
        )

        NeoHeader(
            title: "Settings",
            leading: [NeoHeaderAction(icon: "chevron.left")],
            trailing: [NeoHeaderAction(icon: "gearshape.fill")],
            border: false
        )
    }
    .background(NeoTheme.Colors.background)
}
