import SwiftUI
import CoreData

struct CheckInView: View {
    @StateObject private var viewModel: CheckInViewModel
    @Environment(\.managedObjectContext) private var viewContext
    @State private var showSuccess: Bool = false
    let editingEntryId: UUID?

    init(editingEntryId: UUID? = nil) {
        self.editingEntryId = editingEntryId
        _viewModel = StateObject(wrappedValue: CheckInViewModel(editingEntryId: editingEntryId))
    }

    private var greeting: String {
        let hour = Calendar.current.component(.hour, from: Date())
        if hour < 12 { return "Chào buổi sáng" }
        if hour < 18 { return "Chào buổi chiều" }
        return "Chào buổi tối"
    }

    private var dateString: String {
        let f = DateFormatter()
        f.locale = Locale(identifier: "vi_VN")
        f.dateFormat = "EEEE, dd MMMM"
        return f.string(from: Date())
    }

    var body: some View {
        ScrollView {
            VStack(spacing: 0) {
                // Hero Header
                VStack(spacing: AppTokens.Spacing.sm) {
                    Text(greeting)
                        .font(AppTokens.Font.title2(.bold))
                        .foregroundColor(.white)

                    Text(dateString)
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(.white.opacity(0.8))
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, AppTokens.Spacing.xl)
                .background(
                    AppTokens.Color.heroGradient
                        .overlay(
                            RoundedRectangle(cornerRadius: 0)
                                .fill(.white.opacity(0.05))
                        )
                )

                // Content Card
                VStack(spacing: AppTokens.Spacing.lg) {
                    // Mood Section
                    VStack(spacing: AppTokens.Spacing.md) {
                        Text("Hôm nay bạn thế nào?")
                            .font(AppTokens.Font.title3())
                            .foregroundColor(Color.appTextPrimary)

                        EmojiPicker(selectedMood: $viewModel.selectedMood)
                    }
                    .padding(.top, AppTokens.Spacing.lg)

                    // Divider
                    Rectangle()
                        .fill(Color.appBorder)
                        .frame(height: 1)
                        .padding(.horizontal, AppTokens.Spacing.md)

                    // Activities Section
                    VStack(alignment: .leading, spacing: AppTokens.Spacing.md) {
                        Text("Hoạt động")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appTextPrimary)
                            .padding(.horizontal, AppTokens.Spacing.md)

                        ActivityGrid(
                            activities: viewModel.activities,
                            selectedIds: $viewModel.selectedActivityIds
                        )
                    }

                    // Divider
                    Rectangle()
                        .fill(Color.appBorder)
                        .frame(height: 1)
                        .padding(.horizontal, AppTokens.Spacing.md)

                    // Note Section
                    VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                        Text("Ghi chú")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appTextPrimary)
                            .padding(.horizontal, AppTokens.Spacing.md)

                        SkeuInput(
                            text: $viewModel.note,
                            placeholder: "Viết gì đó về hôm nay...",
                            maxLength: 200
                        )
                        .padding(.horizontal, AppTokens.Spacing.md)
                    }

                    // Error
                    if let errorMessage = viewModel.errorMessage {
                        HStack(spacing: AppTokens.Spacing.sm) {
                            Image(systemName: "exclamationmark.triangle.fill")
                                .foregroundColor(Color.appError)
                            Text(errorMessage)
                                .font(AppTokens.Font.callout())
                                .foregroundColor(Color.appError)
                        }
                        .padding(.horizontal, AppTokens.Spacing.md)
                    }

                    // Save Button
                    SkeuButton(
                        viewModel.isEditing ? "Cập nhật" : "Lưu",
                        style: .primary,
                        icon: viewModel.isEditing ? "checkmark" : "arrow.down",
                        isEnabled: viewModel.isValid && !viewModel.isSaving,
                        isLoading: viewModel.isSaving,
                        action: {
                            viewModel.saveEntry(viewContext: viewContext)
                            if viewModel.errorMessage == nil {
                                showSuccess = true
                                DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) {
                                    showSuccess = false
                                }
                            }
                        }
                    )
                    .padding(.horizontal, AppTokens.Spacing.xl)
                    .padding(.bottom, AppTokens.Spacing.lg)
                }
                .background(Color.appSurfaceElevated)
                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.xl, style: .continuous))
                .shadow(color: Color.black.opacity(0.08), radius: 16, x: 0, y: -4)
                .padding(.horizontal, AppTokens.Spacing.md)
                .offset(y: -AppTokens.Spacing.lg)
            }
        }
        .background(Color.appBackground)
        .ignoresSafeArea(edges: .top)
        .toast(message: viewModel.isEditing ? "Đã cập nhật!" : "Đã lưu!", isShowing: $showSuccess)
        .onAppear {
            viewModel.loadActivities(viewContext: viewContext)
        }
    }
}

#Preview {
    CheckInView()
        .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
}
