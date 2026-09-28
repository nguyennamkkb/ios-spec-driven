import SwiftUI
import PhotosUI

struct AuroraImagePicker: View {
    @Binding var selectedData: [Data]
    let maxCount: Int
    @State private var selectedItems: [PhotosPickerItem] = []

    init(selectedData: Binding<[Data]>, maxCount: Int = 5) {
        self._selectedData = selectedData
        self.maxCount = maxCount
    }

    var body: some View {
        VStack(spacing: AuroraTheme.Spacing.sm) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    if selectedData.count < maxCount {
                        PhotosPicker(
                            selection: $selectedItems,
                            maxSelectionCount: maxCount - selectedData.count,
                            matching: .images
                        ) {
                            addButton
                        }
                        .onChange(of: selectedItems) { _, items in
                            Task {
                                for item in items {
                                    if let data = try? await item.loadTransferable(type: Data.self) {
                                        selectedData.append(data)
                                    }
                                }
                                selectedItems = []
                            }
                        }
                    }

                    ForEach(Array(selectedData.enumerated()), id: \.offset) { index, data in
                        imageThumbnail(data: data, index: index)
                    }
                }
                .padding(.horizontal, 1)
            }
        }
    }

    private var addButton: some View {
        VStack(spacing: AuroraTheme.Spacing.xs) {
            Image(systemName: "plus")
                .font(.system(size: 24, weight: .bold))
                .foregroundColor(AuroraTheme.Colors.textSecondary)
            Text("ADD")
                .font(AuroraTheme.Typography.caption)
                .foregroundColor(AuroraTheme.Colors.textSecondary)
        }
        .frame(width: 80, height: 80)
        .auroraGlass()
    }

    private func imageThumbnail(data: Data, index: Int) -> some View {
        ZStack(alignment: .topTrailing) {
            if let uiImage = UIImage(data: data) {
                Image(uiImage: uiImage)
                    .resizable()
                    .scaledToFill()
                    .frame(width: 80, height: 80)
                    .clipped()
            }

            Button(action: { selectedData.remove(at: index) }) {
                Image(systemName: "xmark.circle.fill")
                    .font(.system(size: 18, weight: .bold))
                    .foregroundColor(AuroraTheme.Colors.destructive)
                    .background(
                        Circle()
                            .fill(.ultraThinMaterial)
                            .frame(width: 18, height: 18)
                    )
                    .padding(4)
            }
        }
        .frame(width: 80, height: 80)
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: AuroraTheme.Border.width)
        )
    }
}

#Preview {
    @Previewable @State var data: [Data] = []
    AuroraImagePicker(selectedData: $data)
        .padding()
        .background(AuroraTheme.Colors.background)
}
