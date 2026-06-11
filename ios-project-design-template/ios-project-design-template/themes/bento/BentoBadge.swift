import SwiftUI

struct BentoBadge: View {
    let count: Int

    init(_ count: Int) {
        self.count = count
    }

    var body: some View {
        if count > 0 {
            Text(count > 99 ? "99+" : "\(count)")
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.surface)
                .padding(.horizontal, 6)
                .padding(.vertical, 2)
                .background(BentoTheme.Colors.destructive)
                .overlay(
                    Capsule()
                        .stroke(BentoTheme.Colors.border, lineWidth: 1)
                )
                .clipShape(Capsule())
        }
    }
}

#Preview {
    HStack(spacing: BentoTheme.Spacing.md) {
        BentoBadge(3)
        BentoBadge(12)
        BentoBadge(100)
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
