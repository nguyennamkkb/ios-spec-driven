  import SwiftUI

struct BentoPicker<T: Hashable>: View {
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
                HStack(spacing: BentoTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textSecondary)

                    Spacer()

                    Text(selectedTitle)
                        .font(BentoTheme.Typography.body)
                        .foregroundColor(BentoTheme.Colors.textPrimary)

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.textPrimary)
                        .rotationEffect(.degrees(isOpen ? 180 : 0))
                }
                .padding(BentoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .background(BentoTheme.Colors.surface)

            if isOpen {
                VStack(spacing: 0) {
                    ForEach(Array(options.enumerated()), id: \.offset) { index, option in
                        Button(action: {
                            selection = option.value
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: BentoTheme.Spacing.sm) {
                                Text(option.title.uppercased())
                                    .font(BentoTheme.Typography.caption)
                                    .foregroundColor(selection == option.value ? BentoTheme.Colors.accent : BentoTheme.Colors.textPrimary)
                                Spacer()
                                if selection == option.value {
                                    Image(systemName: "checkmark")
                                        .font(.system(size: 14, weight: .bold))
                                        .foregroundColor(BentoTheme.Colors.accent)
                                }
                            }
                            .padding(.horizontal, BentoTheme.Spacing.md)
                            .padding(.vertical, BentoTheme.Spacing.sm)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())

                        if index < options.count - 1 {
                            BentoDivider()
                                .padding(.leading, BentoTheme.Spacing.md)
                        }
                    }
                }
                .background(BentoTheme.Colors.surface)
                .transition(.opacity)
            }
        }
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radius)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var category = "work"
        @State private var pickerOpen = false

        var body: some View {
            VStack(spacing: BentoTheme.Spacing.md) {
                BentoPicker(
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
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
