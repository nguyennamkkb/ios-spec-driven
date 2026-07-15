import SwiftUI
import PhotosUI

struct BentoImagePicker: View {
    @Binding var selectedData: [Data]
    let maxCount: Int
    @State private var selectedItems: [PhotosPickerItem] = []

    init(selectedData: Binding<[Data]>, maxCount: Int = 5) {
        self._selectedData = selectedData
        self.maxCount = maxCount
    }

    var body: some View {
        VStack(spacing: BentoTheme.Spacing.sm) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: BentoTheme.Spacing.sm) {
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
        VStack(spacing: BentoTheme.Spacing.xs) {
            Image(systemName: "plus")
                .font(.system(size: 24, weight: .bold))
                .foregroundColor(BentoTheme.Colors.textSecondary)
            Text("ADD")
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textSecondary)
        }
        .frame(width: 80, height: 80)
        .background(BentoTheme.Colors.surface)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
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
                    .foregroundColor(BentoTheme.Colors.destructive)
                    .background(
                        Circle()
                            .fill(BentoTheme.Colors.surface)
                            .frame(width: 18, height: 18)
                    )
                    .padding(4)
            }
        }
        .frame(width: 80, height: 80)
        .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: BentoTheme.Border.radiusSmall)
                .stroke(BentoTheme.Colors.border, lineWidth: BentoTheme.Border.width)
        )
    }
}

#Preview {
    @Previewable @State var data: [Data] = []
    BentoImagePicker(selectedData: $data)
        .padding()
        .background(BentoTheme.Colors.background)
}
