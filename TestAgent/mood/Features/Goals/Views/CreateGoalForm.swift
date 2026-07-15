import SwiftUI
import CoreData

struct CreateGoalForm: View {
    @Environment(\.dismiss) private var dismiss
    let activities: [Activity]
    let onCreate: (String, Int) -> String?
    let existingGoalActivityIds: Set<String>

    @State private var selectedActivity: Activity? = nil
    @State private var frequency: Int = 3
    @State private var errorMessage: String? = nil

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: AppTokens.Spacing.lg) {
                    VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                        Text("Chọn hoạt động")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appTextPrimary)

                        ForEach(activities, id: \.id) { activity in
                            let isUsed = existingGoalActivityIds.contains(activity.id.uuidString)
                            let isSelected = selectedActivity?.id == activity.id

                            Button(action: {
                                if !isUsed {
                                    selectedActivity = activity
                                    errorMessage = nil
                                }
                            }) {
                                HStack(spacing: AppTokens.Spacing.sm) {
                                    Text(activity.emoji ?? "")
                                        .font(.system(size: 20))
                                    Text(activity.name)
                                        .font(AppTokens.Font.body())
                                        .foregroundColor(Color.appTextPrimary)
                                    Spacer()
                                    if isSelected {
                                        Image(systemName: "checkmark.circle.fill")
                                            .foregroundColor(Color.appAccent)
                                    }
                                }
                                .padding(AppTokens.Spacing.md)
                                .background(isSelected ? Color.appAccentSoft : Color.appSurfaceElevated)
                                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                            }
                            .disabled(isUsed)
                            .opacity(isUsed ? 0.4 : 1.0)
                        }
                    }

                    VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                        Text("Tần suất")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appTextPrimary)

                        HStack {
                            Text("\(frequency) lần/tuần")
                                .font(AppTokens.Font.body())
                                .foregroundColor(Color.appTextPrimary)
                            Spacer()
                            Stepper("", value: $frequency, in: 1...7)
                                .labelsHidden()
                        }
                        .padding(AppTokens.Spacing.md)
                        .background(Color.appSurfaceElevated)
                        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                    }

                    if let error = errorMessage {
                        Text(error)
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appError)
                    }

                    SkeuButton("Lưu", style: .primary, icon: "checkmark") {
                        save()
                    }
                    .disabled(selectedActivity == nil)
                }
                .padding()
            }
            .background(Color.appBackground)
            .navigationTitle("Tạo mục tiêu")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .navigationBarLeading) {
                    SkeuButton("Hủy", style: .ghost) { dismiss() }
                        .frame(width: 70)
                }
            }
        }
    }

    private func save() {
        guard let activity = selectedActivity else { return }
        if let error = onCreate(activity.id.uuidString, frequency) {
            errorMessage = error
        } else {
            dismiss()
        }
    }
}

#Preview {
    let context = CoreDataStack.preview.container.viewContext
    let activities = (try? ActivityRepository(viewContext: context).fetchAll()) ?? []
    return CreateGoalForm(activities: activities, onCreate: { _, _ in nil }, existingGoalActivityIds: [])
}
