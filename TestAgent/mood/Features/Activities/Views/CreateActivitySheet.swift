import SwiftUI
import CoreData

struct CreateActivitySheet: View {
    @Environment(\.dismiss) private var dismiss
    @StateObject private var viewModel: ActivityViewModel
    let onCreated: (() -> Void)?

    init(viewContext: NSManagedObjectContext, onCreated: (() -> Void)? = nil) {
        _viewModel = StateObject(wrappedValue: ActivityViewModel(viewContext: viewContext))
        self.onCreated = onCreated
    }

    var body: some View {
        NavigationStack {
            VStack(spacing: AppTokens.Spacing.lg) {
                SkeuInput(
                    text: $viewModel.name,
                    placeholder: "Tên hoạt động",
                    maxLength: 30
                )
                .padding(.horizontal)

                VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                    Text("Chọn biểu tượng")
                        .font(AppTokens.Font.subhead(.semibold))
                        .foregroundColor(Color.appTextPrimary)
                        .padding(.horizontal)

                    LazyVGrid(columns: [GridItem(.adaptive(minimum: 44))], spacing: AppTokens.Spacing.sm) {
                        ForEach(viewModel.allowedEmojis, id: \.self) { emoji in
                            Text(emoji)
                                .font(.title2)
                                .padding(8)
                                .background(viewModel.selectedEmoji == emoji ? Color.appAccentSoft : Color.clear)
                                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous))
                                .overlay(
                                    RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                                        .stroke(viewModel.selectedEmoji == emoji ? Color.appAccent : Color.clear, lineWidth: 1.5)
                                )
                                .onTapGesture { viewModel.selectedEmoji = emoji }
                        }
                    }
                    .padding(.horizontal)
                }

                if let error = viewModel.errorMessage {
                    Text(error)
                        .font(AppTokens.Font.caption())
                        .foregroundColor(Color.appError)
                }

                Spacer()
            }
            .padding(.vertical)
            .background(Color.appBackground)
            .navigationTitle("Tạo hoạt động")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .navigationBarLeading) {
                    SkeuButton("Hủy", style: .ghost) { dismiss() }
                        .frame(width: 70)
                }
                ToolbarItem(placement: .navigationBarTrailing) {
                    SkeuButton("Lưu", style: .primary) {
                        if viewModel.create() == nil {
                            onCreated?()
                            dismiss()
                        }
                    }
                    .disabled(!viewModel.isValid)
                    .frame(width: 70)
                }
            }
        }
    }
}

#Preview {
    CreateActivitySheet(viewContext: CoreDataStack.preview.container.viewContext)
}
