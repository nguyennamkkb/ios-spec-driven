import SwiftUI

struct AuroraProgress: View {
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
        VStack(spacing: AuroraTheme.Spacing.xs) {
            GeometryReader { geo in
                ZStack(alignment: .leading) {
                    RoundedRectangle(cornerRadius: 6)
                        .fill(AuroraTheme.Colors.border.opacity(0.12))

                    RoundedRectangle(cornerRadius: 6)
                        .fill(
                            LinearGradient(
                                colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                                startPoint: .leading,
                                endPoint: .trailing
                            )
                        )
                        .frame(width: geo.size.width * min(max(progress, 0), 1))
                }
            }
            .frame(height: 10)
            .clipShape(RoundedRectangle(cornerRadius: 6))
            .overlay(
                RoundedRectangle(cornerRadius: 6)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
            )

            if showLabel {
                Text("\(Int(progress * 100))%")
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
                    .frame(maxWidth: .infinity, alignment: .trailing)
            }
        }
    }
}

struct AuroraProgressIndeterminate: View {
    @State private var offset: CGFloat = -100

    var body: some View {
        GeometryReader { geo in
            RoundedRectangle(cornerRadius: 6)
                .fill(
                    LinearGradient(
                        colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                        startPoint: .leading,
                        endPoint: .trailing
                    )
                )
                .frame(width: geo.size.width * 0.3)
                .offset(x: offset)
                .onAppear {
                    withAnimation(.linear(duration: 1.2).repeatForever(autoreverses: false)) {
                        offset = geo.size.width + 100
                    }
                }
        }
        .frame(height: 10)
        .background(
            RoundedRectangle(cornerRadius: 6)
                .fill(AuroraTheme.Colors.border.opacity(0.12))
        )
        .overlay(
            RoundedRectangle(cornerRadius: 6)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
        )
        .clipShape(RoundedRectangle(cornerRadius: 6))
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.lg) {
        AuroraProgress(0.25, showLabel: true)
        AuroraProgress(0.5)
        AuroraProgress(0.85, showLabel: true)
        AuroraProgressIndeterminate()
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
