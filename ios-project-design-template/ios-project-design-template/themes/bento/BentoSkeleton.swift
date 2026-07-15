import SwiftUI

struct BentoSkeleton: View {
    var body: some View {
        BentoCard {
            VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                HStack {
                    RoundedRectangle(cornerRadius: 4)
                        .fill(BentoTheme.Colors.border.opacity(0.3))
                        .frame(width: 160, height: 20)
                    Spacer()
                    RoundedRectangle(cornerRadius: 4)
                        .fill(BentoTheme.Colors.border.opacity(0.3))
                        .frame(width: 16, height: 16)
                }

                RoundedRectangle(cornerRadius: 4)
                    .fill(BentoTheme.Colors.border.opacity(0.2))
                    .frame(height: 34)

                HStack {
                    RoundedRectangle(cornerRadius: 4)
                        .fill(BentoTheme.Colors.border.opacity(0.3))
                        .frame(width: 50, height: 18)
                    RoundedRectangle(cornerRadius: 4)
                        .fill(BentoTheme.Colors.border.opacity(0.3))
                        .frame(width: 60, height: 18)
                    Spacer()
                    RoundedRectangle(cornerRadius: 4)
                        .fill(BentoTheme.Colors.border.opacity(0.3))
                        .frame(width: 80, height: 18)
                }
            }
        }
    }
}

struct BentoSkeletonList: View {
    let count: Int

    init(count: Int = 5) {
        self.count = count
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.md) {
            ForEach(0..<count, id: \.self) { _ in
                BentoSkeleton()
            }
        }
    }
}

#Preview {
    BentoSkeletonList(count: 3)
        .padding()
        .background(BentoTheme.Colors.background)
}
