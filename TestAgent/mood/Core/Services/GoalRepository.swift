import CoreData

enum GoalError: LocalizedError {
    case invalidFrequency
    case maxReached
    case duplicate

    var errorDescription: String? {
        switch self {
        case .invalidFrequency: return "Tần suất phải từ 1 đến 7 lần/tuần"
        case .maxReached: return "Bạn chỉ có thể có tối đa 5 mục tiêu"
        case .duplicate: return "Mục tiêu này đã tồn tại"
        }
    }
}

final class GoalRepository {
    private let viewContext: NSManagedObjectContext
    private let moodRepository: MoodRepository

    init(viewContext: NSManagedObjectContext, moodRepository: MoodRepository) {
        self.viewContext = viewContext
        self.moodRepository = moodRepository
    }

    func create(activityId: String, frequency: Int16) throws -> Goal {
        guard (1...7).contains(frequency) else { throw GoalError.invalidFrequency }

        let existingGoals = try fetchAll()
        guard existingGoals.count < 5 else { throw GoalError.maxReached }

        let duplicate = existingGoals.first(where: { $0.activityId == activityId })
        guard duplicate == nil else { throw GoalError.duplicate }

        let goal = Goal(context: viewContext)
        goal.id = UUID()
        goal.activityId = activityId
        goal.frequency = frequency
        goal.currentCount = 0
        goal.weekStart = Goal.currentWeekStart()
        goal.createdAt = Date()
        try viewContext.save()
        return goal
    }

    func fetchAll() throws -> [Goal] {
        let request: NSFetchRequest<Goal> = Goal.fetchRequest()
        request.sortDescriptors = [NSSortDescriptor(key: "createdAt", ascending: true)]
        return try viewContext.fetch(request)
    }

    func updateProgress(for goal: Goal) throws {
        let weekStart = Goal.currentWeekStart()
        let weekEnd = Calendar.current.date(byAdding: .day, value: 7, to: weekStart)!
        let predicate = NSPredicate(
            format: "createdAt >= %@ AND createdAt < %@",
            weekStart as NSDate,
            weekEnd as NSDate
        )
        let weekEntries = try moodRepository.fetch(predicate: predicate)
        let matchingEntries = weekEntries.filter { entry in
            entry.activities?.contains(where: { $0.id.uuidString == goal.activityId }) ?? false
        }
        let calendar = Calendar.current
        let distinctDays = Set(matchingEntries.map { calendar.startOfDay(for: $0.createdAt) })
        goal.currentCount = Int16(distinctDays.count)
        try viewContext.save()
    }

    func delete(goal: Goal) throws {
        viewContext.delete(goal)
        try viewContext.save()
    }

    func refreshAllProgress() throws {
        let goals = try fetchAll()
        for goal in goals {
            try updateProgress(for: goal)
        }
    }

    func resetWeeklyProgress() throws {
        let goals = try fetchAll()
        let currentWeekStart = Goal.currentWeekStart()
        for goal in goals {
            if !Calendar.current.isDate(goal.weekStart, inSameDayAs: currentWeekStart) {
                goal.currentCount = 0
                goal.weekStart = currentWeekStart
            }
        }
        try viewContext.save()
    }
}
