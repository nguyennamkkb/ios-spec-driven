import SwiftUI
import CoreData
import Combine

final class GoalsViewModel: ObservableObject {
    @Published var goals: [Goal] = []
    @Published var activities: [Activity] = []
    @Published var errorMessage: String? = nil
    @Published var isLoading: Bool = false
    @Published var showCelebration: Bool = false
    @Published var completedGoalName: String? = nil

    private var goalRepo: GoalRepository
    private var activityRepo: ActivityRepository
    private var moodRepo: MoodRepository

    init(viewContext: NSManagedObjectContext) {
        let moodRepo = MoodRepository(viewContext: viewContext)
        goalRepo = GoalRepository(viewContext: viewContext, moodRepository: moodRepo)
        activityRepo = ActivityRepository(viewContext: viewContext)
        self.moodRepo = moodRepo
    }

    func loadGoals() {
        isLoading = true
        do {
            goals = try goalRepo.fetchAll()
            activities = try activityRepo.fetchAll()
        } catch {
            errorMessage = "Không thể tải dữ liệu"
        }
        isLoading = false
    }

    func createGoal(activityId: String, frequency: Int) -> String? {
        guard goals.count < 5 else {
            return "Bạn chỉ có thể có 5 mục tiêu cùng lúc"
        }
        let duplicate = goals.first(where: { $0.activityId == activityId })
        guard duplicate == nil else {
            return "Mục tiêu này đã tồn tại"
        }
        guard (1...7).contains(frequency) else {
            return "Tần suất phải từ 1 đến 7 lần/tuần"
        }
        do {
            _ = try goalRepo.create(activityId: activityId, frequency: Int16(frequency))
            loadGoals()
            return nil
        } catch {
            return error.localizedDescription
        }
    }

    func deleteGoal(_ goal: Goal) {
        do {
            try goalRepo.delete(goal: goal)
            loadGoals()
        } catch {
            errorMessage = "Không thể xóa mục tiêu"
        }
    }

    func refreshProgress() {
        do {
            let previousCounts: [String: Int16] = Dictionary(uniqueKeysWithValues: goals.map { ($0.id.uuidString, $0.currentCount) })
            try goalRepo.refreshAllProgress()
            loadGoals()
            for goal in goals {
                let prev = previousCounts[goal.id.uuidString] ?? 0
                if goal.currentCount >= goal.frequency && prev < goal.frequency {
                    completedGoalName = activityName(for: goal)
                    showCelebration = true
                }
            }
        } catch {
            errorMessage = "Không thể cập nhật tiến độ"
        }
    }

    func correlation(for goal: Goal) -> GoalCorrelation? {
        do {
            let calendar = Calendar(identifier: .iso8601)
            let now = Date()
            guard let eightWeeksAgo = calendar.date(byAdding: .weekOfYear, value: -8, to: now) else { return nil }
            let allEntries = try moodRepo.fetch(
                predicate: NSPredicate(format: "createdAt >= %@", eightWeeksAgo as NSDate)
            )
            let activityUUID = goal.activityId
            var achievedMoods: [Int] = []
            var missedMoods: [Int] = []

            let weekStarts = stride(from: 0, to: 8, by: 1).compactMap { calendar.date(byAdding: .weekOfYear, value: -$0, to: now) }
            for weekStart in weekStarts {
                guard let weekEnd = calendar.date(byAdding: .day, value: 7, to: weekStart) else { continue }
                let weekEntries = allEntries.filter { $0.createdAt >= weekStart && $0.createdAt < weekEnd }
                let achievedDays = Set(
                    weekEntries.filter { entry in
                        entry.activities?.contains(where: { $0.id.uuidString == activityUUID }) ?? false
                    }.map { calendar.startOfDay(for: $0.createdAt) }
                )
                let missedDays = Set(
                    weekEntries.filter { entry in
                        !(entry.activities?.contains(where: { $0.id.uuidString == activityUUID }) ?? false)
                    }.map { calendar.startOfDay(for: $0.createdAt) }
                )
                for day in achievedDays {
                    let dayEntries = weekEntries.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: day) }
                    let avg = dayEntries.reduce(0) { $0 + Int($1.moodLevel) } / max(dayEntries.count, 1)
                    achievedMoods.append(avg)
                }
                for day in missedDays where !achievedDays.contains(day) {
                    let dayEntries = weekEntries.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: day) }
                    let avg = dayEntries.reduce(0) { $0 + Int($1.moodLevel) } / max(dayEntries.count, 1)
                    missedMoods.append(avg)
                }
            }

            guard achievedMoods.count + missedMoods.count >= 14 else { return nil }

            let achievedAvg = achievedMoods.isEmpty ? 0 : Float(achievedMoods.reduce(0, +)) / Float(achievedMoods.count)
            let missedAvg = missedMoods.isEmpty ? 0 : Float(missedMoods.reduce(0, +)) / Float(missedMoods.count)

            return GoalCorrelation(
                achievedAvgMood: achievedAvg,
                missedAvgMood: missedAvg,
                achievedDays: achievedMoods.count,
                missedDays: missedMoods.count
            )
        } catch {
            return nil
        }
    }

    func progress(for goal: Goal) -> Float {
        guard goal.frequency > 0 else { return 0 }
        return min(Float(goal.currentCount) / Float(goal.frequency), 1.0)
    }

    func progressColor(for goal: Goal) -> Color {
        let p = progress(for: goal)
        if p >= 1.0 { return Color(hex: "#48BB78") }
        if p >= 0.5 { return Color(hex: "#FFD93D") }
        return Color(hex: "#FF4757")
    }

    func activityName(for goal: Goal) -> String {
        activities.first(where: { $0.id.uuidString == goal.activityId })?.name ?? "Hoạt động"
    }

    func activityEmoji(for goal: Goal) -> String {
        activities.first(where: { $0.id.uuidString == goal.activityId })?.emoji ?? "📌"
    }

    func moodInsight(for goal: Goal) -> String {
        guard let corr = correlation(for: goal), corr.achievedDays > 0 else { return "" }
        return String(format: "Tâm trạng khi đạt: %.1f★", corr.achievedAvgMood)
    }
}

struct GoalCorrelation {
    let achievedAvgMood: Float
    let missedAvgMood: Float
    let achievedDays: Int
    let missedDays: Int
}