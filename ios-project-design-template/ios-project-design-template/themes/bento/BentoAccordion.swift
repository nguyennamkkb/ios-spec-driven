import SwiftUI

struct BentoAccordion<Content: View>: View {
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
                HStack(spacing: BentoTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(BentoTheme.Typography.caption)
                        .foregroundColor(BentoTheme.Colors.textPrimary)

                    if let count {
                        BentoBadge(count)
                    }

                    Spacer()

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(BentoTheme.Colors.textSecondary)
                        .rotationEffect(.degrees(isExpanded ? 180 : 0))
                }
                .padding(.vertical, BentoTheme.Spacing.sm)
                .padding(.horizontal, BentoTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())

            if isExpanded {
                content
                    .padding(.horizontal, BentoTheme.Spacing.md)
                    .padding(.bottom, BentoTheme.Spacing.sm)
                    .transition(.opacity.combined(with: .move(edge: .top)))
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
        @State private var expanded = true

        var body: some View {
            VStack(spacing: BentoTheme.Spacing.md) {
                BentoAccordion("Work", count: 5, isExpanded: .constant(true)) {
                    VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                        Text("Meeting Notes").font(BentoTheme.Typography.body)
                        Text("Project Ideas").font(BentoTheme.Typography.body)
                        Text("Action Items").font(BentoTheme.Typography.body)
                    }
                }

                BentoAccordion("Personal", count: 3, isExpanded: $expanded) {
                    VStack(alignment: .leading, spacing: BentoTheme.Spacing.sm) {
                        Text("Shopping List").font(BentoTheme.Typography.body)
                        Text("Journal").font(BentoTheme.Typography.body)
                    }
                }
            }
            .padding()
            .background(BentoTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
