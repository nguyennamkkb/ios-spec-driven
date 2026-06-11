import SwiftUI
import CoreData
import Combine

final class ChartsViewModel: ObservableObject {
    @Published var weekData: [MoodEntry] = []
    @Published var lineChartData: [DayMoodPoint] = []
    @Published var correlationData: [ActivityCorrelation] = []
    @Published var topActivities: TopActivities? = nil
    @Published var isLoading: Bool = false
    @Published var errorMessage: String? = nil
    @Published var currentWeekOffset: Int = 0
    @Published var selectedTab: ChartTab = .weekly

    private var moodRepo: MoodRepository

    init(viewContext: NSManagedObjectContext) {
        moodRepo = MoodRepository(viewContext: viewContext)
    }

    func loadData() {
        isLoading = true
        errorMessage = nil

        let calendar = Calendar(identifier: .iso8601)
        guard let baseDate = calendar.date(byAdding: .weekOfYear, value: currentWeekOffset, to: Date()) else {
            isLoading = false
            return
        }
        guard let weekData = try? moodRepo.fetchWeek(from: baseDate) else {
            isLoading = false
            errorMessage = "Không thể tải dữ liệu"
            return
        }
        self.weekData = weekData

        let weekComponents = calendar.dateComponents([.yearForWeekOfYear, .weekOfYear], from: baseDate)
        guard let weekStart = calendar.date(from: weekComponents) else {
            isLoading = false
            return
        }

        let dayLabels = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
        var points: [DayMoodPoint] = []

        for i in 0..<7 {
            guard let day = calendar.date(byAdding: .day, value: i, to: weekStart) else { continue }
            let dayEntries = weekData.filter { calendar.isDate(calendar.startOfDay(for: $0.createdAt), inSameDayAs: day) }
            let avg: Float? = dayEntries.isEmpty ? nil : Float(dayEntries.reduce(0) { Int($0) + Int($1.moodLevel) }) / Float(dayEntries.count)
            let dayNumber = "\(calendar.component(.day, from: day))/\(calendar.component(.month, from: day))"
            points.append(DayMoodPoint(
                id: "\(i)-\(dayLabels[i])",
                dayLabel: dayLabels[i],
                dayNumber: dayNumber,
                averageMood: avg,
                entryCount: dayEntries.count
            ))
        }
        lineChartData = points

        var activityAggregation: [String: (totalMood: Int, count: Int, emoji: String)] = [:]
        for entry in weekData {
            guard let activities = entry.activities else { continue }
            for activity in activities {
                let existing = activityAggregation[activity.name] ?? (totalMood: 0, count: 0, emoji: activity.emoji)
                activityAggregation[activity.name] = (
                    totalMood: existing.totalMood + Int(entry.moodLevel),
                    count: existing.count + 1,
                    emoji: existing.emoji
                )
            }
        }
        var correlations: [ActivityCorrelation] = activityAggregation.map { name, data in
            let avg = Float(data.totalMood) / Float(data.count)
            return ActivityCorrelation(
                id: name,
                activityName: name,
                emoji: data.emoji,
                averageMood: avg,
                entryCount: data.count,
                color: moodColor(from: avg)
            )
        }
        correlations.sort { $0.averageMood > $1.averageMood }
        correlationData = correlations

        let positives = Array(correlations.prefix(3))
        let negatives = Array(correlations.suffix(3).filter { $0.averageMood < 3.0 })
        if !positives.isEmpty || !negatives.isEmpty {
            topActivities = TopActivities(topPositives: positives, topNegatives: negatives)
        } else {
            topActivities = nil
        }

        isLoading = false
    }

    func goToPreviousWeek() {
        currentWeekOffset -= 1
        loadData()
    }

    func goToNextWeek() {
        guard canGoNext else { return }
        currentWeekOffset += 1
        loadData()
    }

    var canGoNext: Bool {
        currentWeekOffset < 0
    }

    var weekLabel: String {
        let calendar = Calendar(identifier: .iso8601)
        guard let baseDate = calendar.date(byAdding: .weekOfYear, value: currentWeekOffset, to: Date()),
              let weekStart = calendar.date(from: calendar.dateComponents([.yearForWeekOfYear, .weekOfYear], from: baseDate)),
              let weekEnd = calendar.date(byAdding: .day, value: 6, to: weekStart) else {
            return ""
        }
        let fmt = DateFormatter()
        fmt.locale = Locale(identifier: "vi_VN")
        fmt.dateFormat = "d/M"
        return "\(fmt.string(from: weekStart)) - \(fmt.string(from: weekEnd))"
    }

    var emptyState: ChartEmptyState {
        if weekData.isEmpty && currentWeekOffset == 0 {
            return .noData
        }
        let daysWithData = Set(weekData.map { Calendar.current.startOfDay(for: $0.createdAt) }).count
        if daysWithData < 3 {
            return .notEnoughDays(missing: 3 - daysWithData)
        }
        if selectedTab == .correlation && correlationData.isEmpty {
            return .noActivities
        }
        return .none
    }

    func renderChartToImage() -> UIImage? {
        let view: AnyView
        if selectedTab == .weekly {
            view = AnyView(
                MoodLineChart(dataPoints: lineChartData)
                    .frame(width: 300, height: 220)
            )
        } else {
            view = AnyView(
                CorrelationBarChart(data: correlationData)
                    .frame(width: 300, height: min(CGFloat(correlationData.count) * 40 + 40, 300))
            )
        }
        let renderer = ImageRenderer(content: view)
        renderer.scale = UIScreen.main.scale
        return renderer.uiImage
    }

    func switchTab(_ tab: ChartTab) {
        selectedTab = tab
        loadData()
    }

    private func moodColor(from average: Float) -> Color {
        if average >= 4 { return Color(hex: "#48BB78") }
        if average >= 3 { return Color(hex: "#FFD93D") }
        return Color(hex: "#FF4757")
    }
}

struct DayMoodPoint: Identifiable {
    let id: String
    let dayLabel: String
    let dayNumber: String
    let averageMood: Float?
    let entryCount: Int
}

struct ActivityCorrelation: Identifiable {
    let id: String
    let activityName: String
    let emoji: String
    let averageMood: Float
    let entryCount: Int
    let color: Color
}

struct TopActivities {
    let topPositives: [ActivityCorrelation]
    let topNegatives: [ActivityCorrelation]
}

enum ChartTab: String, CaseIterable {
    case weekly = "Tuần này"
    case correlation = "Tương quan"
}

enum ChartEmptyState {
    case noData
    case notEnoughDays(missing: Int)
    case noActivities
    case none
}