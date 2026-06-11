import SwiftUI

struct NeoPieSlice: Identifiable {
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

struct NeoPieChart: View {
    let title: String?
    let slices: [NeoPieSlice]
    let showLegend: Bool

    private var total: Double {
        slices.map(\.value).reduce(0, +)
    }

    init(
        title: String? = nil,
        slices: [NeoPieSlice],
        showLegend: Bool = true
    ) {
        self.title = title
        self.slices = slices
        self.showLegend = showLegend
    }

    var body: some View {
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            VStack(spacing: NeoTheme.Spacing.lg) {
                pieChart

                if showLegend {
                    legend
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
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                )
            }

            Circle()
                .fill(NeoTheme.Colors.surface)
                .frame(width: 50, height: 50)
                .overlay(
                    Circle()
                        .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                )
        }
        .frame(width: 140, height: 140)
        .frame(maxWidth: .infinity)
    }

    private var legend: some View {
        VStack(spacing: NeoTheme.Spacing.xs) {
            ForEach(slices) { slice in
                HStack(spacing: NeoTheme.Spacing.sm) {
                    RoundedRectangle(cornerRadius: 2)
                        .fill(slice.color)
                        .frame(width: 12, height: 12)
                        .overlay(
                            RoundedRectangle(cornerRadius: 2)
                                .stroke(NeoTheme.Colors.border, lineWidth: 1)
                        )

                    Text(slice.label.uppercased())
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.textPrimary)

                    Spacer()

                    Text("\(Int(slice.value))")
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textPrimary)

                    Text("(\(Int(slice.value / total * 100))%)")
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.textSecondary)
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
    NeoPieChart(
        title: "Categories",
        slices: [
            NeoPieSlice(label: "Work", value: 12, color: NeoTheme.Colors.accent),
            NeoPieSlice(label: "Personal", value: 8, color: NeoTheme.Colors.colorSuccess),
            NeoPieSlice(label: "Ideas", value: 5, color: NeoTheme.Colors.colorWarning),
            NeoPieSlice(label: "Archive", value: 3, color: NeoTheme.Colors.muted),
        ]
    )
    .padding()
    .background(NeoTheme.Colors.background)
}
