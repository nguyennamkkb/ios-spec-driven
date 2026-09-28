import Foundation
import Combine

final class PremiumManager: ObservableObject {
    @Published var isPremium: Bool = false
    @Published var isLoading: Bool = false

    static let shared = PremiumManager()

    private init() {
        isPremium = UserDefaults.standard.bool(forKey: "isPremium")
    }

    func unlockPremium() {
        isPremium = true
        UserDefaults.standard.set(true, forKey: "isPremium")
    }

    func lockPremium() {
        isPremium = false
        UserDefaults.standard.set(false, forKey: "isPremium")
    }

    func isFeatureAvailable(_ feature: PremiumFeature) -> Bool {
        switch feature {
        case .customActivities, .darkMode, .weeklyReport, .dataExport:
            return isPremium
        }
    }
}

enum PremiumFeature: String, CaseIterable, Identifiable {
    case customActivities = "Hoạt động tùy chỉnh"
    case darkMode = "Chế độ tối"
    case weeklyReport = "Báo cáo tuần"
    case dataExport = "Xuất dữ liệu"

    var id: String { rawValue }

    var description: String {
        switch self {
        case .customActivities: return "Tạo hoạt động theo ý thích"
        case .darkMode: return "Giao diện tối cho đôi mắt"
        case .weeklyReport: return "Báo cáo tâm trạng hàng tuần"
        case .dataExport: return "Xuất dữ liệu ra CSV/JSON"
        }
    }
}