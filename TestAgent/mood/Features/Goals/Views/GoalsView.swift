import SwiftUI
import CoreData

struct GoalsView: View {
    @Environment(\.managedObjectContext) private var viewContext
    @StateObject private var viewModel: GoalsViewModel

    @State private var showCreateForm: Bool = false
    @State private var selectedGoal: Goal? = nil
    @State private var showChart: Bool = false

    init() {
        let context = CoreDataStack.shared.container.viewContext
        _viewModel = StateObject(wrappedValue: GoalsViewModel(viewContext: context))
    }

    private var completedCount: Int {
        viewModel.goals.filter { $0.isCompleted }.count
    }

    var body: some View {
        ScrollView {
            VStack(spacing: 0) {
                // Hero Header
                VStack(spacing: AppTokens.Spacing.sm) {
                    Text("Mục tiêu")
                        .font(AppTokens.Font.title1(.bold))
                        .foregroundColor(.white)

                    if !viewModel.goals.isEmpty {
                        Text("\(completedCount)/\(viewModel.goals.count) hoàn thành tuần này")
                            .font(AppTokens.Font.subhead())
                            .foregroundColor(.white.opacity(0.8))
                    } else {
                        Text("Đặt mục tiêu cho tuần mới")
                            .font(AppTokens.Font.subhead())
                            .foregroundColor(.white.opacity(0.8))
                    }
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, AppTokens.Spacing.lg)
                .background(AppTokens.Color.heroGradient)

                // Content
                VStack(spacing: AppTokens.Spacing.md) {
                    if !viewModel.goals.isEmpty {
                        // Progress Overview
                        HStack(spacing: AppTokens.Spacing.md) {
                            goalStatCard(
                                icon: "target",
                                value: "\(viewModel.goals.count)",
                                label: "Mục tiêu",
                                color: Color.appAccent
                            )
                            goalStatCard(
                                icon: "checkmark.circle.fill",
                                value: "\(completedCount)",
                                label: "Hoàn thành",
                                color: Color.appSuccess
                            )
                        }
                        .padding(.horizontal, AppTokens.Spacing.md)

                        // Goal Cards
                        ForEach(viewModel.goals, id: \.id) { goal in
                            GoalCard(
                                emoji: viewModel.activityEmoji(for: goal),
                                activityName: viewModel.activityName(for: goal),
                                currentCount: Int(goal.currentCount),
                                frequency: Int(goal.frequency),
                                progress: viewModel.progress(for: goal),
                                progressColor: viewModel.progressColor(for: goal),
                                moodInsight: viewModel.moodInsight(for: goal)
                            )
                            .onTapGesture {
                                selectedGoal = goal
                                showChart = true
                            }
                            .swipeActions(edge: .trailing) {
                                Button("Xóa", role: .destructive) {
                                    viewModel.deleteGoal(goal)
                                }
                            }
                        }
                        .padding(.horizontal, AppTokens.Spacing.md)
                    } else {
                        // Empty State
                        VStack(spacing: AppTokens.Spacing.lg) {
                            Spacer().frame(height: AppTokens.Spacing.xl)

                            ZStack {
                                Circle()
                                    .fill(Color.appAccentSoft)
                                    .frame(width: 80, height: 80)
                                Image(systemName: "target")
                                    .font(.system(size: 32))
                                    .foregroundColor(Color.appAccent)
                            }

                            Text("Đặt mục tiêu đầu tiên!")
                                .font(AppTokens.Font.title3())
                                .foregroundColor(Color.appTextPrimary)

                            VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
                                suggestionRow(emoji: "🏋️", text: "Tập thể dục 3 lần/tuần")
                                suggestionRow(emoji: "📖", text: "Đọc sách 2 lần/tuần")
                                suggestionRow(emoji: "🧘", text: "Thiền 5 lần/tuần")
                            }
                            .padding(AppTokens.Spacing.md)
                            .background(Color.appSurfaceElevated)
                            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.lg, style: .continuous))
                            .padding(.horizontal, AppTokens.Spacing.md)
                        }
                    }

                    // Create Button
                    SkeuButton("Tạo mục tiêu mới", style: .secondary, icon: "plus") {
                        showCreateForm = true
                    }
                    .disabled(viewModel.goals.count >= 5)
                    .opacity(viewModel.goals.count >= 5 ? 0.5 : 1.0)
                    .padding(.horizontal, AppTokens.Spacing.md)
                    .padding(.top, AppTokens.Spacing.sm)

                    if viewModel.goals.count >= 5 {
                        Text("Tối đa 5 mục tiêu cùng lúc")
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appError)
                    }

                    Spacer()
                }
                .offset(y: -AppTokens.Spacing.lg)
            }
        }
        .background(Color.appBackground)
        .ignoresSafeArea(edges: .top)
        .sheet(isPresented: $showCreateForm) {
            CreateGoalForm(
                activities: viewModel.activities,
                onCreate: { activityId, frequency in
                    viewModel.createGoal(activityId: activityId, frequency: frequency)
                },
                existingGoalActivityIds: Set(viewModel.goals.map { $0.activityId })
            )
        }
        .sheet(isPresented: $showChart) {
            if let goal = selectedGoal {
                GoalChartView(correlation: viewModel.correlation(for: goal))
                    .presentationDetents([.medium, .large])
            }
        }
        .skeuCelebration(
            emoji: "🎉",
            title: "Hoàn thành!",
            message: viewModel.completedGoalName.map { "Mục tiêu \"\($0)\" đã đạt được!" },
            buttonTitle: "Tuyệt vời!",
            isShowing: $viewModel.showCelebration
        )
        .onAppear {
            viewModel.loadGoals()
            viewModel.refreshProgress()
        }
    }

    private func goalStatCard(icon: String, value: String, label: String, color: Color) -> some View {
        HStack(spacing: AppTokens.Spacing.md) {
            ZStack {
                RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                    .fill(color.opacity(0.15))
                    .frame(width: 44, height: 44)
                Image(systemName: icon)
                    .font(.system(size: 18, weight: .medium))
                    .foregroundColor(color)
            }

            VStack(alignment: .leading, spacing: 2) {
                Text(value)
                    .font(AppTokens.Font.title2(.bold))
                    .foregroundColor(Color.appTextPrimary)
                Text(label)
                    .font(AppTokens.Font.caption())
                    .foregroundColor(Color.appTextSecondary)
            }

            Spacer()
        }
        .padding(AppTokens.Spacing.md)
        .background(Color.appSurfaceElevated)
        .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
        .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
    }

    private func suggestionRow(emoji: String, text: String) -> some View {
        HStack(spacing: AppTokens.Spacing.sm) {
            Text(emoji)
                .font(.system(size: 16))
            Text(text)
                .font(AppTokens.Font.subhead())
                .foregroundColor(Color.appTextSecondary)
        }
    }
}

#Preview {
    GoalsView()
        .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
}
