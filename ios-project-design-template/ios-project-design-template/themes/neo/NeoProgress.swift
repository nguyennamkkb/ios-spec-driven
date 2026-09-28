import SwiftUI

struct NeoProgress: View {
    let progress: Double
    let showLabel: Bool

    init(
        _ progress: Double,
        showLabel: Bool = false
    ) {
        self.progress = progress
        self.showLabel = showLabel
    }

    var body: some View {
        VStack(spacing: NeoTheme.Spacing.xs) {
            GeometryReader { geo in
                ZStack(alignment: .leading) {
                    Rectangle()
                        .fill(NeoTheme.Colors.border.opacity(0.15))

                    Rectangle()
                        .fill(NeoTheme.Colors.accent)
                        .frame(width: geo.size.width * min(max(progress, 0), 1))
                }
            }
            .frame(height: 10)
            .overlay(
                Rectangle()
                    .stroke(NeoTheme.Colors.border, lineWidth: 1)
            )

            if showLabel {
                Text("\(Int(progress * 100))%")
                    .font(NeoTheme.Typography.caption)
                    .foregroundColor(NeoTheme.Colors.textSecondary)
                    .frame(maxWidth: .infinity, alignment: .trailing)
            }
        }
    }
}

struct NeoProgressIndeterminate: View {
    @State private var offset: CGFloat = -100

    var body: some View {
        GeometryReader { geo in
            Rectangle()
                .fill(NeoTheme.Colors.accent)
                .frame(width: geo.size.width * 0.3)
                .offset(x: offset)
                .overlay(
                    Rectangle()
                        .stroke(NeoTheme.Colors.border, lineWidth: 1)
                )
                .onAppear {
                    withAnimation(.linear(duration: 1.2).repeatForever(autoreverses: false)) {
                        offset = geo.size.width + 100
                    }
                }
        }
        .frame(height: 10)
        .background(NeoTheme.Colors.border.opacity(0.15))
        .overlay(
            Rectangle()
                .stroke(NeoTheme.Colors.border, lineWidth: 1)
        )
    }
}

#Preview {
    VStack(spacing: NeoTheme.Spacing.lg) {
        NeoProgress(0.25, showLabel: true)
        NeoProgress(0.5)
        NeoProgress(0.85, showLabel: true)
        NeoProgressIndeterminate()
    }
    .padding()
    .background(NeoTheme.Colors.background)
}
