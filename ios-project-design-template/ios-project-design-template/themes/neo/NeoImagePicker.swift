import SwiftUI
import PhotosUI

struct NeoImagePicker: View {
    @Binding var selectedData: [Data]
    let maxCount: Int
    @State private var selectedItems: [PhotosPickerItem] = []

    init(selectedData: Binding<[Data]>, maxCount: Int = 5) {
        self._selectedData = selectedData
        self.maxCount = maxCount
    }

    var body: some View {
        VStack(spacing: NeoTheme.Spacing.sm) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: NeoTheme.Spacing.sm) {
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
        VStack(spacing: NeoTheme.Spacing.xs) {
            Image(systemName: "plus")
                .font(.system(size: 24, weight: .bold))
                .foregroundColor(NeoTheme.Colors.textSecondary)
            Text("ADD")
                .font(NeoTheme.Typography.caption)
                .foregroundColor(NeoTheme.Colors.textSecondary)
        }
        .frame(width: 80, height: 80)
        .background(NeoTheme.Colors.surface)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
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
                    .foregroundColor(NeoTheme.Colors.destructive)
                    .background(
                        Circle()
                            .fill(NeoTheme.Colors.surface)
                            .frame(width: 18, height: 18)
                    )
                    .padding(4)
            }
        }
        .frame(width: 80, height: 80)
        .overlay(
            RoundedRectangle(cornerRadius: NeoTheme.Border.radius)
                .stroke(NeoTheme.Colors.border, lineWidth: NeoTheme.Border.width)
        )
        .clipShape(RoundedRectangle(cornerRadius: NeoTheme.Border.radius))
    }
}

#Preview {
    @Previewable @State var data: [Data] = []
    NeoImagePicker(selectedData: $data)
        .padding()
        .background(NeoTheme.Colors.background)
}
