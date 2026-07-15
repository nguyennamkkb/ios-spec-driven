import CoreData

@objc(MoodEntry)
final class MoodEntry: NSManagedObject {
    @NSManaged var id: UUID
    @NSManaged var moodLevel: Int16
    @NSManaged var note: String?
    @NSManaged var createdAt: Date
    @NSManaged var activities: Set<Activity>?

    var moodEmoji: String {
        switch moodLevel {
        case 1: return "😭"
        case 2: return "😢"
        case 3: return "😐"
        case 4: return "😊"
        case 5: return "😍"
        default: return "❓"
        }
    }

    var sortedActivities: [Activity] {
        activities?.sorted { $0.name < $1.name } ?? []
    }

    @nonobjc class func fetchRequest() -> NSFetchRequest<MoodEntry> {
        NSFetchRequest<MoodEntry>(entityName: "MoodEntry")
    }
}
