import CoreData

@objc(Activity)
final class Activity: NSManagedObject {
    @NSManaged var id: UUID
    @NSManaged var name: String
    @NSManaged var emoji: String
    @NSManaged var isCustom: Bool
    @NSManaged var entries: Set<MoodEntry>?

    @nonobjc class func fetchRequest() -> NSFetchRequest<Activity> {
        NSFetchRequest<Activity>(entityName: "Activity")
    }

    static func defaultPresets() -> [(name: String, emoji: String)] {
        [
            ("Tập gym", "🏋️"),
            ("Chạy bộ", "🏃"),
            ("Học bài", "📚"),
            ("Cà phê", "☕"),
            ("Chơi game", "🎮"),
            ("Nghe nhạc", "🎵"),
            ("Ăn ngon", "🍜"),
            ("Xem phim", "📺"),
            ("Mua sắm", "🛒"),
            ("Đi chơi", "🎪"),
            ("Ngủ", "🛌"),
            ("Làm việc", "💼"),
            ("Trà sữa", "🧋"),
            ("Đọc sách", "📖"),
            ("Thiền", "🧘"),
        ]
    }
}
