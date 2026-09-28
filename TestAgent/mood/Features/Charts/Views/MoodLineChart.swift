import SwiftUI

struct MoodLineChart: View {
    let dataPoints: [DayMoodPoint]

    @State private var animateChart: Bool = false

    var body: some View {
        GeometryReader { geo in
            let width = geo.size.width
            let height = geo.size.height
            let chartRect = CGRect(x: 32, y: 16, width: max(width - 42, 0), height: max(height - 48, 0))

            ZStack(alignment: .topLeading) {
                yAxisLabels(chartRect: chartRect)
                gridLines(chartRect: chartRect)
                gradientFill(chartRect: chartRect)
                linePath(chartRect: chartRect)
                dataPointCircles(chartRect: chartRect)
                xAxisLabels(chartRect: chartRect)
            }
            .onAppear { animateChart = true }
        }
    }

    private func yAxisLabels(chartRect: CGRect) -> some View {
        VStack(alignment: .leading, spacing: chartRect.height / 4 - 6) {
            ForEach([5, 4, 3, 2, 1], id: \.self) { i in
                Text("\(i)")
                    .font(AppTokens.Font.caption2())
                    .foregroundColor(Color.appTextTertiary)
            }
        }
        .position(x: 12, y: chartRect.midY + 4)
    }

    private func gridLines(chartRect: CGRect) -> some View {
        ForEach(1..<5, id: \.self) { level in
            let y = chartRect.maxY - CGFloat(level - 1) * (chartRect.height / 4)
            Path { path in
                path.move(to: CGPoint(x: chartRect.minX, y: y))
                path.addLine(to: CGPoint(x: chartRect.maxX, y: y))
            }
            .stroke(Color.appBorder.opacity(0.5), style: StrokeStyle(lineWidth: 0.5, dash: [4, 4]))
        }
    }

    private func gradientFill(chartRect: CGRect) -> some View {
        let validPoints = dataPoints.enumerated().compactMap { index, point -> (Int, CGFloat, CGFloat)? in
            guard let mood = point.averageMood else { return nil }
            let x = chartRect.minX + CGFloat(index) * (chartRect.width / 6)
            let y = chartRect.maxY - CGFloat(mood - 1) * (chartRect.height / 4)
            return (index, x, y)
        }
        guard validPoints.count >= 2 else { return AnyView(EmptyView()) }

        var path = Path()
        path.move(to: CGPoint(x: validPoints[0].1, y: chartRect.maxY))
        for (_, x, y) in validPoints {
            path.addLine(to: CGPoint(x: x, y: y))
        }
        if let last = validPoints.last {
            path.addLine(to: CGPoint(x: last.1, y: chartRect.maxY))
        }
        path.closeSubpath()

        return AnyView(
            path
                .fill(LinearGradient(
                    gradient: Gradient(colors: [Color.appAccent.opacity(0.2), Color.appAccent.opacity(0.02)]),
                    startPoint: .top,
                    endPoint: .bottom
                ))
                .opacity(animateChart ? 1 : 0)
                .animation(.easeInOut(duration: 0.6), value: animateChart)
        )
    }

    private func linePath(chartRect: CGRect) -> some View {
        let points = dataPoints.enumerated().compactMap { index, point -> CGPoint? in
            guard let mood = point.averageMood else { return nil }
            let x = chartRect.minX + CGFloat(index) * (chartRect.width / 6)
            let y = chartRect.maxY - CGFloat(mood - 1) * (chartRect.height / 4)
            return CGPoint(x: x, y: y)
        }
        guard points.count >= 2 else { return AnyView(EmptyView()) }

        var path = Path()
        path.move(to: points[0])
        for point in points.dropFirst() {
            path.addLine(to: point)
        }

        return AnyView(
            path
                .trim(from: 0, to: animateChart ? 1 : 0)
                .stroke(Color.appAccent, style: StrokeStyle(lineWidth: 2.5, lineCap: .round, lineJoin: .round))
                .animation(.easeInOut(duration: 0.6), value: animateChart)
        )
    }

    private func dataPointCircles(chartRect: CGRect) -> some View {
        ForEach(Array(dataPoints.enumerated()), id: \.element.id) { index, point in
            if let mood = point.averageMood {
                let x = chartRect.minX + CGFloat(index) * (chartRect.width / 6)
                let y = chartRect.maxY - CGFloat(mood - 1) * (chartRect.height / 4)
                Circle()
                    .fill(Color.appMood(Int(mood)))
                    .frame(width: 8, height: 8)
                    .position(x: x, y: y)
                    .scaleEffect(animateChart ? 1 : 0)
                    .animation(AppTokens.Animation.spring.delay(Double(index) * 0.08), value: animateChart)
            }
        }
    }

    private func xAxisLabels(chartRect: CGRect) -> some View {
        HStack(spacing: (chartRect.width - 24) / 6) {
            ForEach(dataPoints) { point in
                Text(point.dayLabel)
                    .font(AppTokens.Font.caption2())
                    .foregroundColor(Color.appTextTertiary)
            }
        }
        .position(x: chartRect.midX + 16, y: chartRect.maxY + 16)
    }
}
