import SwiftUI

struct AuroraMiniChartPoint: Identifiable {
    let id: String
    let label: String
    let value: Double

    init(label: String, value: Double) {
        self.id = label
        self.label = label
        self.value = value
    }
}

struct AuroraMiniChartCard: View {
    let title: String
    let value: String
    let points: [AuroraMiniChartPoint]
    let color: Color

    init(title: String, value: String, points: [AuroraMiniChartPoint], color: Color = AuroraTheme.Colors.accent) {
        self.title = title
        self.value = value
        self.points = points
        self.color = color
    }

    private var maxValue: Double {
        points.map(\.value).max() ?? 1
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            Text(title.uppercased())
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textTertiary)

            Text(value)
                .font(AuroraDesignTokens.Typography.largeNumber)
                .foregroundColor(AuroraTheme.Colors.textPrimary)

            GeometryReader { geo in
                let stepX = points.count > 1 ? geo.size.width / CGFloat(points.count - 1) : geo.size.width / 2
                let height = geo.size.height

                ZStack(alignment: .bottom) {
                    ForEach(Array(points.enumerated()), id: \.element.id) { index, point in
                        if index < points.count - 1 {
                            Path { path in
                                let x1 = stepX * CGFloat(index)
                                let y1 = height * (1 - CGFloat(points[index].value / maxValue))
                                let x2 = stepX * CGFloat(index + 1)
                                let y2 = height * (1 - CGFloat(points[index + 1].value / maxValue))
                                path.move(to: CGPoint(x: x1, y: y1))
                                path.addLine(to: CGPoint(x: x2, y: y2))
                            }
                            .stroke(color, lineWidth: 2)
                        }
                    }

                    HStack(spacing: 0) {
                        ForEach(points) { point in
                            Text(point.label.uppercased())
                                .font(AuroraTheme.Typography.caption)
                                .foregroundColor(AuroraTheme.Colors.textTertiary)
                                .frame(maxWidth: .infinity)
                        }
                    }
                    .frame(maxWidth: .infinity)
                    .offset(y: 12)
                }
            }
            .frame(height: 40)
        }
        .padding(AuroraTheme.Spacing.md)
        .auroraCard()
    }
}

#Preview {
    AuroraMiniChartCard(
        title: "Sales This Week",
        value: "$8,430",
        points: [
            AuroraMiniChartPoint(label: "Mon", value: 3),
            AuroraMiniChartPoint(label: "Tue", value: 7),
            AuroraMiniChartPoint(label: "Wed", value: 5),
            AuroraMiniChartPoint(label: "Thu", value: 9),
            AuroraMiniChartPoint(label: "Fri", value: 6),
            AuroraMiniChartPoint(label: "Sat", value: 4),
            AuroraMiniChartPoint(label: "Sun", value: 2),
        ]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
