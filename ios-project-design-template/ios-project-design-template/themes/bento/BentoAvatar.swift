import SwiftUI

struct BentoAvatar: View {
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
                    .foregroundColor(BentoTheme.Colors.accent)
                    .frame(width: size, height: size)
                    .background(BentoTheme.Colors.accentSoft)
            } else {
                Text(initials.uppercased())
                    .font(.system(size: size * 0.35, weight: .black))
                    .foregroundColor(BentoTheme.Colors.surface)
                    .frame(width: size, height: size)
                    .background(BentoTheme.Colors.accent)
            }
        }
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
    }
}

#Preview {
    HStack(spacing: BentoTheme.Spacing.md) {
        BentoAvatar(initials: "JD", size: 48)
        BentoAvatar(initials: "NL", size: 60)
        BentoAvatar(imageName: "person.circle.fill", initials: "ME", size: 48)
        BentoAvatar(initials: "A", size: 32)
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
