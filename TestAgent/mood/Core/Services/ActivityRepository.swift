import CoreData

enum ActivityError: LocalizedError {
    case cannotDeletePreset
    case cannotEditPreset

    var errorDescription: String? {
        switch self {
        case .cannotDeletePreset: return "Không thể xóa hoạt động mặc định"
        case .cannotEditPreset: return "Không thể sửa hoạt động mặc định"
        }
    }
}

final class ActivityRepository {
    private let viewContext: NSManagedObjectContext

    init(viewContext: NSManagedObjectContext) {
        self.viewContext = viewContext
    }

    func create(name: String, emoji: String, isCustom: Bool = true) throws -> Activity {
        let activity = Activity(context: viewContext)
        activity.id = UUID()
        activity.name = name
        activity.emoji = emoji
        activity.isCustom = isCustom
        try viewContext.save()
        return activity
    }

    func fetchAll() throws -> [Activity] {
        let request: NSFetchRequest<Activity> = Activity.fetchRequest()
        request.sortDescriptors = [
            NSSortDescriptor(key: "isCustom", ascending: true),
            NSSortDescriptor(key: "name", ascending: true),
        ]
        return try viewContext.fetch(request)
    }

    func delete(activity: Activity) throws {
        guard activity.isCustom else { throw ActivityError.cannotDeletePreset }
        viewContext.delete(activity)
        try viewContext.save()
    }

    func update(activity: Activity, name: String?, emoji: String?) throws {
        guard activity.isCustom else { throw ActivityError.cannotEditPreset }
        if let name = name {
            activity.name = name
        }
        if let emoji = emoji {
            activity.emoji = emoji
        }
        try viewContext.save()
    }

    func seedPresetsIfNeeded() throws {
        let request: NSFetchRequest<Activity> = Activity.fetchRequest()
        request.predicate = NSPredicate(format: "isCustom == false")
        let existingPresets = try viewContext.fetch(request)
        guard existingPresets.isEmpty else { return }
        for preset in Activity.defaultPresets() {
            let activity = Activity(context: viewContext)
            activity.id = UUID()
            activity.name = preset.name
            activity.emoji = preset.emoji
            activity.isCustom = false
        }
        try viewContext.save()
    }
}
