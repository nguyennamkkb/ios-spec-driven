import Foundation

final class StreakService {
    private let moodRepository: MoodRepository

    init(moodRepository: MoodRepository) {
        self.moodRepository = moodRepository
    }

    func calculateStreak() throws -> Int {
        let allEntries = try moodRepository.fetch()
        guard !allEntries.isEmpty else { return 0 }

        let calendar = Calendar.current
        let today = calendar.startOfDay(for: Date())

        let todayEntries = allEntries.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: today) }
        if todayEntries.isEmpty {
            let hour = calendar.component(.hour, from: Date())
            if hour >= 20 {
                return 0
            }
        }

        var streak = 0
        var currentDate = today

        while true {
            let dayEntries = allEntries.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: currentDate) }
            if dayEntries.isEmpty {
                break
            }
            streak += 1
            guard let previousDay = calendar.date(byAdding: .day, value: -1, to: currentDate) else { break }
            currentDate = previousDay
        }

        return streak
    }

    func calculateBestStreak() throws -> Int {
        let allEntries = try moodRepository.fetch(
            sortDescriptors: [NSSortDescriptor(key: "createdAt", ascending: true)]
        )
        guard !allEntries.isEmpty else { return 0 }

        let calendar = Calendar.current
        var uniqueDays: Set<Date> = []
        for entry in allEntries {
            uniqueDays.insert(calendar.startOfDay(for: entry.createdAt))
        }
        let sortedDays = uniqueDays.sorted()

        var bestStreak = 0
        var currentStreak = 1

        for i in 1..<sortedDays.count {
            let diff = calendar.dateComponents([.day], from: sortedDays[i - 1], to: sortedDays[i]).day ?? 0
            if diff == 1 {
                currentStreak += 1
            } else {
                bestStreak = max(bestStreak, currentStreak)
                currentStreak = 1
            }
        }
        bestStreak = max(bestStreak, currentStreak)

        return bestStreak
    }

    func hasCheckedInToday() throws -> Bool {
        let todayEntries = try moodRepository.fetchByDate(Date())
        return !todayEntries.isEmpty
    }

    func daysUntilStreakLoss() throws -> Int {
        if try hasCheckedInToday() {
            return Int.max
        }
        let calendar = Calendar.current
        let now = Date()
        let todayEnd = calendar.date(
            bySettingHour: 20, minute: 0, second: 0, of: now
        )!
        if now >= todayEnd {
            return 0
        }
        let remaining = calendar.dateComponents([.hour], from: now, to: todayEnd).hour ?? 0
        return remaining
    }
}
