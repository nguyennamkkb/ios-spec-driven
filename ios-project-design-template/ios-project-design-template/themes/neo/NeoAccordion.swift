import SwiftUI

struct NeoAccordion<Content: View>: View {
    let title: String
    let count: Int?
    @Binding var isExpanded: Bool
    @ViewBuilder let content: Content

    init(
        _ title: String,
        count: Int? = nil,
        isExpanded: Binding<Bool>,
        @ViewBuilder content: () -> Content
    ) {
        self.title = title
        self.count = count
        self._isExpanded = isExpanded
        self.content = content()
    }

    var body: some View {
        VStack(spacing: 0) {
            Button(action: {
                withAnimation(.interactiveSpring()) { isExpanded.toggle() }
            }) {
                HStack(spacing: NeoTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.textPrimary)

                    if let count {
                        NeoBadge(count)
                    }

                    Spacer()

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(NeoTheme.Colors.textSecondary)
                        .rotationEffect(.degrees(isExpanded ? 180 : 0))
                }
                .padding(.vertical, NeoTheme.Spacing.sm)
                .padding(.horizontal, NeoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())

            if isExpanded {
                content
                    .padding(.horizontal, NeoTheme.Spacing.md)
                    .padding(.bottom, NeoTheme.Spacing.sm)
                    .transition(.opacity.combined(with: .move(edge: .top)))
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
        @State private var expanded = true

        var body: some View {
            VStack(spacing: NeoTheme.Spacing.md) {
                NeoAccordion("Work", count: 5, isExpanded: .constant(true)) {
                    VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                        Text("Meeting Notes").font(NeoTheme.Typography.body)
                        Text("Project Ideas").font(NeoTheme.Typography.body)
                        Text("Action Items").font(NeoTheme.Typography.body)
                    }
                }

                NeoAccordion("Personal", count: 3, isExpanded: $expanded) {
                    VStack(alignment: .leading, spacing: NeoTheme.Spacing.sm) {
                        Text("Shopping List").font(NeoTheme.Typography.body)
                        Text("Journal").font(NeoTheme.Typography.body)
                    }
                }
            }
            .padding()
            .background(NeoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
