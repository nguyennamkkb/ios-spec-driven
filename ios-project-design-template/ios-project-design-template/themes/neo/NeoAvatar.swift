import SwiftUI

struct NeoAvatar: View {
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
                    .foregroundColor(NeoTheme.Colors.accent)
                    .frame(width: size, height: size)
                    .background(NeoTheme.Colors.accentSoft)
            } else {
                Text(initials.uppercased())
                    .font(.system(size: size * 0.35, weight: .black))
                    .foregroundColor(NeoTheme.Colors.surface)
                    .frame(width: size, height: size)
                    .background(NeoTheme.Colors.accent)
            }
        }
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }
}

#Preview {
    HStack(spacing: NeoTheme.Spacing.md) {
        NeoAvatar(initials: "JD", size: 48)
        NeoAvatar(initials: "NL", size: 60)
        NeoAvatar(imageName: "person.circle.fill", initials: "ME", size: 48)
        NeoAvatar(initials: "A", size: 32)
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
