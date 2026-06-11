  import SwiftUI

struct AuroraPicker<T: Hashable>: View {
    let title: String
    @Binding var selection: T
    let options: [(title: String, value: T)]
    @Binding var isOpen: Bool

    init(
        _ title: String,
        selection: Binding<T>,
        options: [(title: String, value: T)],
        isOpen: Binding<Bool> = .constant(false)
    ) {
        self.title = title
        self._selection = selection
        self.options = options
        self._isOpen = isOpen
    }

    var selectedTitle: String {
        options.first(where: { $0.value == selection })?.title ?? ""
    }

    var body: some View {
        VStack(spacing: 0) {
            Button(action: { withAnimation(.interactiveSpring()) { isOpen.toggle() } }) {
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textSecondary)

                    Spacer()

                    Text(selectedTitle)
                        .font(AuroraTheme.Typography.body)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                        .rotationEffect(.degrees(isOpen ? 180 : 0))
                }
                .padding(AuroraTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())

            if isOpen {
                VStack(spacing: 0) {
                    ForEach(Array(options.enumerated()), id: \.offset) { index, option in
                        Button(action: {
                            selection = option.value
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: AuroraTheme.Spacing.sm) {
                                Text(option.title.uppercased())
                                    .font(AuroraTheme.Typography.caption)
                                    .foregroundColor(selection == option.value ? AuroraTheme.Colors.accent : AuroraTheme.Colors.textPrimary)
                                Spacer()
                                if selection == option.value {
                                    Image(systemName: "checkmark")
                                        .font(.system(size: 14, weight: .bold))
                                        .foregroundColor(AuroraTheme.Colors.accent)
                                }
                            }
                            .padding(.horizontal, AuroraTheme.Spacing.md)
                            .padding(.vertical, AuroraTheme.Spacing.sm)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())

                        if index < options.count - 1 {
                            AuroraDivider()
                                .padding(.leading, AuroraTheme.Spacing.md)
                        }
                    }
                }
                .transition(.opacity)
            }
        }
        .background(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                .fill(AuroraTheme.Colors.glassBackground)
                .background(
                    RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                        .fill(.ultraThinMaterial)
                )
        )
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
        .shadow(color: AuroraDesignTokens.Shadow.card, radius: 16, x: 0, y: 4)
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var category = "work"
        @State private var pickerOpen = false

        var body: some View {
            VStack(spacing: AuroraTheme.Spacing.md) {
                AuroraPicker(
                    "Category",
                    selection: $category,
                    options: [
                        ("Work", "work"),
                        ("Personal", "personal"),
                        ("Ideas", "ideas"),
                        ("Archive", "archive"),
                    ],
                    isOpen: $pickerOpen
                )
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
