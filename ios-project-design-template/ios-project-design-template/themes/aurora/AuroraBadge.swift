import SwiftUI

struct AuroraBadge: View {
    let count: Int

    init(_ count: Int) {
        self.count = count
    }

    var body: some View {
        if count > 0 {
            Text(count > 99 ? "99+" : "\(count)")
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.surface)
                .padding(.horizontal, 6)
                .padding(.vertical, 2)
                .background(
                    AuroraTheme.Colors.destructive
                        .opacity(0.85)
                )
                .overlay(
                    Capsule()
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
                )
                .clipShape(Capsule())
        }
    }
}

#Preview {
    HStack(spacing: AuroraTheme.Spacing.md) {
        AuroraBadge(3)
        AuroraBadge(12)
        AuroraBadge(100)
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
