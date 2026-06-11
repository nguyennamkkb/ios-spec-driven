import SwiftUI

struct NeoImageGrid: View {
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
            columns: Array(repeating: GridItem(.flexible(), spacing: NeoTheme.Spacing.sm), count: columns),
            spacing: NeoTheme.Spacing.sm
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
                        .foregroundColor(NeoTheme.Colors.destructive)
                        .background(Circle().fill(NeoTheme.Colors.surface).frame(width: 16, height: 16))
                        .padding(4)
                }
            }
        }
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }

    private func previewOverlay(image: UIImage, index: Int) -> some View {
        ZStack {
            Color.black.opacity(0.85)
                .ignoresSafeArea()
                .onTapGesture { selectedIndex = nil }

            VStack(spacing: NeoTheme.Spacing.sm) {
                Spacer()

                Image(uiImage: image)
                    .resizable()
                    .scaledToFit()
                    .frame(maxWidth: .infinity, maxHeight: 300)
                    .overlay(
                        RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                            .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
                    )
                    .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))

                HStack {
                    if index > 0 {
                        Button(action: { selectedIndex = index - 1 }) {
                            Image(systemName: "chevron.left")
                                .font(.system(size: 18, weight: .bold))
                                .foregroundColor(NeoTheme.Colors.surface)
                                .padding(12)
                                .overlay(
                                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                        .stroke(NeoTheme.Colors.surface.opacity(0.5), lineWidth: 1.5)
                                )
                        }
                    }
                    Spacer()
                    Text("\(index + 1) / \(images.count)")
                        .font(NeoTheme.Typography.caption)
                        .foregroundColor(NeoTheme.Colors.surface)
                    Spacer()
                    if index < images.count - 1 {
                        Button(action: { selectedIndex = index + 1 }) {
                            Image(systemName: "chevron.right")
                                .font(.system(size: 18, weight: .bold))
                                .foregroundColor(NeoTheme.Colors.surface)
                                .padding(12)
                                .overlay(
                                    RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                                        .stroke(NeoTheme.Colors.surface.opacity(0.5), lineWidth: 1.5)
                                )
                        }
                    }
                }
                .padding(.horizontal)

                Spacer()
            }
            .padding(NeoTheme.Spacing.lg)
        }
        .transition(.opacity)
    }
}

#Preview {
    NeoImageGrid(images: [])
        .padding()
        .background(NeoTheme.Colors.background)
}
