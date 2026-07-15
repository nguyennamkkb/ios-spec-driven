import SwiftUI
import CoreData
import Combine

final class FeedViewModel: ObservableObject {
    @Published var entries: [MoodEntry] = []
    @Published var isLoading: Bool = false
    @Published var hasMore: Bool = true
    @Published var errorMessage: String? = nil
    @Published var selectedEntry: MoodEntry? = nil
    @Published var showCalendar: Bool = false

    private let pageSize: Int = 20
    private var moodRepo: MoodRepository

    init(viewContext: NSManagedObjectContext) {
        moodRepo = MoodRepository(viewContext: viewContext)
    }

    func fetchEntries() {
        isLoading = true
        errorMessage = nil
        do {
            let fetched = try moodRepo.fetchPage(pageSize: pageSize, offset: 0)
            entries = fetched
            hasMore = fetched.count == pageSize
        } catch {
            errorMessage = "Không thể tải dữ liệu"
        }
        isLoading = false
    }

    func loadMore() {
        guard hasMore, !isLoading else { return }
        isLoading = true
        let offset = entries.count
        do {
            let fetched = try moodRepo.fetchPage(pageSize: pageSize, offset: offset)
            entries.append(contentsOf: fetched)
            hasMore = fetched.count == pageSize
        } catch {
            errorMessage = "Không thể tải thêm dữ liệu"
        }
        isLoading = false
    }

    func deleteEntry(_ entry: MoodEntry) {
        do {
            try moodRepo.delete(entry: entry)
            withAnimation {
                entries.removeAll { $0.id == entry.id }
            }
        } catch {
            errorMessage = "Không thể xóa. Thử lại."
        }
    }

    func refresh() {
        hasMore = true
        fetchEntries()
    }

    func entriesForDate(_ date: Date) -> [MoodEntry] {
        let calendar = Calendar.current
        return entries.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: date) }
    }
}