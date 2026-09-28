import SwiftUI

struct AuroraAvatar: View {
    let imageName: String?
    let initials: String
    let size: CGFloat

    init(
        imageName: String? = nil,
        initials: String = "?",
        size: CGFloat = 48
    ) {
        self.imageName = imageName
        self.initials = initials
        self.size = size
    }

    var body: some View {
        Group {
            if let imageName {
                Image(systemName: imageName)
                    .font(.system(size: size * 0.4, weight: .bold))
                    .foregroundColor(AuroraTheme.Colors.accent)
                    .frame(width: size, height: size)
                    .background(AuroraTheme.Colors.accentSoft)
            } else {
                Text(initials.uppercased())
                    .font(.system(size: size * 0.35, weight: .black))
                    .foregroundColor(AuroraTheme.Colors.surface)
                    .frame(width: size, height: size)
                    .background(AuroraTheme.Colors.accent)
            }
        }
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
    }
}

#Preview {
    HStack(spacing: AuroraTheme.Spacing.md) {
        AuroraAvatar(initials: "JD", size: 48)
        AuroraAvatar(initials: "NL", size: 60)
        AuroraAvatar(imageName: "person.circle.fill", initials: "ME", size: 48)
        AuroraAvatar(initials: "A", size: 32)
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
