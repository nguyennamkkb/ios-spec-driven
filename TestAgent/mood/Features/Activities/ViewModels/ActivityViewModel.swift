import SwiftUI
import CoreData
import Combine

final class ActivityViewModel: ObservableObject {
    @Published var name: String = ""
    @Published var selectedEmoji: String = ""
    @Published var errorMessage: String? = nil
    @Published var isSaving: Bool = false

    var isValid: Bool {
        let trimmed = name.trimmingCharacters(in: .whitespaces)
        return !trimmed.isEmpty && trimmed.count <= 30 && !selectedEmoji.isEmpty
    }

    private var activityRepo: ActivityRepository

    let allowedEmojis: [String] = [
        "🏋️", "🏃", "🎵", "📚", "☕", "🎮", "🍜", "🎨", "📺",
        "🚌", "🛌", "🛒", "🎤", "🎪", "🌮", "🐱", "🌸", "🌊", "🔥",
        "💪", "🧠", "🧘", "🎯", "✍️", "🎬", "🏕️", "🎧", "🎂", "🌴"
    ]

    init(viewContext: NSManagedObjectContext) {
        activityRepo = ActivityRepository(viewContext: viewContext)
    }

    func create() -> String? {
        let trimmed = name.trimmingCharacters(in: .whitespaces)
        guard !trimmed.isEmpty else { return "Tên không được để trống" }
        guard trimmed.count <= 30 else { return "Tên tối đa 30 ký tự" }
        guard !selectedEmoji.isEmpty else { return "Chọn một biểu tượng" }

        do {
            let allActivities = try activityRepo.fetchAll()
            let duplicate = allActivities.first { $0.name.lowercased() == trimmed.lowercased() }
            guard duplicate == nil else { return "Hoạt động này đã tồn tại" }

            let customCount = allActivities.filter { $0.isCustom }.count
            guard customCount < 30 else { return "Đã đạt giới hạn 30 hoạt động tùy chỉnh" }

            try activityRepo.create(name: trimmed, emoji: selectedEmoji, isCustom: true)
            name = ""
            selectedEmoji = ""
            errorMessage = nil
            return nil
        } catch {
            return error.localizedDescription
        }
    }

    func update(activity: Activity, name: String, emoji: String) -> String? {
        guard activity.isCustom else { return "Không thể sửa hoạt động mặc định" }
        do {
            try activityRepo.update(activity: activity, name: name, emoji: emoji)
            return nil
        } catch {
            return error.localizedDescription
        }
    }

    func delete(activity: Activity) {
        guard activity.isCustom else { return }
        try? activityRepo.delete(activity: activity)
    }

    func fetchAll() -> [Activity] {
        (try? activityRepo.fetchAll()) ?? []
    }

    func isDuplicateName(_ name: String) -> Bool {
        let all = (try? activityRepo.fetchAll()) ?? []
        return all.contains { $0.name.lowercased() == name.lowercased() }
    }
}