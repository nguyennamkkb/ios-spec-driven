import SwiftUI
import CoreData

struct ActivityManagementView: View {
    @Environment(\.managedObjectContext) private var viewContext
    @FetchRequest(
        sortDescriptors: [NSSortDescriptor(key: "name", ascending: true)],
        predicate: NSPredicate(format: "isCustom == YES")
    ) private var customActivities: FetchedResults<Activity>

    @State private var showEditSheet: Bool = false
    @State private var editingActivity: Activity? = nil
    @State private var editName: String = ""
    @State private var editEmoji: String = ""
    @State private var showDeleteConfirm: Bool = false
    @State private var activityToDelete: Activity? = nil

    private var activityRepo: ActivityRepository {
        ActivityRepository(viewContext: viewContext)
    }

    var body: some View {
        ScrollView {
            VStack(spacing: AppTokens.Spacing.md) {
                if customActivities.isEmpty {
                    VStack(spacing: AppTokens.Spacing.md) {
                        Spacer().frame(height: 48)
                        Image(systemName: "square.grid.2x2")
                            .font(.system(size: 48))
                            .foregroundColor(Color.appTextTertiary)
                        Text("Chưa có hoạt động tùy chỉnh")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appTextSecondary)
                    }
                } else {
                    ForEach(customActivities, id: \.id) { activity in
                        HStack(spacing: AppTokens.Spacing.md) {
                            Text(activity.emoji ?? "")
                                .font(.system(size: 20))
                                .frame(width: 32)

                            Text(activity.name)
                                .font(AppTokens.Font.body())
                                .foregroundColor(Color.appTextPrimary)

                            Spacer()

                            Button(action: {
                                editingActivity = activity
                                editName = activity.name
                                editEmoji = activity.emoji ?? ""
                                showEditSheet = true
                            }) {
                                Image(systemName: "pencil")
                                    .font(.system(size: 14))
                                    .foregroundColor(Color.appAccent)
                            }

                            Button(action: {
                                activityToDelete = activity
                                showDeleteConfirm = true
                            }) {
                                Image(systemName: "trash")
                                    .font(.system(size: 14))
                                    .foregroundColor(Color.appError)
                            }
                        }
                        .padding(AppTokens.Spacing.md)
                        .background(Color.appSurfaceElevated)
                        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                    }
                }
            }
            .padding()
        }
        .background(Color.appBackground)
        .navigationTitle("Hoạt động của tôi")
        .sheet(isPresented: $showEditSheet) {
            editSheet
        }
        .confirmationDialog("Xóa hoạt động này?", isPresented: $showDeleteConfirm, titleVisibility: .visible) {
            Button("Xóa", role: .destructive) {
                if let activity = activityToDelete {
                    deleteActivity(activity)
                }
            }
            Button("Hủy", role: .cancel) {}
        }
    }

    private var editSheet: some View {
        NavigationStack {
            VStack(spacing: AppTokens.Spacing.lg) {
                Text(editEmoji)
                    .font(.system(size: 48))

                SkeuInput(text: $editName, placeholder: "Tên hoạt động", maxLength: 30)
                    .padding(.horizontal)

                Spacer()
            }
            .padding(.top, AppTokens.Spacing.lg)
            .background(Color.appBackground)
            .navigationTitle("Sửa hoạt động")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .navigationBarTrailing) {
                    SkeuButton("Đóng", style: .ghost) {
                        showEditSheet = false
                    }
                    .frame(width: 70)
                }
            }
        }
    }

    private func deleteActivity(_ activity: Activity) {
        do {
            try activityRepo.delete(activity: activity)
        } catch {
            // Silent fail — no fatalError
        }
    }
}

#Preview {
    NavigationStack {
        ActivityManagementView()
            .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
    }
}
