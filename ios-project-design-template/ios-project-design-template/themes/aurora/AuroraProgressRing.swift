import SwiftUI

private struct RingView: View {
    let progress: Double
    let color: Color
    let size: CGFloat
    let lineWidth: CGFloat
    let showLabel: Bool

    var body: some View {
        ZStack {
            Circle()
                .stroke(AuroraTheme.Colors.border.opacity(0.08), lineWidth: lineWidth)

            Circle()
                .trim(from: 0, to: min(max(progress, 0), 1))
                .stroke(color, style: SwiftUI.StrokeStyle(lineWidth: lineWidth, lineCap: .round))
                .rotationEffect(.degrees(-90))

            if showLabel {
                VStack(spacing: 0) {
                    Text("\(Int(progress * 100))")
                        .font(AuroraTheme.Typography.heading)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text("%")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                }
            }
        }
        .frame(width: size, height: size)
    }
}

struct AuroraProgressRing: View {
    let title: String?
    let progress: Double
    let color: Color
    let size: CGFloat
    let lineWidth: CGFloat

    init(
        title: String? = nil,
        progress: Double,
        color: Color = AuroraTheme.Colors.accent,
        size: CGFloat = 120,
        lineWidth: CGFloat = 12
    ) {
        self.title = title
        self.progress = progress
        self.color = color
        self.size = size
        self.lineWidth = lineWidth
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            HStack {
                RingView(progress: progress, color: color, size: size, lineWidth: lineWidth, showLabel: true)
                Spacer()
            }
            .padding(AuroraTheme.Spacing.md)
            .background(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .fill(AuroraTheme.Colors.glassBackground)
                    .background(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                            .fill(.ultraThinMaterial)
                    )
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
            )
            .shadow(color: AuroraDesignTokens.Shadow.card, radius: 12, x: 0, y: 4)
        }
    }
}

struct AuroraProgressRingGroup: View {
    let title: String?
    let rings: [(label: String, progress: Double, color: Color)]

    init(
        title: String? = nil,
        rings: [(label: String, progress: Double, color: Color)]
    ) {
        self.title = title
        self.rings = rings
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            HStack(spacing: AuroraTheme.Spacing.lg) {
                ForEach(Array(rings.enumerated()), id: \.offset) { _, ring in
                    VStack(spacing: AuroraTheme.Spacing.xs) {
                        RingView(
                            progress: ring.progress,
                            color: ring.color,
                            size: 72,
                            lineWidth: 8,
                            showLabel: true
                        )

                        Text(ring.label.uppercased())
                            .font(AuroraTheme.Typography.caption)
                            .foregroundColor(AuroraTheme.Colors.textSecondary)
                    }
                    .frame(maxWidth: .infinity)
                }
            }
            .padding(AuroraTheme.Spacing.md)
            .auroraCard()
        }
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraProgressRing(
            title: "Monthly Goal",
            progress: 0.72,
            color: AuroraTheme.Colors.accent
        )

        AuroraProgressRingGroup(
            title: "Categories",
            rings: [
                ("Work", 0.85, AuroraTheme.Colors.accent),
                ("Personal", 0.45, AuroraTheme.Colors.colorSuccess),
                ("Ideas", 0.3, AuroraTheme.Colors.colorWarning),
            ]
        )
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
