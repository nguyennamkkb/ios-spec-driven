import SwiftUI

struct AuroraStepper: View {
    let title: String?
    @Binding var value: Int
    let range: ClosedRange<Int>
    let step: Int

    init(
        _ title: String? = nil,
        value: Binding<Int>,
        range: ClosedRange<Int> = 1...100,
        step: Int = 1
    ) {
        self.title = title
        self._value = value
        self.range = range
        self.step = step
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.xs) {
            if let title {
                Text(title.uppercased())
                    .font(AuroraTheme.Typography.caption)
                    .foregroundColor(AuroraTheme.Colors.textSecondary)
            }

            HStack(spacing: 0) {
                Button(action: { decrement() }) {
                    Image(systemName: "minus")
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(value > range.lowerBound ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.muted)
                        .frame(width: 48, height: 48)
                }
                .disabled(value <= range.lowerBound)

                AuroraDivider()
                    .frame(height: 48)

                Text("\(value)")
                    .font(AuroraTheme.Typography.heading)
                    .foregroundColor(AuroraTheme.Colors.textPrimary)
                    .frame(maxWidth: .infinity)

                AuroraDivider()
                    .frame(height: 48)

                Button(action: { increment() }) {
                    Image(systemName: "plus")
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(value < range.upperBound ? AuroraTheme.Colors.textPrimary : AuroraTheme.Colors.muted)
                        .frame(width: 48, height: 48)
                }
                .disabled(value >= range.upperBound)
            }
            .frame(height: 48)
            .background(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                    .fill(AuroraTheme.Colors.glassBackground)
                    .background(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                            .fill(.ultraThinMaterial)
                    )
            )
            .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
            .overlay(
                RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                    .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
            )
        }
    }

    private func decrement() {
        let newValue = value - step
        if newValue >= range.lowerBound {
            withAnimation(.interactiveSpring()) { value = newValue }
        }
    }

    private func increment() {
        let newValue = value + step
        if newValue <= range.upperBound {
            withAnimation(.interactiveSpring()) { value = newValue }
        }
    }
}

#Preview {
    VStack(spacing: AuroraTheme.Spacing.md) {
        AuroraStepper("Font Size", value: .constant(16), range: 8...32)
        AuroraStepper("Note Count", value: .constant(3), range: 1...20, step: 1)
    }
    .padding()
    .background(AuroraTheme.Colors.background)
}
