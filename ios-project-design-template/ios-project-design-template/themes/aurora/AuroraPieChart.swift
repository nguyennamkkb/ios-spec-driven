import SwiftUI

struct AuroraPieSlice: Identifiable {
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

struct AuroraPieChart: View {
    let title: String?
    let slices: [AuroraPieSlice]
    let showLegend: Bool

    private var total: Double {
        slices.map(\.value).reduce(0, +)
    }

    init(
        title: String? = nil,
        slices: [AuroraPieSlice],
        showLegend: Bool = true
    ) {
        self.title = title
        self.slices = slices
        self.showLegend = showLegend
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.md) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            VStack(spacing: AuroraTheme.Spacing.lg) {
                pieChart

                if showLegend {
                    legend
                }
            }
            .padding(AuroraTheme.Spacing.md)
            .background(
                ZStack {
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius).fill(.ultraThinMaterial)
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius).fill(AuroraTheme.Colors.glassBackground)
                }
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
            .overlay(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
            )
            .shadow(color: AuroraDesignTokens.Shadow.card, radius: 12, x: 0, y: 4)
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
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                )
            }

            Circle()
                .frame(width: 50, height: 50)
                .background(
                    ZStack {
                        Circle().fill(.ultraThinMaterial)
                        Circle().fill(AuroraTheme.Colors.glassBackground)
                    }
                )
                .overlay(
                    Circle()
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                )
        }
        .frame(width: 140, height: 140)
        .frame(maxWidth: .infinity)
    }

    private var legend: some View {
        VStack(spacing: AuroraTheme.Spacing.xs) {
            ForEach(slices) { slice in
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    RoundedRectangle(cornerRadius: 2)
                        .fill(slice.color)
                        .frame(width: 12, height: 12)
                        .overlay(
                            RoundedRectangle(cornerRadius: 2)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
                )

                    Text(slice.label.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)

                    Spacer()

                    Text("\(Int(slice.value))")
                        .font(AuroraTheme.Typography.body)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)

                    Text("(\(Int(slice.value / total * 100))%)")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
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
    AuroraPieChart(
        title: "Categories",
        slices: [
            AuroraPieSlice(label: "Work", value: 12, color: AuroraTheme.Colors.accent),
            AuroraPieSlice(label: "Personal", value: 8, color: AuroraTheme.Colors.colorSuccess),
            AuroraPieSlice(label: "Ideas", value: 5, color: AuroraTheme.Colors.colorWarning),
            AuroraPieSlice(label: "Archive", value: 3, color: AuroraTheme.Colors.muted),
        ]
    )
    .padding()
    .background(AuroraTheme.Colors.background)
}
