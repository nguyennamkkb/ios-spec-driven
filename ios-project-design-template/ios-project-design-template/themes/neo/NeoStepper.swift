import SwiftUI

struct NeoStepper: View {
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
        VStack(alignment: .leading, spacing: NeoTheme.Spacing.xs) {
            if let title {
                Text(title.uppercased())
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
            }

            HStack(spacing: 0) {
                Button(action: { decrement() }) {
                    Image(systemName: "minus")
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(value > range.lowerBound ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.muted)
                        .frame(width: 48, height: 48)
                }
                .disabled(value <= range.lowerBound)

                NeoDivider()
                    .frame(height: 48)

                Text("\(value)")
                    .font(NeoTheme.Typography.heading)
                    .foregroundColor(NeoTheme.Colors.textPrimary)
                    .frame(maxWidth: .infinity)

                NeoDivider()
                    .frame(height: 48)

                Button(action: { increment() }) {
                    Image(systemName: "plus")
                        .font(.system(size: 18, weight: .bold))
                        .foregroundColor(value < range.upperBound ? NeoTheme.Colors.textPrimary : NeoTheme.Colors.muted)
                        .frame(width: 48, height: 48)
                }
                .disabled(value >= range.upperBound)
            }
            .frame(height: 48)
            .background(NeoTheme.Colors.surface)
            .overlay(
                RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                    .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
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
    VStack(spacing: NeoTheme.Spacing.md) {
        NeoStepper("Font Size", value: .constant(16), range: 8...32)
        NeoStepper("Note Count", value: .constant(3), range: 1...20, step: 1)
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
