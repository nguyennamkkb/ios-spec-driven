import SwiftUI

struct AuroraSkeleton: View {
    var body: some View {
        AuroraCard {
            VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
                HStack {
                    RoundedRectangle(cornerRadius: 8)
                        .fill(AuroraTheme.Colors.border.opacity(0.2))
                        .frame(width: 160, height: 20)
                    Spacer()
                    RoundedRectangle(cornerRadius: 8)
                        .fill(AuroraTheme.Colors.border.opacity(0.2))
                        .frame(width: 16, height: 16)
                }

                RoundedRectangle(cornerRadius: 8)
                    .fill(AuroraTheme.Colors.border.opacity(0.15))
                    .frame(height: 34)

                HStack {
                    RoundedRectangle(cornerRadius: 8)
                        .fill(AuroraTheme.Colors.border.opacity(0.2))
                        .frame(width: 50, height: 18)
                    RoundedRectangle(cornerRadius: 8)
                        .fill(AuroraTheme.Colors.border.opacity(0.2))
                        .frame(width: 60, height: 18)
                    Spacer()
                    RoundedRectangle(cornerRadius: 8)
                        .fill(AuroraTheme.Colors.border.opacity(0.2))
                        .frame(width: 80, height: 18)
                }
            }
        }
    }
}

struct AuroraSkeletonList: View {
    let count: Int

    init(count: Int = 5) {
        self.count = count
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.md) {
            ForEach(0..<count, id: \.self) { _ in
                AuroraSkeleton()
            }
        }
    }
}

#Preview {
    AuroraSkeletonList(count: 3)
        .padding()
        .background(AuroraTheme.Colors.background)
}
