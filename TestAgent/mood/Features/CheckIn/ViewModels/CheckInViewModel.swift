import SwiftUI
import CoreData
import Combine

final class CheckInViewModel: ObservableObject {
    @Published var selectedMood: Int? = nil
    @Published var selectedActivityIds: Set<String> = []
    @Published var note: String = ""
    @Published var activities: [Activity] = []
    @Published var errorMessage: String? = nil
    @Published var isSaving: Bool = false

    let isEditing: Bool
    private var editingEntryId: UUID?
    private var moodRepo: MoodRepository?
    private var activityRepo: ActivityRepository?

    var isValid: Bool { selectedMood != nil }
    var saveButtonTitle: String { isEditing ? "Cập nhật" : "Lưu" }

    init(editingEntryId: UUID? = nil) {
        self.editingEntryId = editingEntryId
        isEditing = editingEntryId != nil
    }

    func loadActivities(viewContext: NSManagedObjectContext) {
        moodRepo = MoodRepository(viewContext: viewContext)
        activityRepo = ActivityRepository(viewContext: viewContext)
        activities = (try? activityRepo?.fetchAll()) ?? []

        if let entryId = editingEntryId,
           let moodRepo = moodRepo {
            let predicate = NSPredicate(format: "id == %@", entryId as CVarArg)
            if let existing = try? moodRepo.fetch(predicate: predicate).first {
                selectedMood = Int(existing.moodLevel)
                note = existing.note ?? ""
                selectedActivityIds = Set(existing.activities?.map { $0.id.uuidString } ?? [])
            }
        }
    }

    func saveEntry(viewContext: NSManagedObjectContext) {
        guard isValid else { return }
        isSaving = true
        errorMessage = nil

        let moodRepo = MoodRepository(viewContext: viewContext)

        do {
            let entry: MoodEntry
            if isEditing, let entryId = editingEntryId {
                let predicate = NSPredicate(format: "id == %@", entryId as CVarArg)
                guard let existing = try moodRepo.fetch(predicate: predicate).first else {
                    errorMessage = "Không tìm thấy entry."
                    isSaving = false
                    return
                }
                entry = existing
            } else {
                entry = MoodEntry(context: viewContext)
                entry.id = UUID()
                entry.createdAt = Date()
            }

            entry.moodLevel = Int16(selectedMood ?? 3)
            entry.note = note.isEmpty ? nil : note

            let activityRepo = ActivityRepository(viewContext: viewContext)
            let allActivities = try activityRepo.fetchAll()
            let selectedActivities = allActivities.filter { selectedActivityIds.contains($0.id.uuidString) }
            entry.activities = Set(selectedActivities)

            try moodRepo.save(entry: entry)
            isSaving = false
        } catch {
            errorMessage = "Không thể lưu. Thử lại."
            isSaving = false
        }
    }
}