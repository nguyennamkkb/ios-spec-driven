import SwiftUI
import CoreData
import Combine

final class StreakViewModel: ObservableObject {
    @Published var currentStreak: Int = 0
    @Published var bestStreak: Int = 0
    @Published var hasCheckedInToday: Bool = false
    @Published var streakWarning: StreakWarning = .none
    @Published var weekDays: [DayCheckInStatus] = []

    private var streakService: StreakService
    private var moodRepo: MoodRepository

    init(viewContext: NSManagedObjectContext) {
        let repo = MoodRepository(viewContext: viewContext)
        streakService = StreakService(moodRepository: repo)
        moodRepo = repo
    }

    func refresh() {
        do {
            currentStreak = try streakService.calculateStreak()
            bestStreak = try streakService.calculateBestStreak()
            hasCheckedInToday = try streakService.hasCheckedInToday()

            if !hasCheckedInToday {
                let daysUntilLoss = try streakService.daysUntilStreakLoss()
                if daysUntilLoss == 0 {
                    streakWarning = .willLose
                } else if currentStreak >= 7 {
                    streakWarning = .onFire
                } else {
                    streakWarning = .none
                }
            } else if currentStreak >= 7 {
                streakWarning = .onFire
            } else {
                streakWarning = .none
            }

            loadWeekDays()
        } catch {
            currentStreak = 0
            bestStreak = 0
            hasCheckedInToday = false
            streakWarning = .none
        }
    }

    private func loadWeekDays() {
        let calendar = Calendar.current
        let today = Date()
        let dayLabels = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
        var days: [DayCheckInStatus] = []

        for i in (0..<7).reversed() {
            guard let day = calendar.date(byAdding: .day, value: -i, to: today) else { continue }
            let entries = (try? moodRepo.fetchByDate(day)) ?? []
            let weekdayIndex = calendar.component(.weekday, from: day)
            let labelIndex = (weekdayIndex + 5) % 7
            days.append(DayCheckInStatus(
                id: "\(labelIndex)-\(i)",
                dayLabel: dayLabels[labelIndex],
                checkedIn: !entries.isEmpty
            ))
        }
        weekDays = days
    }
}

enum StreakWarning {
    case none
    case onFire
    case willLose
}