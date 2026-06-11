import SwiftUI

struct BentoStepper: View {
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
        VStack(alignment: .leading, spacing: BentoTheme.Spacing.xs) {
            if let title {
                Text(title.uppercased())
                    .font(BentoTheme.Typography.caption)
                    .foregroundColor(BentoTheme.Colors.textSecondary)
            }

            HStack(spacing: 0) {
                Button(action: { decrement() }) {
                    Image(systemName: "minus")
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(value > range.lowerBound ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.muted)
                        .frame(width: 48, height: 48)
                }
                .disabled(value <= range.lowerBound)

                BentoDivider()
                    .frame(height: 48)

                Text("\(value)")
                    .font(BentoTheme.Typography.heading)
                    .foregroundColor(BentoTheme.Colors.textPrimary)
                    .frame(maxWidth: .infinity)

                BentoDivider()
                    .frame(height: 48)

                Button(action: { increment() }) {
                    Image(systemName: "plus")
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(value < range.upperBound ? BentoTheme.Colors.textPrimary : BentoTheme.Colors.muted)
                        .frame(width: 48, height: 48)
                }
                .disabled(value >= range.upperBound)
            }
            .frame(height: 48)
            .background(BentoTheme.Colors.surface)
            .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
            .overlay(
                RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                    .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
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
    VStack(spacing: BentoTheme.Spacing.md) {
        BentoStepper("Font Size", value: .constant(16), range: 8...32)
        BentoStepper("Note Count", value: .constant(3), range: 1...20, step: 1)
    }
    .padding()
    .background(BentoTheme.Colors.background)
}
