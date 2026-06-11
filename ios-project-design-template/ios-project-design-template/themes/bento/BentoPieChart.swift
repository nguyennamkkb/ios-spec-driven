import SwiftUI

struct BentoPieSlice: Identifiable {
    let id: String
    let label: String
    let value: Double
    let color: Color

    init(label: String, value: Double, color: Color) {
        self.id = label
        self.label = label
        self.value = value
        self.color = color
    }
}

struct BentoPieChart: View {
    let title: String?
    let slices: [BentoPieSlice]
    let showLegend: Bool

    private var total: Double {
        slices.map(\.value).reduce(0, +)
    }

    init(
        title: String? = nil,
        slices: [BentoPieSlice],
        showLegend: Bool = true
    ) {
        self.title = title
        self.slices = slices
        self.showLegend = showLegend
    }

    var body: some View {
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            VStack(spacing: BentoTheme.Spacing.lg) {
                pieChart

                if showLegend {
                    legend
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

    private var pieChart: some View {
        ZStack {
            ForEach(Array(slices.enumerated()), id: \.element.id) { index, slice in
                PieShape(
                    startAngle: startAngle(for: index),
                    endAngle: endAngle(for: index)
                )
                .fill(slice.color)
                .overlay(
                    PieShape(
                        startAngle: startAngle(for: index),
                        endAngle: endAngle(for: index)
                    )
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
            }

            Circle()
                .fill(BentoTheme.Colors.surface)
                .frame(width: 50, height: 50)
                .overlay(
                    Circle()
                        .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
                )
        }
        .frame(width: 140, height: 140)
        .frame(maxWidth: .infinity)
    }

    private var legend: some View {
        VStack(spacing: BentoTheme.Spacing.xs) {
            ForEach(slices) { slice in
                HStack(spacing: BentoTheme.Spacing.sm) {
                    RoundedRectangle(cornerRadius: 2)
                        .fill(slice.color)
                        .frame(width: 12, height: 12)
                        .overlay(
                            RoundedRectangle(cornerRadius: 2)
                                .stroke(BentoTheme.Colors.border, lineWidth: 1)
                        )

                    Text(slice.label.uppercased())
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textPrimary)

                    Spacer()

                    Text("\(Int(slice.value))")
                        .font(BentoTheme.Typography.body)
                        .foregroundColor(BentoTheme.Colors.textPrimary)

                    Text("(\(Int(slice.value / total * 100))%)")
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                }
            }
        }
    }

    private func startAngle(for index: Int) -> Double {
        let sum = slices[0..<index].map(\.value).reduce(0, +)
        return (sum / total) * 360 - 90
    }

    private func endAngle(for index: Int) -> Double {
        let sum = slices[0...index].map(\.value).reduce(0, +)
        return (sum / total) * 360 - 90
    }
}

private struct PieShape: Shape {
    let startAngle: Double
    let endAngle: Double

    func path(in rect: CGRect) -> Path {
        Path { path in
            let center = CGPoint(x: rect.midX, y: rect.midY)
            let radius = min(rect.width, rect.height) / 2
            path.move(to: center)
            path.addArc(
                center: center,
                radius: radius,
                startAngle: .degrees(startAngle),
                endAngle: .degrees(endAngle),
                clockwise: false
            )
            path.closeSubpath()
        }
    }
}

#Preview {
    BentoPieChart(
        title: "Categories",
        slices: [
            BentoPieSlice(label: "Work", value: 12, color: BentoTheme.Colors.accent),
            BentoPieSlice(label: "Personal", value: 8, color: BentoTheme.Colors.colorSuccess),
            BentoPieSlice(label: "Ideas", value: 5, color: BentoTheme.Colors.colorWarning),
            BentoPieSlice(label: "Archive", value: 3, color: BentoTheme.Colors.muted),
        ]
    )
    .padding()
    .background(BentoTheme.Colors.background)
}
