import SwiftUI

struct BentoProgress: View {
    let progress: Double
    let showLabel: Bool

    init(
        _ progress: Double,
        showLabel: Bool = false
    ) {
        self.progress = progress
        self.showLabel = showLabel
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.xs) {
            GeometryReader { geo in
                ZStack(alignment: .leading) {
                    Rectangle()
                        .stroke(BentoTheme.Colors.border.opacity(0.15), lineWidth: 1.0)

                    Rectangle()
                        .fill(BentoTheme.Colors.accent)
                        .frame(width: geo.size.width * min(max(progress, 0), 1))
                }
            }
            .frame(height: 10)
            .overlay(
                Rectangle()
                    .stroke(BentoTheme.Colors.border, lineWidth: 1)
            )

            if showLabel {
                Text("\(Int(progress * 100))%")
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
                    .frame(maxWidth: .infinity, alignment: .trailing)
            }
        }
    }
}

struct BentoProgressIndeterminate: View {
    @State private var offset: CGFloat = -100

    var body: some View {
        GeometryReader { geo in
            Rectangle()
                .fill(BentoTheme.Colors.accent)
                .frame(width: geo.size.width * 0.3)
                .offset(x: offset)
                .overlay(
                    Rectangle()
                        .stroke(BentoTheme.Colors.border, lineWidth: 1)
                )
                .onAppear {
                    withAnimation(.linear(duration: 1.2).repeatForever(autoreverses: false)) {
                        offset = geo.size.width + 100
                    }
                }
        }
        .frame(height: 10)
        .background(BentoTheme.Colors.border.opacity(0.15))
        .overlay(
            Rectangle()
                .stroke(BentoTheme.Colors.border, lineWidth: 1)
        )
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.lg) {
        BentoProgress(0.25, showLabel: true)
        BentoProgress(0.5)
        BentoProgress(0.85, showLabel: true)
        BentoProgressIndeterminate()
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
