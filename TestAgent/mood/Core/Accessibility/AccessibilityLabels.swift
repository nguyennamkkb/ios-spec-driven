import SwiftUI

extension View {
    func accessibilityMoodLabel(_ level: Int) -> some View {
        let label: String
        switch level {
        case 1: label = "Tâm trạng rất tệ"
        case 2: label = "Tâm trạng buồn"
        case 3: label = "Tâm trạng bình thường"
        case 4: label = "Tâm trạng vui"
        case 5: label = "Tâm trạng rất vui"
        default: label = "Tâm trạng"
        }
        return self.accessibilityLabel(label)
    }

    func accessibilityActivityLabel(_ name: String) -> some View {
        self.accessibilityLabel("Hoạt động: \(name)")
    }

    func accessibilityChartLabel() -> some View {
        self.accessibilityLabel("Biểu đồ tâm trạng tuần")
    }

    func accessibilityStreakLabel(count: Int) -> some View {
        self.accessibilityLabel("Streak: \(count) ngày")
    }

    func accessibilityButtonHint(_ hint: String) -> some View {
        self.accessibilityHint(hint)
    }
}
