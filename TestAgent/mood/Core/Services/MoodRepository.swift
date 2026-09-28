import CoreData

final class MoodRepository {
    private let viewContext: NSManagedObjectContext

    init(viewContext: NSManagedObjectContext) {
        self.viewContext = viewContext
    }

    func save(entry: MoodEntry) throws {
        if viewContext.hasChanges {
            try viewContext.save()
        }
    }

    func fetch(
        sortDescriptors: [NSSortDescriptor] = [.init(key: "createdAt", ascending: false)],
        predicate: NSPredicate? = nil
    ) throws -> [MoodEntry] {
        let request: NSFetchRequest<MoodEntry> = MoodEntry.fetchRequest()
        request.sortDescriptors = sortDescriptors
        request.predicate = predicate
        return try viewContext.fetch(request)
    }

    func fetchPage(
        pageSize: Int = 20,
        offset: Int = 0,
        sortDescriptors: [NSSortDescriptor] = [.init(key: "createdAt", ascending: false)],
        predicate: NSPredicate? = nil
    ) throws -> [MoodEntry] {
        let request: NSFetchRequest<MoodEntry> = MoodEntry.fetchRequest()
        request.sortDescriptors = sortDescriptors
        request.predicate = predicate
        request.fetchLimit = pageSize
        request.fetchOffset = offset
        return try viewContext.fetch(request)
    }

    func fetchByDate(_ date: Date) throws -> [MoodEntry] {
        let calendar = Calendar.current
        let startOfDay = calendar.startOfDay(for: date)
        let startOfNextDay = calendar.date(byAdding: .day, value: 1, to: startOfDay)!
        let predicate = NSPredicate(
            format: "createdAt >= %@ AND createdAt < %@",
            startOfDay as NSDate,
            startOfNextDay as NSDate
        )
        return try fetch(predicate: predicate)
    }

    func fetchWeek(from date: Date = Date()) throws -> [MoodEntry] {
        let calendar = Calendar(identifier: .iso8601)
        let weekComponents = calendar.dateComponents([.yearForWeekOfYear, .weekOfYear], from: date)
        guard let weekStart = calendar.date(from: weekComponents) else {
            return []
        }
        let weekEnd = calendar.date(byAdding: .day, value: 7, to: weekStart)!
        let predicate = NSPredicate(
            format: "createdAt >= %@ AND createdAt < %@",
            weekStart as NSDate,
            weekEnd as NSDate
        )
        return try fetch(predicate: predicate)
    }

    func delete(entry: MoodEntry) throws {
        viewContext.delete(entry)
        try viewContext.save()
    }

    func update(entry: MoodEntry, moodLevel: Int16?, note: String?, activities: Set<Activity>?) throws {
        if let moodLevel = moodLevel {
            entry.moodLevel = moodLevel
        }
        if let note = note {
            entry.note = note
        }
        if let activities = activities {
            entry.activities = activities
        }
        try viewContext.save()
    }
}
