import SwiftUI
import CoreData
import Combine

final class ReportViewModel: ObservableObject {
    @Published var report: WeeklyReportData? = nil
    @Published var isLoading: Bool = false
    @Published var errorMessage: String? = nil

    private var moodRepo: MoodRepository
    private var activityRepo: ActivityRepository

    init(viewContext: NSManagedObjectContext) {
        moodRepo = MoodRepository(viewContext: viewContext)
        activityRepo = ActivityRepository(viewContext: viewContext)
    }

    func generate(for date: Date) {
        isLoading = true
        do {
            let weekEntries = try moodRepo.fetchWeek(from: date)
            let uniqueDays = Set(weekEntries.map { Calendar.current.startOfDay(for: $0.createdAt) })
            guard uniqueDays.count >= 3 else {
                report = nil
                isLoading = false
                return
            }

            let totalMood = weekEntries.reduce(0) { $0 + Int($1.moodLevel) }
            let averageMood = Float(totalMood) / Float(weekEntries.count)

            let moodCounts = Dictionary(weekEntries.map { ($0.moodLevel, 1) }, uniquingKeysWith: +)
            let mostFrequentMood = moodCounts.max(by: { $0.value < $1.value })?.key ?? 3

            var activityStats: [String: (count: Int, totalMood: Int, emoji: String, name: String)] = [:]
            for entry in weekEntries {
                guard let activities = entry.activities else { continue }
                for activity in activities {
                    let existing = activityStats[activity.name] ?? (0, 0, activity.emoji ?? "📌", activity.name)
                    activityStats[activity.name] = (
                        count: existing.count + 1,
                        totalMood: existing.totalMood + Int(entry.moodLevel),
                        emoji: existing.emoji,
                        name: existing.name
                    )
                }
            }
            let sorted = activityStats.map { name, data in
                WeeklyActivityStat(
                    id: name,
                    emoji: data.emoji,
                    name: data.name,
                    count: data.count,
                    averageMood: Float(data.totalMood) / Float(data.count)
                )
            }.sorted { $0.count > $1.count }
            let topActivities = Array(sorted.prefix(3))

            let calendar = Calendar.current
            let dayNames = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
            var bestDayAverage: Float = 0
            var bestDayName = ""
            for i in 0..<7 {
                guard let day = calendar.date(byAdding: .day, value: i, to: Calendar(identifier: .iso8601).date(from: Calendar(identifier: .iso8601).dateComponents([.yearForWeekOfYear, .weekOfYear], from: date)) ?? date) else { continue }
                let dayEntries = weekEntries.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: day) }
                if !dayEntries.isEmpty {
                    let avg = Float(dayEntries.reduce(0) { $0 + Int($1.moodLevel) }) / Float(dayEntries.count)
                    if avg > bestDayAverage {
                        bestDayAverage = avg
                        bestDayName = dayNames[i]
                    }
                }
            }

            let weekStart = Calendar(identifier: .iso8601).date(from: Calendar(identifier: .iso8601).dateComponents([.yearForWeekOfYear, .weekOfYear], from: date)) ?? date
            let weekEnd = Calendar.current.date(byAdding: .day, value: 6, to: weekStart) ?? date

            report = WeeklyReportData(
                weekStart: weekStart,
                weekEnd: weekEnd,
                averageMood: averageMood,
                averageMoodEmoji: Self.emojiForMood(Int(averageMood)),
                mostFrequentMood: Int(mostFrequentMood),
                mostFrequentMoodEmoji: Self.emojiForMood(Int(mostFrequentMood)),
                daysCheckedIn: uniqueDays.count,
                totalDays: 7,
                topActivities: topActivities,
                bestDayName: bestDayName,
                bestDayAverage: bestDayAverage
            )
        } catch {
            errorMessage = "Không thể tạo báo cáo"
            report = nil
        }
        isLoading = false
    }

    func shareAsImage() {
        guard let report = report else { return }
        let view = reportView(for: report)
        let renderer = ImageRenderer(content: view)
        renderer.scale = UIScreen.main.scale
        guard let image = renderer.uiImage else { return }
        let activityVC = UIActivityViewController(activityItems: [image], applicationActivities: nil)
        guard let windowScene = UIApplication.shared.connectedScenes.first as? UIWindowScene,
              let root = windowScene.windows.first?.rootViewController else { return }
        root.present(activityVC, animated: true)
    }

    func shouldShowOnFeed() -> Bool {
        guard let report = report else { return false }
        let calendar = Calendar.current
        let today = Date()
        guard calendar.component(.weekday, from: today) == 1 else { return false }
        return report.daysCheckedIn >= 3
    }

    var cardData: ReportCardData? {
        guard let report = report else { return nil }
        let fmt = DateFormatter()
        fmt.locale = Locale(identifier: "vi_VN")
        fmt.dateFormat = "d/M"
        return ReportCardData(
            averageMoodEmoji: report.averageMoodEmoji,
            mostFrequentMoodEmoji: report.mostFrequentMoodEmoji,
            daysCheckedIn: report.daysCheckedIn,
            totalDays: report.totalDays,
            weekLabel: "\(fmt.string(from: report.weekStart)) - \(fmt.string(from: report.weekEnd))"
        )
    }

    private func reportView(for report: WeeklyReportData) -> some View {
        VStack(spacing: 16) {
            Text(report.averageMoodEmoji).font(.system(size: 48))
            Text(String(format: "Mood trung bình: %.1f", report.averageMood)).font(.headline)
            Text("\(report.daysCheckedIn)/\(report.totalDays) ngày").font(.subheadline)
            Text("Tuần này bạn vui nhất vào \(report.bestDayName)!").font(.caption)
        }
        .padding(32)
        .background(Color(.systemBackground))
    }

    private static func emojiForMood(_ level: Int) -> String {
        switch level {
        case 1: return "😭"
        case 2: return "😢"
        case 3: return "😐"
        case 4: return "😊"
        case 5: return "😍"
        default: return "❓"
        }
    }
}

struct WeeklyReportData {
    let weekStart: Date
    let weekEnd: Date
    let averageMood: Float
    let averageMoodEmoji: String
    let mostFrequentMood: Int
    let mostFrequentMoodEmoji: String
    let daysCheckedIn: Int
    let totalDays: Int
    let topActivities: [WeeklyActivityStat]
    let bestDayName: String
    let bestDayAverage: Float
}

struct WeeklyActivityStat: Identifiable {
    let id: String
    let emoji: String
    let name: String
    let count: Int
    let averageMood: Float
}

struct ReportCardData {
    let averageMoodEmoji: String
    let mostFrequentMoodEmoji: String
    let daysCheckedIn: Int
    let totalDays: Int
    let weekLabel: String
}