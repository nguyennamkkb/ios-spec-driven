import SwiftUI

struct NeoBadge: View {
    let count: Int

    init(_ count: Int) {
        self.count = count
    }

    var body: some View {
        if count > 0 {
            Text(count > 99 ? "99+" : "\(count)")
                .font(.system(size: 11, weight: .bold))
                .foregroundColor(NeoTheme.Colors.surface)
                .padding(.horizontal, 6)
                .padding(.vertical, 2)
                .background(NeoTheme.Colors.destructive)
                .overlay(
                    Capsule()
                        .stroke(NeoTheme.Colors.border, lineWidth: 1)
                )
                .clipShape(Capsule())
        }
    }
}

#Preview {
    HStack(spacing: NeoTheme.Spacing.md) {
        NeoBadge(3)
        NeoBadge(12)
        NeoBadge(100)
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
