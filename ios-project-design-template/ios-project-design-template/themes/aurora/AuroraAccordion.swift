import SwiftUI

struct AuroraAccordion<Content: View>: View {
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
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Text(title.uppercased())
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)

                    if let count {
                        AuroraBadge(count)
                    }

                    Spacer()

                    Image(systemName: "chevron.down")
                        .font(.system(size: 14, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                        .rotationEffect(.degrees(isExpanded ? 180 : 0))
                }
                .padding(.vertical, AuroraTheme.Spacing.sm)
                .padding(.horizontal, AuroraTheme.Spacing.md)
                .contentShape(Rectangle())
            }
            .buttonStyle(PlainButtonStyle())

            if isExpanded {
                content
                    .padding(.horizontal, AuroraTheme.Spacing.md)
                    .padding(.bottom, AuroraTheme.Spacing.sm)
                    .transition(.opacity.combined(with: .move(edge: .top)))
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
        @State private var expanded = true

        var body: some View {
            VStack(spacing: AuroraTheme.Spacing.md) {
                AuroraAccordion("Work", count: 5, isExpanded: .constant(true)) {
                    VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
                        Text("Meeting Notes").font(AuroraTheme.Typography.body)
                        Text("Project Ideas").font(AuroraTheme.Typography.body)
                        Text("Action Items").font(AuroraTheme.Typography.body)
                    }
                }

                AuroraAccordion("Personal", count: 3, isExpanded: $expanded) {
                    VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
                        Text("Shopping List").font(AuroraTheme.Typography.body)
                        Text("Journal").font(AuroraTheme.Typography.body)
                    }
                }
            }
            .padding()
            .background(AuroraTheme.Colors.background)
        }
    }

    return PreviewContainer()
}
