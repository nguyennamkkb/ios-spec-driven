import SwiftUI

struct AuroraLinePoint: Identifiable {
    let id: String
    let label: String
    let value: Double

    init(label: String, value: Double) {
        self.id = label
        self.label = label
        self.value = value
    }
}

struct AuroraLineChart: View {
    let title: String?
    let points: [AuroraLinePoint]
    let lineColor: Color
    let showPoints: Bool

    init(
        title: String? = nil,
        points: [AuroraLinePoint],
        lineColor: Color = AuroraTheme.Colors.accent,
        showPoints: Bool = true
    ) {
        self.title = title
        self.points = points
        self.lineColor = lineColor
        self.showPoints = showPoints
    }

    private var maxValue: Double {
        points.map(\.value).max() ?? 1
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            GeometryReader { geo in
                let chartWidth = geo.size.width
                let chartHeight = geo.size.height - 24
                let stepX = points.count > 1 ? chartWidth / CGFloat(points.count - 1) : chartWidth

                ZStack {
                    LineShape(
                        points: points.map { $0.value },
                        maxValue: maxValue,
                        stepX: stepX,
                        chartHeight: chartHeight
                    )
                    .stroke(lineColor, lineWidth: 2.5)

                    if showPoints {
                        ForEach(Array(points.enumerated()), id: \.element.id) { index, point in
                            Circle()
                                .fill(.white.opacity(0.9))
                                .frame(width: 10, height: 10)
                                .overlay(
                                    Circle()
                                        .stroke(lineColor, lineWidth: 2.5)
                                )
                                .position(
                                    x: stepX * CGFloat(index) + (points.count == 1 ? chartWidth / 2 : 0),
                                    y: CGFloat(1 - point.value / maxValue) * chartHeight
                                )

                            Text(point.label.uppercased())
                                .font(AuroraTheme.Typography.caption)
                                .foregroundColor(AuroraTheme.Colors.textSecondary)
                                .position(
                                    x: stepX * CGFloat(index) + (points.count == 1 ? chartWidth / 2 : 0),
                                    y: chartHeight + 12
                                )
                        }
                    }
                }
            }
            .frame(height: 140)
            .padding(AuroraTheme.Spacing.sm)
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

private struct LineShape: Shape {
    let points: [Double]
    let maxValue: Double
    let stepX: CGFloat
    let chartHeight: CGFloat

    func path(in rect: CGRect) -> Path {
        Path { path in
            guard !points.isEmpty else { return }

            let startX: CGFloat = points.count == 1 ? rect.midX : 0
            let firstY = CGFloat(1 - points[0] / maxValue) * chartHeight
            path.move(to: CGPoint(x: startX, y: firstY))

            for i in 1..<points.count {
                let x = stepX * CGFloat(i)
                let y = CGFloat(1 - points[i] / maxValue) * chartHeight
                path.addLine(to: CGPoint(x: x, y: y))
            }
        }
    }
}

#Preview {
    AuroraLineChart(
        title: "Productivity",
        points: [
            AuroraLinePoint(label: "Mon", value: 3),
            AuroraLinePoint(label: "Tue", value: 7),
            AuroraLinePoint(label: "Wed", value: 5),
            AuroraLinePoint(label: "Thu", value: 9),
            AuroraLinePoint(label: "Fri", value: 6),
            AuroraLinePoint(label: "Sat", value: 4),
            AuroraLinePoint(label: "Sun", value: 2),
        ]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
