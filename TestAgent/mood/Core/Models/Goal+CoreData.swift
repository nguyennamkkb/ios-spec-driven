import CoreData
import SwiftUI

@objc(Goal)
final class Goal: NSManagedObject {
    @NSManaged var id: UUID
    @NSManaged var activityId: String
    @NSManaged var frequency: Int16
    @NSManaged var currentCount: Int16
    @NSManaged var weekStart: Date
    @NSManaged var createdAt: Date

    var progress: Double {
        guard frequency > 0 else { return 0 }
        return min(Double(currentCount) / Double(frequency), 1.0)
    }

    var isCompleted: Bool {
        currentCount >= frequency
    }

    var progressColor: Color {
        if progress >= 1.0 { return .green }
        if progress >= 0.5 { return .yellow }
        return .red
    }

    @nonobjc class func fetchRequest() -> NSFetchRequest<Goal> {
        NSFetchRequest<Goal>(entityName: "Goal")
    }

    static func currentWeekStart() -> Date {
        let calendar = Calendar(identifier: .iso8601)
        let components = calendar.dateComponents([.yearForWeekOfYear, .weekOfYear], from: Date())
        return calendar.date(from: components) ?? Date()
    }
}
