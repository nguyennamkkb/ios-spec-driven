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
                .stroke(NeoTheme.Colors.border.opacity(0.15), lineWidth: lineWidth)

            Circle()
                .trim(from: 0, to: min(max(progress, 0), 1))
                .stroke(color, style: SwiftUI.StrokeStyle(lineWidth: lineWidth, lineCap: .round))
                .rotationEffect(.degrees(-90))
                .overlay(
                    Circle()
                        .trim(from: 0, to: min(max(progress, 0), 1))
                        .stroke(NeoTheme.Colors.border, lineWidth: 1)
                        .rotationEffect(.degrees(-90))
                        .opacity(0.3)
                )

            if showLabel {
                VStack(spacing: 0) {
                    Text("\(Int(progress * 100))")
                        .font(.system(size: size * 0.25, weight: .black))
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                    Text("%")
                        .font(.system(size: size * 0.12, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                }
            }
        }
        .frame(width: size, height: size)
    }
}

struct NeoProgressRing: View {
    let title: String?
    let progress: Double
    let color: Color
    let size: CGFloat
    let lineWidth: CGFloat

    init(
        title: String? = nil,
        progress: Double,
        color: Color = NeoTheme.Colors.accent,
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
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            HStack {
                RingView(progress: progress, color: color, size: size, lineWidth: lineWidth, showLabel: true)
                Spacer()
            }
            .padding(NeoTheme.Spacing.md)
            .background(NeoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
        }
    }
}

struct NeoProgressRingGroup: View {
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
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            HStack(spacing: NeoTheme.Spacing.lg) {
                ForEach(Array(rings.enumerated()), id: \.offset) { _, ring in
                    VStack(spacing: NeoTheme.Spacing.xs) {
                        RingView(
                            progress: ring.progress,
                            color: ring.color,
                            size: 72,
                            lineWidth: 8,
                            showLabel: true
                        )

                        Text(ring.label.uppercased())
                            .font(.system(size: 9, weight: .bold))
                            .foregroundColor(NeoTheme.Colors.textSecondary)
                    }
                    .frame(maxWidth: .infinity)
                }
            }
            .padding(NeoTheme.Spacing.md)
            .background(NeoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
            )
        }
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoProgressRing(
            title: "Monthly Goal",
            progress: 0.72,
            color: NeoTheme.Colors.accent
        )

        NeoProgressRingGroup(
            title: "Categories",
            rings: [
                ("Work", 0.85, NeoTheme.Colors.accent),
                ("Personal", 0.45, NeoTheme.Colors.colorSuccess),
                ("Ideas", 0.3, NeoTheme.Colors.colorWarning),
            ]
        )
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
