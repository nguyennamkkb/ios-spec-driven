import SwiftUI

struct BentoLinePoint: Identifiable {
    let id: String
    let label: String
    let value: Double

    init(label: String, value: Double) {
        self.id = label
        self.label = label
        self.value = value
    }
}

struct BentoLineChart: View {
    let title: String?
    let points: [BentoLinePoint]
    let lineColor: Color
    let showPoints: Bool

    init(
        title: String? = nil,
        points: [BentoLinePoint],
        lineColor: Color = BentoTheme.Colors.accent,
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
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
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
                                .fill(BentoTheme.Colors.surface)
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
                                .font(BentoTheme.Typography.caption)
                                .foregroundColor(BentoTheme.Colors.textSecondary)
                                .position(
                                    x: stepX * CGFloat(index) + (points.count == 1 ? chartWidth / 2 : 0),
                                    y: chartHeight + 12
                                )
                        }
                    }
                }
            }
            .frame(height: 140)
            .padding(BentoTheme.Spacing.sm)
            .background(BentoTheme.Colors.surface)
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
            )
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
    BentoLineChart(
        title: "Productivity",
        points: [
            BentoLinePoint(label: "Mon", value: 3),
            BentoLinePoint(label: "Tue", value: 7),
            BentoLinePoint(label: "Wed", value: 5),
            BentoLinePoint(label: "Thu", value: 9),
            BentoLinePoint(label: "Fri", value: 6),
            BentoLinePoint(label: "Sat", value: 4),
            BentoLinePoint(label: "Sun", value: 2),
        ]
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
