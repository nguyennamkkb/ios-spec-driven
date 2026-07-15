import SwiftUI

struct AuroraImageGrid: View {
    let images: [Data]
    let columns: Int
    let onDelete: ((Int) -> Void)?
    @State private var selectedIndex: Int?

    init(
        images: [Data],
        columns: Int = 3,
        onDelete: ((Int) -> Void)? = nil
    ) {
        self.images = images
        self.columns = columns
        self.onDelete = onDelete
    }

    var body: some View {
        LazyVGrid(
            columns: Array(repeating: GridItem(.flexible(), spacing: AuroraTheme.Spacing.sm), count: columns),
            spacing: AuroraTheme.Spacing.sm
        ) {
            ForEach(Array(images.enumerated()), id: \.offset) { index, data in
                imageCell(data: data, index: index)
                    .onTapGesture { selectedIndex = index }
            }
        }
        .overlay(alignment: .center) {
            if let selectedIndex, let data = images[safe: selectedIndex], let uiImage = UIImage(data: data) {
                previewOverlay(image: uiImage, index: selectedIndex)
            }
        }
    }

    private func imageCell(data: Data, index: Int) -> some View {
        ZStack(alignment: .topTrailing) {
            if let uiImage = UIImage(data: data) {
                Image(uiImage: uiImage)
                    .resizable()
                    .scaledToFill()
                    .frame(minHeight: 100)
                    .frame(maxWidth: .infinity)
                    .clipped()
            }

            if let onDelete {
                Button(action: { onDelete(index) }) {
                    Image(systemName: "xmark.circle.fill")
                        .font(.system(size: 16, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.destructive)
                        .background(Circle().fill(.ultraThinMaterial).frame(width: 16, height: 16))
                        .padding(4)
                }
            }
        }
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
        .shadow(color: AuroraDesignTokens.Shadow.card, radius: 8, x: 0, y: 2)
    }

    private func previewOverlay(image: UIImage, index: Int) -> some View {
        ZStack {
            Color.black.opacity(0.85)
                .ignoresSafeArea()
                .onTapGesture { selectedIndex = nil }

            VStack(spacing: AuroraTheme.Spacing.sm) {
                Spacer()

                Image(uiImage: image)
                    .resizable()
                    .scaledToFit()
                    .frame(maxWidth: .infinity, maxHeight: 300)
                    .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radius))
                    .overlay(
                        RoundedRectangle(cornerRadius: AuroraTheme.Border.radius)
                        .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
                    )
                    .shadow(color: AuroraDesignTokens.Shadow.card, radius: 16, x: 0, y: 4)

                HStack {
                    if index > 0 {
                        Button(action: { selectedIndex = index - 1 }) {
                            Image(systemName: "chevron.left")
                                .font(.system(size: 18, weight: .bold))
                                .foregroundColor(.white)
                                .padding(12)
                                .background(.ultraThinMaterial.opacity(0.3))
                                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                        }
                    }
                    Spacer()
                    Text("\(index + 1) / \(images.count)")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(.white)
                    Spacer()
                    if index < images.count - 1 {
                        Button(action: { selectedIndex = index + 1 }) {
                            Image(systemName: "chevron.right")
                                .font(.system(size: 18, weight: .bold))
                                .foregroundColor(.white)
                                .padding(12)
                                .background(.ultraThinMaterial.opacity(0.3))
                                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                        }
                    }
                }
                .padding(.horizontal)

                Spacer()
            }
            .padding(AuroraTheme.Spacing.lg)
        }
        .transition(.opacity)
    }
}

#Preview {
    AuroraImageGrid(images: [])
        .padding()
        .background(AuroraTheme.Colors.background)
}
