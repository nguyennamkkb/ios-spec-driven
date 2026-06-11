import SwiftUI

struct NeoLinePoint: Identifiable {
    let id: String
    let label: String
    let value: Double

    init(label: String, value: Double) {
        self.id = label
        self.label = label
        self.value = value
    }
}

struct NeoLineChart: View {
    let title: String?
    let points: [NeoLinePoint]
    let lineColor: Color
    let showPoints: Bool

    init(
        title: String? = nil,
        points: [NeoLinePoint],
        lineColor: Color = NeoTheme.Colors.accent,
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
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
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
                    .overlay(
                        LineShape(
                            points: points.map { $0.value },
                            maxValue: maxValue,
                            stepX: stepX,
                            chartHeight: chartHeight
                        )
                        .stroke(NeoTheme.Colors.border, lineWidth: 1)
                        .offset(x: 1, y: 1)
                        .opacity(0.3)
                    )

                    if showPoints {
                        ForEach(Array(points.enumerated()), id: \.element.id) { index, point in
                            Circle()
                                .fill(NeoTheme.Colors.surface)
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
                                .font(.system(size: 8, weight: .bold))
                                .foregroundColor(NeoTheme.Colors.textSecondary)
                                .position(
                                    x: stepX * CGFloat(index) + (points.count == 1 ? chartWidth / 2 : 0),
                                    y: chartHeight + 12
                                )
                        }
                    }
                }
            }
            .frame(height: 140)
            .padding(NeoTheme.Spacing.sm)
            .background(NeoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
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
    NeoLineChart(
        title: "Productivity",
        points: [
            NeoLinePoint(label: "Mon", value: 3),
            NeoLinePoint(label: "Tue", value: 7),
            NeoLinePoint(label: "Wed", value: 5),
            NeoLinePoint(label: "Thu", value: 9),
            NeoLinePoint(label: "Fri", value: 6),
            NeoLinePoint(label: "Sat", value: 4),
            NeoLinePoint(label: "Sun", value: 2),
        ]
    )
    .padding()
    .background(NeoTheme.Colors.background)
}
