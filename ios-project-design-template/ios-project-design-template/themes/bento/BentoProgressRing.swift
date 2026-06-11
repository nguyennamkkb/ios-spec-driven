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
                .stroke(BentoTheme.Colors.border.opacity(0.08), lineWidth: lineWidth)

            Circle()
                .trim(from: 0, to: min(max(progress, 0), 1))
                .stroke(color, style: SwiftUI.StrokeStyle(lineWidth: lineWidth, lineCap: .round))
                .rotationEffect(.degrees(-90))
                .overlay(
                    Circle()
                        .trim(from: 0, to: min(max(progress, 0), 1))
                        .stroke(BentoTheme.Colors.border, lineWidth: 1)
                        .rotationEffect(.degrees(-90))
                        .opacity(0.3)
                )

            if showLabel {
                VStack(spacing: 0) {
                    Text("\(Int(progress * 100))")
                        .font(.system(size: size * 0.25, weight: .black))
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                    Text("%")
                        .font(.system(size: size * 0.12, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                }
            }
        }
        .frame(width: size, height: size)
    }
}

struct BentoProgressRing: View {
    let title: String?
    let progress: Double
    let color: Color
    let size: CGFloat
    let lineWidth: CGFloat

    init(
        title: String? = nil,
        progress: Double,
        color: Color = BentoTheme.Colors.accent,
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
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            HStack {
                RingView(progress: progress, color: color, size: size, lineWidth: lineWidth, showLabel: true)
                Spacer()
            }
            .padding(BentoTheme.Spacing.md)
            .background(BentoTheme.Colors.surface)
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
        }
    }
}

struct BentoProgressRingGroup: View {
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
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            HStack(spacing: BentoTheme.Spacing.lg) {
                ForEach(Array(rings.enumerated()), id: \.offset) { _, ring in
                    VStack(spacing: BentoTheme.Spacing.xs) {
                        RingView(
                            progress: ring.progress,
                            color: ring.color,
                            size: 72,
                            lineWidth: 8,
                            showLabel: true
                        )

                        Text(ring.label.uppercased())
                            .font(.system(size: 9, weight: .bold))
                            .foregroundColor(BentoTheme.Colors.textSecondary)
                    }
                    .frame(maxWidth: .infinity)
                }
            }
            .padding(BentoTheme.Spacing.md)
            .background(BentoTheme.Colors.surface)
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
        }
    }
}

#Preview {
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoProgressRing(
            title: "Monthly Goal",
            progress: 0.72,
            color: BentoTheme.Colors.accent
        )

        BentoProgressRingGroup(
            title: "Categories",
            rings: [
                ("Work", 0.85, BentoTheme.Colors.accent),
                ("Personal", 0.45, BentoTheme.Colors.colorSuccess),
                ("Ideas", 0.3, BentoTheme.Colors.colorWarning),
            ]
        )
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
