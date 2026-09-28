  import SwiftUI

struct NeoPicker<T: Hashable>: View {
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
                HStack(spacing: NeoTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.textSecondary)

                    Spacer()

                    Text(selectedTitle)
                        .font(NeoTheme.Typography.body)
                        .foregroundColor(NeoTheme.Colors.textPrimary)

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.textPrimary)
                        .rotationEffect(.degrees(isOpen ? 180 : 0))
                }
                .padding(NeoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())
            .background(NeoTheme.Colors.surface)

            if isOpen {
                VStack(spacing: 0) {
                    ForEach(Array(options.enumerated()), id: \.offset) { index, option in
                        Button(action: {
                            selection = option.value
                            withAnimation(.interactiveSpring()) { isOpen = false }
                        }) {
                            HStack(spacing: NeoTheme.Spacing.sm) {
                                Text(option.title.uppercased())
                                    .font(NeoTheme.Typography.caption)
                                    .foregroundColor(selection == option.value ? NeoTheme.Colors.accent : NeoTheme.Colors.textPrimary)
                                Spacer()
                                if selection == option.value {
                                    Image(systemName: "checkmark")
                                        .font(.system(size: 14, weight: .bold))
                                        .foregroundColor(NeoTheme.Colors.accent)
                                }
                            }
                            .padding(.horizontal, NeoTheme.Spacing.md)
                            .padding(.vertical, NeoTheme.Spacing.sm)
                            .contentShape(Rectangle())
                        }
                        .buttonStyle(PlainButtonStyle())

                        if index < options.count - 1 {
                            NeoDivider()
                                .padding(.leading, NeoTheme.Spacing.md)
                        }
                    }
                }
                .background(NeoTheme.Colors.surface)
                .transition(.opacity)
            }
        }
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }
}

#Preview {
    struct PreviewContainer: View {
        @State private var category = "work"
        @State private var pickerOpen = false

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoPicker(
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
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
